"""Collect YouTube comments for haze ground truth v3, by the rule in haze_ground_truth_v3_collection.md.

Two steps:
  candidates  --countries MY ID --windows W2
      From the frozen pool (feasibility/videos.csv): videos published in the window by a channel whose set country
      is the country, sorted by comment count, with title and description start (fetched, 1 unit per 50 videos).
      Writes youtube/candidates_<C>_<W>.csv for the hand relevance check (decisions go in youtube/relevance.csv:
      country, window, video_id, relevant (yes/no), reason).
  comments    --countries MY ID --windows W2
      For the first 5 relevant videos per cell in relevance.csv (comment-count order), fetch up to 200 top-level
      comments in relevance order, plus author channel countries. Writes youtube/comments/<C>_<W>.jsonl.

Top-up by round (rule in haze_ground_truth_v3_collection.md, fixed 2026-12-06):
  round-counts       comments per country and simulated round, by comment date (no API call)
  topup-candidates   for each cell under 200: pool videos published in the round, not yet collected, by comment
                     count -> youtube/candidates_topup_<C>_<R>.csv (relevance decisions go in relevance_topup.csv)
  topup-comments     fetch relevant candidates in order until the cell reaches 200 (at most 10 videos)
                     -> youtube/comments/topup_<C>_<R>.jsonl

Quota: about 2 units per video for comments plus 1 per 50 authors. Free.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
YT = ROOT / "research_news_sources" / "youtube"
POOL = YT / "feasibility" / "videos.csv"
API = "https://www.googleapis.com/youtube/v3"
WINDOWS = {
    "W1": ("2026-09-04", "2026-10-09"),
    "W2": ("2026-10-09", "2026-10-16"),
    "W3": ("2026-10-16", "2026-10-26"),
    "W4": ("2026-10-26", "2026-11-15"),
    "W5": ("2026-11-15", "2026-12-01"),
}
PER_CELL = 5
PER_VIDEO = 200
# Simulated news rounds; a comment belongs to the round whose dates hold its posting date (UTC+8).
ROUNDS = [("R1", "2026-09-04"), ("R3", "2026-09-18"), ("R5", "2026-10-09"), ("R7", "2026-10-11"),
          ("R9", "2026-10-16"), ("R11", "2026-10-21"), ("R13", "2026-10-26"), ("R15", "2026-10-30"),
          ("R17", "2026-11-16")]
ROUNDS_END = "2026-12-01"
TOPUP_TARGET = 200
TOPUP_MAX_VIDEOS = 10


def sgt_date(ts):
    t = datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(timezone.utc).timestamp() + 8 * 3600
    return datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%d")


def round_of(date):
    if date < ROUNDS[0][1] or date >= ROUNDS_END:
        return None
    return [name for name, start in ROUNDS if date >= start][-1]


def round_dates(rnd):
    i = [n for n, _ in ROUNDS].index(rnd)
    return ROUNDS[i][1], (ROUNDS[i + 1][1] if i + 1 < len(ROUNDS) else ROUNDS_END)


def collected():
    """All comments collected so far: (counts per (country, round), set of video ids)."""
    counts, vids = {}, set()
    for f in (YT / "comments").glob("*.jsonl"):
        for line in open(f, encoding="utf-8"):
            r = json.loads(line)
            vids.add(r["video_id"])
            rnd = round_of(sgt_date(r["published"]))
            if rnd:
                k = (r["country_cell"], rnd)
                counts[k] = counts.get(k, 0) + 1
    return counts, vids


def fetch_video(key, vid, base, stamp):
    rows, token = [], None
    while len(rows) < PER_VIDEO:
        params = dict(part="snippet", videoId=vid, maxResults=100, order="relevance", textFormat="plainText")
        if token:
            params["pageToken"] = token
        d, e = get(key, "commentThreads", **params)
        if e:
            print(f"  {vid}: {e}")
            break
        for t in d.get("items", []):
            if len(rows) >= PER_VIDEO:
                break
            s = t["snippet"]["topLevelComment"]["snippet"]
            rows.append(dict(base, video_id=vid, comment_id=t["snippet"]["topLevelComment"]["id"],
                             author_channel_id=s.get("authorChannelId", {}).get("value", ""),
                             published=s.get("publishedAt", ""), likes=s.get("likeCount", 0),
                             replies=t["snippet"].get("totalReplyCount", 0),
                             text=s.get("textDisplay", ""), collected=stamp))
        token = d.get("nextPageToken")
        if not token:
            break
    return rows


def author_countries(key, rows):
    authors = sorted({r["author_channel_id"] for r in rows if r["author_channel_id"]})
    country = {}
    for i in range(0, len(authors), 50):
        d, e = get(key, "channels", part="snippet", id=",".join(authors[i:i + 50]))
        for ch in (d or {}).get("items", []):
            country[ch["id"]] = ch["snippet"].get("country", "")
    for r in rows:
        r["author_country"] = country.get(r["author_channel_id"], "")
        r["after_window_end"] = r["published"][:10] > "2026-11-30"
    return rows


def thin_cells(countries):
    counts, _ = collected()
    return [(c, rnd, counts.get((c, rnd), 0)) for c in countries for rnd, _ in ROUNDS
            if counts.get((c, rnd), 0) < TOPUP_TARGET]


def round_pool(country, rnd, exclude):
    a, b = round_dates(rnd)
    seen, out = set(exclude), []
    for r in csv.DictReader(open(POOL, encoding="utf-8")):
        if r["channel_country"] != country or r["video_id"] in seen:
            continue
        d = sgt_date(r["published"])
        if a <= d < b:
            seen.add(r["video_id"])
            r["date_sgt"] = d
            out.append(r)
    out.sort(key=lambda r: -int(r["comments"]))
    return out


def round_counts(countries):
    counts, vids = collected()
    print("comments per country and round (by comment date, before language filtering):")
    for c in countries:
        print(c, " ".join(f"{rnd}={counts.get((c, rnd), 0)}" for rnd, _ in ROUNDS))
    print(f"{len(vids)} videos collected")


def topup_candidates(key, countries):
    _, vids = collected()
    for c, rnd, n in thin_cells(countries):
        rows = round_pool(c, rnd, vids)
        desc = {}
        for i in range(0, len(rows), 50):
            d, e = get(key, "videos", part="snippet", id=",".join(r["video_id"] for r in rows[i:i + 50]))
            for v in (d or {}).get("items", []):
                desc[v["id"]] = v["snippet"].get("description", "")[:300].replace("\n", " ")
        path = YT / f"candidates_topup_{c}_{rnd}.csv"
        with open(path, "w", newline="", encoding="utf-8") as f:
            wr = csv.writer(f)
            wr.writerow(["rank", "video_id", "date_sgt", "comments", "channel", "query", "title", "description"])
            for i, r in enumerate(rows, 1):
                wr.writerow([i, r["video_id"], r["date_sgt"], r["comments"], r["channel"], r["query"], r["title"],
                             desc.get(r["video_id"], "")])
        print(f"{path.name}: {c} {rnd} has {n}; {len(rows)} candidates")


def topup_comments(key, countries):
    rel = list(csv.DictReader(open(YT / "relevance_topup.csv", encoding="utf-8")))
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for c, rnd, _ in thin_cells(countries):
        counts, vids = collected()
        n = counts.get((c, rnd), 0)
        yes = {r["video_id"] for r in rel if r["country"] == c and r["round"] == rnd and r["relevant"] == "yes"}
        order = [r["video_id"] for r in round_pool(c, rnd, vids) if r["video_id"] in yes]
        path = YT / "comments" / f"topup_{c}_{rnd}.jsonl"
        added = 0
        for vid in order:
            if n >= TOPUP_TARGET or added >= TOPUP_MAX_VIDEOS:
                break
            base = {"country_cell": c, "window": "", "round_cell": rnd}
            rows = author_countries(key, fetch_video(key, vid, base, stamp))
            with open(path, "a", encoding="utf-8") as f:
                for r in rows:
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
            got = sum(round_of(sgt_date(r["published"])) == rnd for r in rows if r["published"])
            n += got
            added += 1
            print(f"  {c} {rnd} {vid}: {len(rows)} comments, {got} in round; cell now {n}")
        print(f"{c} {rnd}: {n} after {added} added videos ({len(order)} relevant judged)")


def get(key, path, **params):
    params["key"] = key
    for attempt in range(3):
        r = requests.get(f"{API}/{path}", params=params, timeout=60)
        if r.status_code == 200:
            return r.json(), None
        if r.status_code >= 500:
            time.sleep(2 + attempt * 3)
            continue
        try:
            msg = r.json().get("error", {}).get("message", "")
        except Exception:
            msg = r.text[:200]
        return None, f"{r.status_code}: {msg}"
    return None, "5xx repeated"


def pool_cell(country, window):
    a, b = WINDOWS[window]
    seen, out = set(), []
    for r in csv.DictReader(open(POOL, encoding="utf-8")):
        if r["channel_country"] != country or r["video_id"] in seen:
            continue
        # published is UTC; compare in UTC+8 by date
        pub = datetime.fromisoformat(r["published"].replace("Z", "+00:00")).astimezone(
            timezone.utc).timestamp() + 8 * 3600
        d = datetime.fromtimestamp(pub, timezone.utc).strftime("%Y-%m-%d")
        if a <= d < b:
            seen.add(r["video_id"])
            r["date_sgt"] = d
            out.append(r)
    out.sort(key=lambda r: -int(r["comments"]))
    return out


def candidates(key, countries, windows):
    for c in countries:
        for w in windows:
            rows = pool_cell(c, w)
            desc = {}
            for i in range(0, len(rows), 50):
                ids = ",".join(r["video_id"] for r in rows[i:i + 50])
                d, e = get(key, "videos", part="snippet", id=ids)
                for v in (d or {}).get("items", []):
                    desc[v["id"]] = v["snippet"].get("description", "")[:300].replace("\n", " ")
            path = YT / f"candidates_{c}_{w}.csv"
            with open(path, "w", newline="", encoding="utf-8") as f:
                wr = csv.writer(f)
                wr.writerow(["rank", "video_id", "date_sgt", "comments", "channel", "query", "title", "description"])
                for i, r in enumerate(rows, 1):
                    wr.writerow([i, r["video_id"], r["date_sgt"], r["comments"], r["channel"], r["query"],
                                 r["title"], desc.get(r["video_id"], "")])
            print(f"{path.name}: {len(rows)} candidates")


def comments(key, countries, windows):
    rel = list(csv.DictReader(open(YT / "relevance.csv", encoding="utf-8")))
    out_dir = YT / "comments"
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for c in countries:
        for w in windows:
            order = [r["video_id"] for r in pool_cell(c, w)]
            yes = {r["video_id"] for r in rel if r["country"] == c and r["window"] == w and r["relevant"] == "yes"}
            chosen = [v for v in order if v in yes][:PER_CELL]
            if len(chosen) < PER_CELL:
                print(f"{c} {w}: only {len(chosen)} relevant videos judged")
            rows = []
            for vid in chosen:
                token, got = None, 0
                while got < PER_VIDEO:
                    params = dict(part="snippet", videoId=vid, maxResults=100, order="relevance",
                                  textFormat="plainText")
                    if token:
                        params["pageToken"] = token
                    d, e = get(key, "commentThreads", **params)
                    if e:
                        print(f"  {vid}: {e}")
                        break
                    for t in d.get("items", []):
                        if got >= PER_VIDEO:
                            break
                        s = t["snippet"]["topLevelComment"]["snippet"]
                        rows.append({
                            "country_cell": c, "window": w, "video_id": vid,
                            "comment_id": t["snippet"]["topLevelComment"]["id"],
                            "author_channel_id": s.get("authorChannelId", {}).get("value", ""),
                            "published": s.get("publishedAt", ""), "likes": s.get("likeCount", 0),
                            "replies": t["snippet"].get("totalReplyCount", 0),
                            "text": s.get("textDisplay", ""), "collected": stamp,
                        })
                        got += 1
                    token = d.get("nextPageToken")
                    if not token:
                        break
                print(f"  {c} {w} {vid}: {got} comments")
            authors = sorted({r["author_channel_id"] for r in rows if r["author_channel_id"]})
            country = {}
            for i in range(0, len(authors), 50):
                d, e = get(key, "channels", part="snippet", id=",".join(authors[i:i + 50]))
                for ch in (d or {}).get("items", []):
                    country[ch["id"]] = ch["snippet"].get("country", "")
            with open(out_dir / f"{c}_{w}.jsonl", "w", encoding="utf-8") as f:
                for r in rows:
                    r["author_country"] = country.get(r["author_channel_id"], "")
                    r["after_window_end"] = r["published"][:10] > "2026-11-30"
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
            print(f"{c} {w}: {len(rows)} comments from {len(chosen)} videos")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["candidates", "comments", "round-counts", "topup-candidates", "topup-comments"])
    ap.add_argument("--countries", nargs="+", default=["SG", "MY", "ID"])
    ap.add_argument("--windows", nargs="+", default=list(WINDOWS))
    a = ap.parse_args()
    if a.step == "round-counts":
        return round_counts(a.countries)
    load_dotenv(ROOT / ".env")
    key = os.environ.get("YOUTUBE_API_KEY", "").strip()
    if not key:
        sys.exit("YOUTUBE_API_KEY missing from .env")
    if a.step == "topup-candidates":
        return topup_candidates(key, a.countries)
    if a.step == "topup-comments":
        return topup_comments(key, a.countries)
    (candidates if a.step == "candidates" else comments)(key, a.countries, a.windows)


if __name__ == "__main__":
    main()
