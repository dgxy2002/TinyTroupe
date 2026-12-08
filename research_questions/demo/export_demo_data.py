"""Export one HS8 society run into a data file for the visual demo (demo/index.html).

Reads the run's transcript, the labeller's labels for its posts (if a score folder is given) and the
aggregated simulated-vs-real lines (figures/hs8_data/lines.csv). Writes a JavaScript file that sets
window.DEMO_DATA, so the page works when opened straight from disk (no server, no fetch).

Nothing here calls a model. Real YouTube comments are never included: the real side is only the
aggregated percentages already in lines.csv.

Usage (from the repo root):
  python research_questions/demo/export_demo_data.py \
      --run research_questions/outputs/society-hs8-pilot1 \
      --scores research_questions/outputs/hs8-score-pilot1 --lines-run 1 \
      --out research_questions/demo/data/hs8-pilot1.js
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LINES = ROOT / "research_questions" / "figures" / "hs8_data" / "lines.csv"

COUNTRY = {"Singapore": "SG", "Malaysia": "MY", "Indonesia": "ID", "Brunei": "BN"}
FEED_COUNTRY = {"sg_feed": "SG", "my_feed": "MY", "id_feed": "ID", "bn_feed": "BN"}

# Role icon for each agent, chosen from the persona's role line (first match wins).
ROLE_ICONS = [
    ("Member of Parliament", "mp", "🏛️"), ("House of Representatives", "mp", "🏛️"),
    ("lawyer", "law", "⚖️"), ("law student", "student", "🎓"), ("university student", "student", "🎓"),
    ("NGO", "ngo", "🌱"), ("campaign group", "ngo", "🌱"), ("lecturer", "academic", "📚"),
    ("social media", "online", "📱"), ("posts on Instagram", "online", "📱"), ("videos", "online", "📱"),
    ("commentary account", "online", "📱"), ("posts on social media", "online", "📱"),
    ("smallholder", "farmer", "🌴"), ("stall", "trader", "🧺"), ("market trader", "trader", "🧺"),
    ("tour agency", "business", "💼"), ("small business", "business", "💼"), ("hawker", "elder", "🍜"),
    ("retired engineer", "elder", "🧓"), ("office worker", "worker", "💻"), ("ride-hailing", "driver", "🛵"),
]

# How thick the haze is drawn in each round, read from that round's news bulletin (quiet rounds repeat
# the round before). 0 = clear, 4 = worst. This is an illustration for the picture, not a measurement.
HAZE = {
    1: (2, "Singapore PSI 101, first unhealthy day; Serian (Sarawak) API 519"),
    3: (2, "Brunei PSI 164 in Belait (5 Sep); 32 areas in Malaysia unhealthy"),
    5: (3, "Singapore PSI 192 as the Grand Prix weekend begins"),
    7: (3, "Singapore unhealthy every day since 5 Oct"),
    9: (4, "Singapore PSI 226, 12th unhealthy day in a row; schools shut in Johor and elsewhere"),
    11: (2, "Brunei good after rain; Singapore PSI 85-140"),
    13: (1, "Singapore back to good-moderate after 18 unhealthy days"),
    15: (1, "No air readings in the news"),
    17: (0, "ASEAN centre: no transboundary smoke haze (12 Nov) after downpours"),
}
HEADLINES = {  # short title for each news round, written from that round's bulletin
    1: "Haze arrives: Singapore PSI passes 100",
    3: "Indonesia reports four deaths from the fires",
    5: "Singapore PSI 192 as the Grand Prix begins",
    7: "Indonesian official: \"we send oxygen\"",
    9: "PSI 226; Singapore serves notices on Indonesian firms",
    11: "Prabowo: fires caused by humans; gas exports questioned",
    13: "Indonesia cuts pipeline gas to Singapore",
    15: "Talks in Jakarta; police name 20 company suspects",
    17: "Rain clears the haze; Prabowo apologises",
}
HIGHLIGHTS = {3, 7, 9, 13, 17}
RAIN = {11, 13, 17}  # rounds whose bulletin reports rain or air improving after downpours

STRATEGY = re.compile(r"^\s*STRATEGY:\s*([A-Z_ ]+)\.\s*")


def role_of(role: str) -> tuple[str, str]:
    for needle, key, icon in ROLE_ICONS:
        # "NGO" is matched case-sensitively so it does not hit "Selangor".
        if (needle in role) if needle.isupper() else (needle.lower() in role.lower()):
            return key, icon
    return "parent", "🏠"


def short_role(role: str) -> str:
    # "Malaysian, a campaigner at an environmental NGO in Kuala Lumpur" -> "a campaigner at ..."
    return role.split(",", 1)[1].strip() if "," in role else role


def date_of(text: str) -> str:
    m = re.search(r"It is now ([^.]+?)\s*\d{4}\.", text or "")
    return m.group(1).strip() if m else ""


def news_items(text: str) -> list[str]:
    items = []
    for line in (text or "").split("\n"):
        m = re.match(r"\s*\d+\.\s+(.*)", line)
        if m:
            items.append(m.group(1).strip())
    return items


def load_labels(scores: Path | None) -> dict:
    """(agent, turn) -> compact label for each labelled simulated post."""
    if not scores:
        return {}
    items = {}
    for line in (scores / "items.jsonl").open(encoding="utf-8"):
        it = json.loads(line)
        items[it["id"]] = (it["agent"], it["turn"])
    out = {}
    lab_files = sorted(scores.glob("labels_*_a.jsonl"))
    for line in lab_files[0].open(encoding="utf-8"):
        lab = json.loads(line)
        key = items.get(lab["id"])
        if not key or not lab.get("relevant"):
            continue
        hos = max([t.get("hostility", 1) for t in lab.get("toward", [])] or [1])
        sup = max([t.get("support", 1) for t in lab.get("toward", [])] or [1])
        out[key] = {"anger": lab["anger"], "worry": lab["worry"], "relief": lab["relief"],
                    "hostility": hos, "support": sup, "blamed": lab.get("blamed", [])}
    return out


def load_lines(run: int) -> dict:
    rows = list(csv.DictReader(LINES.open(encoding="utf-8")))
    out: dict = {}
    for r in rows:
        if r["country"] not in ("POOL", "SG", "MY", "ID", "BN"):
            continue
        sim = r.get(f"sim_pct_run{run}", "")
        out.setdefault(r["country"], {}).setdefault(r["dimension"], []).append({
            "round": r["round"], "date": r["date"],
            "sim": float(sim) if sim not in ("", None) else None,
            "real": float(r["real_pct"]) if r["real_pct"] not in ("", None) else None,
        })
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True, help="run folder with transcripts/R01.json")
    ap.add_argument("--scores", help="score folder with items.jsonl and labels_*_a.jsonl")
    ap.add_argument("--lines-run", type=int, default=1, help="which run's column in lines.csv (pilot = 1)")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    run = Path(args.run).resolve()
    d = json.loads((run / "transcripts" / "R01.json").read_text(encoding="utf-8"))
    labels = load_labels(Path(args.scores) if args.scores else None)

    agents = []
    name_to_id = {}
    for aid, a in sorted(d["society"]["agents"].items()):
        key, icon = role_of(a["role"])
        name_to_id[a["name"]] = aid
        agents.append({"id": aid, "name": a["name"], "age": a["age"], "country": COUNTRY[a["country"]],
                       "role": short_role(a["role"]), "roleKey": key, "icon": icon,
                       "background": a.get("background", []), "priority": a.get("immediate_priority", "")})

    rounds = []
    last_haze = (0, "")
    for rec in d["round_records"]:
        r = rec["round"]
        news = rec.get("news") or ""
        if r in HAZE:
            last_haze = HAZE[r]
        date = date_of(news)
        if not date:
            obs = [e for e in d["events"] if e["round"] == r and e["type"] == "OBSERVE" and e["channel"] == "date"]
            date = date_of(obs[0]["content"]) if obs else ""
        trending = [{"agent": e["agent"], "feed": FEED_COUNTRY.get(e["channel"], ""), "replies": e.get("replies", 0),
                     "text": e["content"]}
                    for e in d["events"] if e["round"] == r and e["type"] == "TRENDING"]
        rounds.append({"round": r, "date": date, "isNews": bool(news), "news": news_items(news),
                       "headline": HEADLINES.get(r, ""), "highlight": r in HIGHLIGHTS,
                       "haze": last_haze[0], "hazeNote": last_haze[1], "rain": r in RAIN,
                       "trending": trending, "turns": []})

    by_round = {x["round"]: x for x in rounds}
    turns: dict = {}
    for e in d["events"]:
        if e["agent"] == "Environment" or e["type"] in ("OBSERVE", "TRENDING"):
            continue
        k = (e["round"], e["turn"])
        t = turns.setdefault(k, {"agent": name_to_id.get(e["agent"], e["agent"]), "turn": e["turn"],
                                 "think": "", "strategy": "", "talk": [], "act": [], "place": e["channel"]})
        if e["type"] == "THINK" and not t["think"]:
            m = STRATEGY.match(e["content"])
            t["strategy"] = m.group(1).strip().title() if m else ""
            t["think"] = STRATEGY.sub("", e["content"]).strip()
        elif e["type"] == "TALK":
            t["talk"].append({"channel": e["channel"], "target": e.get("target") or "", "text": e["content"],
                              "label": labels.get((e["agent"], e["turn"]))})
        elif e["type"] == "ACT":
            t["act"].append(e["content"])
    for (r, _), t in sorted(turns.items()):
        t["silent"] = not t["talk"] and not t["act"]
        by_round[r]["turns"].append(t)

    out = {
        "title": "HS8 haze society, pilot run",
        "source": str(run.relative_to(ROOT)).replace("\\", "/"),
        "model": d["run"].get("simulation_model", ""),
        "agents": agents,
        "rounds": rounds,
        "lines": load_lines(args.lines_run),
        "linesRun": args.lines_run,
    }
    dst = Path(args.out)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text("window.DEMO_DATA = " + json.dumps(out, ensure_ascii=False) + ";\n", encoding="utf-8")
    n_turns = sum(len(x["turns"]) for x in rounds)
    n_lab = sum(1 for x in rounds for t in x["turns"] for p in t["talk"] if p["label"])
    print(f"wrote {dst} ({dst.stat().st_size // 1024} KB): {len(agents)} agents, {len(rounds)} rounds, "
          f"{n_turns} turns, {n_lab} labelled posts")


if __name__ == "__main__":
    main()
