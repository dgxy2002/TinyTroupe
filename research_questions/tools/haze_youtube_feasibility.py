"""YouTube feasibility check for haze ground truth v3 (counts only; no coding of what comments say).

For each country query and date window: search videos (YouTube Data API v3), get their statistics and
channel countries, then read one page (up to 100) of top-level comments from the 3 most-commented videos
to measure (a) how many comment authors have a channel country set and (b) a rough language split.

Quota: search 100 units per call (25 calls = 2,500), everything else 1 unit per call. Free daily quota 10,000.
Writes counts to research_news_sources/youtube/feasibility/ (gitignored). Comment text is not saved.

Usage: python research_questions/tools/haze_youtube_feasibility.py
"""
from __future__ import annotations

import csv
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

import requests
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "research_news_sources" / "youtube" / "feasibility"
API = "https://www.googleapis.com/youtube/v3"

WINDOWS = {
    "W1": ("2026-09-04", "2026-10-09"),
    "W2": ("2026-10-09", "2026-10-16"),
    "W3": ("2026-10-16", "2026-10-26"),
    "W4": ("2026-10-26", "2026-11-15"),
    "W5": ("2026-11-15", "2026-12-01"),
}
# (country, query, regionCode, relevanceLanguage)
QUERIES = [
    ("SG", "haze Singapore", "SG", "en"),
    ("MY", "jerebu", "MY", "ms"),
    ("MY", "haze Malaysia", "MY", "en"),
    ("ID", "kabut asap", "ID", "id"),
    ("ID", "karhutla", "ID", "id"),
]
TZ = "T00:00:00+08:00"

EN = set("the and is this they our we you not to of it that are was have for with".split())
MSID = set("yang dan ini itu tidak ke di dengan untuk kita saya aku dari ada juga".split())
ID_MARK = set("nggak gak enggak banget udah aja sih dong kok gimana kayak emang".split())
MY_MARK = set("tak nak sebab dah kerajaan je ni tu lah boleh".split())


def lang(text: str) -> str:
    words = re.findall(r"[a-z]+", text.lower())
    en = sum(w in EN for w in words)
    ms = sum(w in MSID or w in ID_MARK or w in MY_MARK for w in words)
    if en == 0 and ms == 0:
        return "unknown"
    if en >= ms:
        return "en"
    idm = sum(w in ID_MARK for w in words)
    mym = sum(w in MY_MARK for w in words)
    if idm > mym:
        return "ms_id:id-marked"
    if mym > idm:
        return "ms_id:my-marked"
    return "ms_id:unmarked"


def get(key: str, path: str, **params):
    params["key"] = key
    r = requests.get(f"{API}/{path}", params=params, timeout=60)
    if r.status_code != 200:
        msg = r.json().get("error", {}).get("message", r.text[:200]) if r.headers.get("content-type", "").startswith("application/json") else r.text[:200]
        return None, f"{r.status_code}: {msg}"
    return r.json(), None


def chunks(xs, n=50):
    for i in range(0, len(xs), n):
        yield xs[i:i + n]


def main() -> int:
    load_dotenv(ROOT / ".env")
    key = os.environ.get("YOUTUBE_API_KEY", "").strip()
    if not key:
        print("YOUTUBE_API_KEY missing from .env")
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    units = 0
    video_rows, cell_rows = [], []
    for country, q, region, rl in QUERIES:
        for w, (a, b) in WINDOWS.items():
            data, err = get(key, "search", part="snippet", q=q, type="video", maxResults=50, order="relevance",
                            regionCode=region, relevanceLanguage=rl,
                            publishedAfter=a + TZ, publishedBefore=b + TZ)
            units += 100
            if err:
                print(f"search {country} {q} {w}: {err}")
                if err.startswith("403"):
                    return 2
                continue
            items = data.get("items", [])
            ids = [it["id"]["videoId"] for it in items]
            stats, chans = {}, {}
            for ch in chunks(ids):
                d, e = get(key, "videos", part="statistics,snippet", id=",".join(ch))
                units += 1
                for v in (d or {}).get("items", []):
                    stats[v["id"]] = v
            ch_ids = sorted({v["snippet"]["channelId"] for v in stats.values()})
            for ch in chunks(ch_ids):
                d, e = get(key, "channels", part="snippet", id=",".join(ch))
                units += 1
                for c in (d or {}).get("items", []):
                    chans[c["id"]] = c["snippet"].get("country", "")
            for vid in ids:
                v = stats.get(vid)
                if not v:
                    continue
                video_rows.append({
                    "country": country, "query": q, "window": w, "video_id": vid,
                    "published": v["snippet"]["publishedAt"], "channel": v["snippet"]["channelTitle"],
                    "channel_country": chans.get(v["snippet"]["channelId"], ""),
                    "title": v["snippet"]["title"],
                    "comments": int(v["statistics"].get("commentCount", 0) or 0),
                    "views": int(v["statistics"].get("viewCount", 0) or 0),
                })
            # comments from the 3 most-commented videos in this cell
            cell_videos = sorted((r for r in video_rows if r["query"] == q and r["window"] == w),
                                 key=lambda r: -r["comments"])[:3]
            n_read, author_ids, langs, disabled = 0, [], Counter(), 0
            for r in cell_videos:
                if r["comments"] == 0:
                    continue
                d, e = get(key, "commentThreads", part="snippet", videoId=r["video_id"], maxResults=100,
                           order="relevance", textFormat="plainText")
                units += 1
                if e:
                    disabled += 1
                    continue
                for t in d.get("items", []):
                    s = t["snippet"]["topLevelComment"]["snippet"]
                    n_read += 1
                    langs[lang(s.get("textDisplay", ""))] += 1
                    aid = s.get("authorChannelId", {}).get("value")
                    if aid:
                        author_ids.append(aid)
            author_country = Counter()
            for ch in chunks(sorted(set(author_ids))):
                d, e = get(key, "channels", part="snippet", id=",".join(ch))
                units += 1
                for c in (d or {}).get("items", []):
                    author_country[c["snippet"].get("country", "") or "none"] += 1
            n_auth = sum(author_country.values())
            cell = [r for r in video_rows if r["query"] == q and r["window"] == w]
            cell_rows.append({
                "country": country, "query": q, "window": w, "videos_found": len(cell),
                "videos_with_comments": sum(r["comments"] > 0 for r in cell),
                "total_comments": sum(r["comments"] for r in cell),
                "top3_comments": sum(r["comments"] for r in cell_videos),
                "comments_read": n_read, "comment_pages_failed": disabled,
                "authors": n_auth,
                "authors_with_country": n_auth - author_country.get("none", 0),
                "author_countries": json.dumps({k: v for k, v in author_country.most_common() if k != "none"}),
                "lang": json.dumps(dict(langs.most_common())),
            })
            print(f"{country} {q!r} {w}: {len(cell)} videos, {cell_rows[-1]['total_comments']} comments, "
                  f"read {n_read}, authors {n_auth} ({cell_rows[-1]['authors_with_country']} with country)")
    for name, rows in (("videos.csv", video_rows), ("cells.csv", cell_rows)):
        if rows:
            with open(OUT / name, "w", newline="", encoding="utf-8") as f:
                wr = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
                wr.writeheader()
                wr.writerows(rows)
    print(f"quota units used: about {units}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
