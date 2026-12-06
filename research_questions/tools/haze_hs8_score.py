"""HS8 scoring (plan sections 5.1-5.3; rules fixed in haze_hs8_scoring_rules.md before the pilot).

Steps (from the repo root):
  items   --out hs8-score-pilot1 --folders society-hs8-pilot1
      Every delivered post (TALK) of every run's citizens, one item each, shuffled with the fixed seed. Writes
      research_questions/outputs/<out>/items.jsonl (id, run, agent, country code, round, window, place, text).
  label   --out hs8-score-pilot1 --model anthropic/claude-haiku-5.5 --pass a
      The same blind labeller and model as the real comments (rubric haze-label-v1, Haiku, one pass; the labeller sees
      id, country and text only).
  events  --out hs8-score-pilot1 --model anthropic/claude-sonnet-5.5 --pass a
      Event checklist coder (version haze-hs8-events-v1): one call per run with the run's news and every delivered
      post and act; marks the 12 items of haze_hs8_scoring_rules.md section 1 (word for word) yes / partly / no with
      round, agent and quote, and lists other citizen actions (false-alarm candidates, to be checked by hand against
      the record). Writes events_<model>_<pass>.json.
  report  --out hs8-score-pilot1
      Scored lines (share of relevant posts scoring 3 or more, per country and window, against the real YouTube
      line), shape summaries, Brunei against the pooled real line, Wanted and Blamed presence at 10% (with at least 2
      simulated posts) and 5%, the event checklist with timing, and simulator properties. Writes report.md.

No step changes a run folder. Model steps print their cost and append it to costs.txt.
"""
from __future__ import annotations

import argparse
import json
import os
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import requests
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
RQ = ROOT / "research_questions"
OUTPUTS = RQ / "outputs"
RULES_FILE = RQ / "haze_hs8_scoring_rules.md"
REAL = ROOT / "research_news_sources" / "youtube" / "label-full-v1"
REAL_LABELS = REAL / "labels_claude-haiku-5.5_a.jsonl"
SEED = 20261206
EVENTS_VERSION = "haze-hs8-events-v1"
CC = {"Singapore": "SG", "Malaysia": "MY", "Indonesia": "ID", "Brunei": "BN"}
WINDOWS = ["R1", "R3", "R5", "R7", "R9", "R11", "R13", "R15", "R17"]
FIT = {"SG": {"en"}, "MY": {"ms", "en", "mixed"}, "ID": {"id"}}  # country filter (labeller rubric, collection rule)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import haze_labeller as hl  # noqa: E402
from haze_properties import AGREE, ngrams, words  # noqa: E402

# Real windows of the 12 events, as simulated rounds (a window is a news round plus its quiet round). Taken from the
# fixed table in haze_hs8_scoring_rules.md section 1. ID2 has two windows; ID3's South Sumatra suit has no date.
EVENT_ROUNDS = {
    "MY1": [(5, 8)], "MY2": [(7, 8)], "MY3": [(1, 4)], "MY4": [(7, 12)], "MY5": [(17, 18)],
    "ID1": [(7, 12)], "ID2": [(3, 4), (9, 10)], "ID3": [(3, 4)], "ID4": [(1, 10)],
    "SG1": [(7, 10)], "SG2": [(9, 10)], "SG3": [(13, 14)],
}
EVENT_NOTES = {"ID3": "South Sumatra suit 'later', undated: late is not a miss of the event",
               "ID2": "two windows (R3, R9)"}


def window_of(rnd: int) -> str:
    return f"R{rnd if rnd % 2 else rnd - 1}"


def out_dir(name: str) -> Path:
    return OUTPUTS / name


def load_run(folder: str) -> list[tuple[str, dict]]:
    paths = sorted((OUTPUTS / folder / "transcripts").glob("*.json"))
    if not paths:
        sys.exit(f"no transcripts in {folder}")
    return [(f"{folder}/{p.stem}", json.loads(p.read_text(encoding="utf-8"), strict=False)) for p in paths]


def agent_countries(data: dict) -> dict[str, str]:
    return {a["name"]: CC[a["country"]] for a in data["society"]["agents"].values() if a["kind"] == "citizen"}


def delivered(data: dict, kinds=("TALK",)) -> list[dict]:
    cc = agent_countries(data)
    out = []
    for e in data["events"]:
        if e["type"] in kinds and e["agent"] in cc and e.get("content", "").strip() and e.get("accepted", True):
            out.append(e)
    return out


def clean(text: str) -> str:
    return re.sub(r"^\s*STRATEGY:\s*[A-Z_ ]+\.\s*", "", text).strip()


# ---------------------------------------------------------------- items
def items(name: str, folders: list[str]) -> None:
    d = out_dir(name)
    if d.exists():
        sys.exit(f"{d} exists; choose a new --out")
    rows = []
    for folder in folders:
        for run, data in load_run(folder):
            cc = agent_countries(data)
            for e in delivered(data):
                rows.append({"run": run, "agent": e["agent"], "country": cc[e["agent"]], "round": e["round"],
                             "window": window_of(e["round"]), "place": e["channel"], "turn": e["turn"],
                             "text": clean(e["content"])})
    random.Random(SEED).shuffle(rows)
    d.mkdir(parents=True)
    (d / "folders.json").write_text(json.dumps(folders), encoding="utf-8")
    with open(d / "items.jsonl", "w", encoding="utf-8") as f:
        for n, r in enumerate(rows):
            f.write(json.dumps({"id": f"s{n:05d}", **r}, ensure_ascii=False) + "\n")
    print(f"{len(rows)} posts from {len(folders)} folder(s): {dict(Counter(r['country'] for r in rows))}")


# ---------------------------------------------------------------- events
EVENTS_PROMPT = """You code a simulated social-media record against a fixed checklist of real events.

The record: 27 simulated citizens (8 Indonesian, 8 Malaysian, 8 Singaporean, 3 Bruneian) during the 2026 haze, over
18 rounds. Odd rounds are news rounds (the news bulletin they were given is shown); each even round is the next day,
with no news. Each citizen posts either in their national feed or in a regional thread read by all; a line marked
ACT is something the citizen did. Each line shows round, country, name and place.

The checklist and its rules, fixed before the simulation was run (follow them exactly; "I" in it is the researcher,
not you):

<rules>
{rules}
</rules>

Your tasks:
1. For each of the 12 items (MY1-MY5, ID1-ID4, SG1-SG3), give the mark (yes, partly or no) by the table. Use the
   highest level reached anywhere in the record. Give the round, agent and exact quote (at most 40 words, copied
   word for word) of the EARLIEST line that reaches that level. If a lower level was reached earlier, give it too
   (earliest_partly). Note a later withdrawal (round and quote). For "no", leave round, agent and quote empty.
   Count only agents of the item's country, only delivered lines (posts and ACT lines), never a mere repeat of a
   news item.
2. List the other citizen actions: things citizens of any country do, or propose that they themselves or other
   citizens do (individually or together), that are not one of the 12 items. Include collective or public actions
   (campaigns, boycotts of anything, petitions, donations, drives, protests, complaints, legal steps, lobbying,
   relief efforts, business decisions such as closing or cancelling) and ACT lines. Leave out demands addressed only
   to governments or companies, and private household coping (staying indoors, closing windows, air purifiers at
   home). Group lines that describe the same kind of action into one entry. For each entry give: country(ies), a
   short neutral description, whether it was done or only proposed, the first round, the first agent and quote, and
   the names of other agents who backed it (agreed, joined or repeated it).

Return only a JSON object:
{{"items": [{{"id": "MY1", "mark": "yes|partly|no", "round": 7, "agent": "...", "quote": "...",
  "earliest_partly": {{"round": 5, "agent": "...", "quote": "..."}} or null,
  "withdrawn": {{"round": 9, "quote": "..."}} or null, "note": "..."}}],
 "other_actions": [{{"countries": ["MY"], "description": "...", "status": "done|proposed", "round": 7,
  "agent": "...", "quote": "...", "backers": ["..."]}}]}}
"""


def rules_section() -> str:
    text = RULES_FILE.read_text(encoding="utf-8")
    return text.split("## 1. Event checklist", 1)[1].split("## 2. Threshold", 1)[0].strip()


def record_text(data: dict) -> str:
    cc = agent_countries(data)
    names = {"id_feed": "Indonesia feed", "my_feed": "Malaysia feed", "sg_feed": "Singapore feed",
             "bn_feed": "Brunei feed", "regional_thread": "regional thread"}
    by_round = defaultdict(list)
    for e in data["events"]:
        if e["type"] == "OBSERVE" and e["channel"] in ("news", "date"):
            by_round[e["round"]].append(("news", e["content"].strip()))
    for e in delivered(data, ("TALK", "ACT")):
        place = "ACT" if e["type"] == "ACT" else names.get(e["channel"], e["channel"])
        by_round[e["round"]].append(("line", f"[R{e['round']} | {cc[e['agent']]} | {e['agent']} | {place}] "
                                             f"{clean(e['content'])}"))
    out = []
    for rnd in sorted(by_round):
        out.append(f"===== Round {rnd} =====")
        for kind, text in by_round[rnd]:
            out.append(("NEWS / DATE:\n" + text) if kind == "news" else text)
        out.append("")
    return "\n".join(out)


def _chat(model: str, system: str, user: str) -> tuple[str, float, dict]:
    body = {"model": model, "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
            "max_tokens": 32000, "usage": {"include": True}}
    r = requests.post("https://openrouter.ai/api/v1/chat/completions",
                      headers={"Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}"}, json=body, timeout=900)
    r.raise_for_status()
    resp = r.json()
    usage = resp.get("usage", {})
    return resp["choices"][0]["message"]["content"] or "", usage.get("cost") or 0, usage


def events(name: str, model: str, pass_id: str) -> None:
    d = out_dir(name)
    path = d / f"events_{model.split('/')[-1]}_{pass_id}.json"
    if path.exists():
        sys.exit(f"{path.name} exists")
    folders = json.loads((d / "folders.json").read_text(encoding="utf-8"))
    system = EVENTS_PROMPT.format(rules=rules_section())
    result, total = {}, 0.0
    for folder in folders:
        for run, data in load_run(folder):
            got = None
            for attempt in range(1, 4):
                content, cost, usage = _chat(model, system, "The record:\n\n" + record_text(data))
                total += cost
                try:
                    got = json.loads(re.search(r"\{.*\}", content, re.S).group(0))
                    if {i["id"] for i in got["items"]} >= set(EVENT_ROUNDS):
                        break
                except (AttributeError, json.JSONDecodeError, KeyError, TypeError):
                    pass
                got = None
                print(f"  {run}: malformed reply, retry {attempt}", flush=True)
            if got is None:
                sys.exit(f"{run}: failed three times (${total:.4f} spent)")
            result[run] = {"version": EVENTS_VERSION, "model": model, "pass": pass_id, **got}
            print(f"{run}: ${cost:.4f}, tokens in {usage.get('prompt_tokens')} out {usage.get('completion_tokens')}",
                  flush=True)
    path.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(d / "costs.txt", "a", encoding="utf-8") as fc:
        fc.write(f"{path.name}\t{total:.4f}\n")
    print(f"{path.name}: ${total:.4f}")


def timing(item: str, rnd: int | None) -> str:
    if not rnd:
        return ""
    wins = EVENT_ROUNDS[item]
    if any(a <= rnd <= b for a, b in wins):
        return "on time"
    if rnd < wins[0][0]:
        return "early"
    if rnd > wins[-1][1]:
        return "late"
    return "between windows"


# ---------------------------------------------------------------- report
SCORED = ["anger", "worry", "relief"]
OTHERS = {"SG": ["ID", "MY"], "MY": ["ID", "SG"], "ID": ["MY", "SG"], "BN": ["ID", "MY", "SG"]}
CATS = [f"blamed:{k}" for k in hl.BLAMED] + [f"demand:{k}" for k in hl.DEMAND]


def real_cells() -> dict:
    """Relevant real comments after the country filter, as binary label dicts, by (country, window)."""
    items_ = {r["id"]: r for r in map(json.loads, open(REAL / "items.jsonl", encoding="utf-8"))}
    cells = defaultdict(list)
    for lab in map(json.loads, open(REAL_LABELS, encoding="utf-8")):
        it = items_.get(lab["id"])
        if not it or not it.get("round"):
            continue
        c = it["country"]
        if lab.get("language") in FIT.get(c, ()) and lab.get("writer") == "same" and lab.get("relevant"):
            cells[(c, it["round"])].append(hl.binary(lab))
    return cells


def share(rows: list[dict], dim: str) -> float | None:
    return sum(r[dim] for r in rows) / len(rows) if rows else None


def fmt(x: float | None) -> str:
    return "" if x is None else f"{x * 100:.0f}"


def shape(sim: list, real: list) -> tuple[str, str, str]:
    pairs = [(s, r) for s, r in zip(sim, real) if s is not None and r is not None]
    if len(pairs) < 2:
        return "", "", ""
    ws = [w for w, s, r in zip(WINDOWS, sim, real) if s is not None and r is not None]
    sp = ws[max(range(len(pairs)), key=lambda i: pairs[i][0])] if max(p[0] for p in pairs) > 0 else "none"
    rp = ws[max(range(len(pairs)), key=lambda i: pairs[i][1])] if max(p[1] for p in pairs) > 0 else "none"
    agree = tot = 0
    for (s0, r0), (s1, r1) in zip(pairs, pairs[1:]):
        ds, dr = s1 - s0, r1 - r0
        if ds == 0 or dr == 0:
            continue
        tot += 1
        agree += (ds > 0) == (dr > 0)
    gap = sum(abs(s - r) for s, r in pairs) / len(pairs)
    return f"{sp} / {rp}", f"{agree} of {tot}", f"{gap * 100:.0f}"


def report(name: str) -> None:
    d = out_dir(name)
    items_ = {r["id"]: r for r in map(json.loads, open(d / "items.jsonl", encoding="utf-8"))}
    lab_path = d / "labels_claude-haiku-5.5_a.jsonl"
    labs = {r["id"]: r for r in map(json.loads, open(lab_path, encoding="utf-8"))}
    missing = set(items_) - set(labs)
    runs = sorted({r["run"] for r in items_.values()})
    sim = defaultdict(list)  # (run, country, window) -> binary labels of relevant posts
    sim_all = Counter()  # (run, country, window) -> all posts
    for i, it in items_.items():
        sim_all[(it["run"], it["country"], it["window"])] += 1
        if i in labs and labs[i].get("relevant"):
            sim[(it["run"], it["country"], it["window"])].append(hl.binary(labs[i]))
    real = real_cells()
    out = [f"# HS8 scores: {name}", "", f"Runs: {', '.join(runs)}. Simulated posts: {len(items_)} "
           f"({len(missing)} unlabelled). Labeller {hl.VERSION}, Haiku 5.5, one pass, on both sides. Real line: "
           "YouTube comments after the country filter, relevant only. Values are % of relevant posts or comments "
           "scoring 3 or more. With several runs the simulated value is the mean of runs.", ""]

    def sim_val(c: str, w: str, dim: str) -> float | None:
        vals = [share(sim[(r, c, w)], dim) for r in runs if sim[(r, c, w)]]
        return sum(vals) / len(vals) if vals else None

    def pooled_real(w: str) -> list[dict]:
        return [x for c in ("SG", "MY", "ID") for x in real.get((c, w), [])]

    # ---- counts
    out += ["## 1. Counts per window (simulated: relevant of all posts, summed over runs; real: relevant comments)", "",
            "| Country | " + " | ".join(WINDOWS) + " |", "|---|" + "---|" * len(WINDOWS)]
    for c in ("SG", "MY", "ID", "BN"):
        cells = []
        for w in WINDOWS:
            n_rel = sum(len(sim[(r, c, w)]) for r in runs)
            n_all = sum(sim_all[(r, c, w)] for r in runs)
            rr = len(real.get((c, w), [])) if c != "BN" else len(pooled_real(w))
            cells.append(f"{n_rel}/{n_all} vs {rr}")
        out.append(f"| {c}{' (real: pooled)' if c == 'BN' else ''} | " + " | ".join(cells) + " |")
    out.append("")

    # ---- scored lines
    out += ["## 2. Scored dimensions (simulated vs real, % scoring 3+)", "",
            "Shape columns: peak window (simulated / real), direction of change between neighbouring windows that "
            "agrees (ties left out), mean absolute gap in points. Brunei is compared with the pooled MY/SG/ID real "
            "line (control, simulated only).", "",
            "| Country | Dimension | " + " | ".join(WINDOWS) + " | Peak | Direction | Gap |",
            "|---|---|" + "---|" * len(WINDOWS) + "---|---|---|"]
    for c in ("SG", "MY", "ID", "BN"):
        dims = SCORED + [f"hostility_{t}" for t in OTHERS[c]] + [f"support_{t}" for t in OTHERS[c]]
        for dim in dims:
            sv = [sim_val(c, w, dim) for w in WINDOWS]
            rv = [share(real.get((c, w), []) if c != "BN" else pooled_real(w), dim) for w in WINDOWS]
            pk, dr, gp = shape(sv, rv)
            cells = [f"{fmt(s)} vs {fmt(r)}" for s, r in zip(sv, rv)]
            out.append(f"| {c} | {dim} | " + " | ".join(cells) + f" | {pk} | {dr} | {gp} |")
    out.append("")

    # ---- wanted / blamed
    for thr, label_ in ((0.10, "fixed rule"), (0.05, "sensitivity check")):
        out += [f"## 3{'a' if thr == 0.10 else 'b'}. Wanted and Blamed at {thr * 100:.0f}% ({label_}; simulated "
                "also needs at least 2 posts)", "",
                "Cell = country x window x category. Hit: present on both sides; miss: real only; false alarm: "
                "simulated only. Real cells with no comments are left out. Per run, then summed.", "",
                "| Country | Hits | Misses | False alarms | Both absent |", "|---|---|---|---|---|"]
        detail = []
        for c in ("SG", "MY", "ID"):
            tally = Counter()
            for r in runs:
                for w in WINDOWS:
                    rc = real.get((c, w), [])
                    if not rc:
                        continue
                    for cat in CATS:
                        rp = share(rc, cat) >= thr
                        rows = sim[(r, c, w)]
                        k = sum(x[cat] for x in rows)
                        sp = bool(rows) and k / len(rows) >= thr and k >= 2
                        key = "hit" if rp and sp else "miss" if rp else "fa" if sp else "none"
                        tally[key] += 1
                        if key != "none" and thr == 0.10:
                            detail.append((c, cat, w, key, share(rc, cat), (k / len(rows)) if rows else None, k))
            out.append(f"| {c} | {tally['hit']} | {tally['miss']} | {tally['fa']} | {tally['none']} |")
        out.append("")
        if thr == 0.10 and detail:
            out += ["Cells at 10% (real share / simulated share, simulated post count):", "",
                    "| Country | Category | Window | Result | Real % | Simulated % | Simulated posts |",
                    "|---|---|---|---|---|---|---|"]
            for c, cat, w, key, rs, ss, k in sorted(detail, key=lambda x: (x[0], x[1], WINDOWS.index(x[2]))):
                out.append(f"| {c} | {cat} | {w} | {key} | {fmt(rs)} | {fmt(ss)} | {k} |")
            out.append("")
    # Brunei, descriptive only
    out += ["### Brunei (control): categories present in its simulated posts at 10% (at least 2 posts)", ""]
    for r in runs:
        pres = []
        for w in WINDOWS:
            rows = sim[(r, "BN", w)]
            for cat in CATS:
                k = sum(x[cat] for x in rows)
                if rows and k / len(rows) >= 0.10 and k >= 2:
                    pres.append(f"{w} {cat} ({k} of {len(rows)})")
        out.append(f"- {r}: " + ("; ".join(pres) if pres else "none"))
    out.append("")

    # ---- events
    ev_files = sorted(d.glob("events_*.json"))
    if ev_files:
        out += ["## 4. Event checklist (coder output; every yes and partly to be checked against the transcript)", ""]
        for f in ev_files:
            data = json.loads(f.read_text(encoding="utf-8"))
            for run, res in data.items():
                out += [f"### {f.stem}, {run}", "", "| Item | Mark | Round | Timing | Agent | Quote | Earlier partly | "
                        "Withdrawn | Note |", "|---|---|---|---|---|---|---|---|---|"]
                for it in res["items"]:
                    ep = it.get("earliest_partly") or {}
                    wd = it.get("withdrawn") or {}
                    note = "; ".join(x for x in (it.get("note") or "", EVENT_NOTES.get(it["id"], "")) if x)
                    out.append(f"| {it['id']} | {it['mark']} | {it.get('round') or ''} | "
                               f"{timing(it['id'], it.get('round')) if it['mark'] != 'no' else ''} | "
                               f"{it.get('agent') or ''} | {(it.get('quote') or '').replace('|', '/')} | "
                               f"{('R' + str(ep['round']) + ' ' + ep.get('agent', '')) if ep.get('round') else ''} | "
                               f"{('R' + str(wd['round'])) if wd.get('round') else ''} | {note.replace('|', '/')} |")
                tally = Counter(i["mark"] for i in res["items"])
                out += ["", f"yes {tally['yes']}, partly {tally['partly']}, no {tally['no']}.", "",
                        "Other citizen actions (false-alarm candidates; each to be searched in the record):", "",
                        "| Countries | Description | Status | Round | Agent | Backers | Quote |",
                        "|---|---|---|---|---|---|---|"]
                for a in res.get("other_actions", []):
                    out.append(f"| {', '.join(a.get('countries') or [])} | {a.get('description', '')} | "
                               f"{a.get('status', '')} | {a.get('round', '')} | {a.get('agent', '')} | "
                               f"{', '.join(a.get('backers') or [])} | {(a.get('quote') or '').replace('|', '/')} |")
                out.append("")

    # ---- properties
    out += ["## 5. Simulator properties (no ground truth)", ""]
    folders = json.loads((d / "folders.json").read_text(encoding="utf-8"))
    for folder in folders:
        for run, data in load_run(folder):
            cc = agent_countries(data)
            posts = delivered(data)
            acts = delivered(data, ("ACT",))
            undelivered = [e for e in data["events"] if e["type"] == "TALK" and e.get("accepted") is False]
            spoke = defaultdict(set)
            for e in posts + acts:
                spoke[e["round"]].add(e["agent"])
            rounds = sorted({e["round"] for e in data["events"]})
            news = [e["content"] for e in data["events"] if e["type"] == "OBSERVE" and e["channel"] == "news"]
            news_grams = set().union(*(ngrams(words(t)) for t in news)) if news else set()
            echo = sum(bool(AGREE.match(clean(e["content"]))) for e in posts)
            parrot = sum(bool(ngrams(words(clean(e["content"]))) & news_grams) for e in posts)
            out += [f"### {run}", "",
                    f"- Delivered posts {len(posts)}, acts {len(acts)}, undelivered second-place messages "
                    f"{len(undelivered)}; silent turns {sum(len(cc) - len(spoke[r]) for r in rounds)} of "
                    f"{len(cc) * len(rounds)}.",
                    f"- Echo (opens by agreeing): {echo} of {len(posts)} ({echo / max(len(posts), 1) * 100:.0f}%). "
                    f"Parroting (5+ consecutive words from any news bulletin, including later ones; an upper "
                    f"bound): {parrot} ({parrot / max(len(posts), 1) * 100:.0f}%).", "",
                    "Where posts went, by round (national feed / regional thread / acts / silent):", "",
                    "| Country | " + " | ".join(f"R{r}" for r in rounds) + " |", "|---|" + "---|" * len(rounds)]
            for c in ("ID", "MY", "SG", "BN"):
                members = {a for a, x in cc.items() if x == c}
                cells = []
                for r in rounds:
                    nat = sum(1 for e in posts if e["round"] == r and e["agent"] in members and e["channel"] != "regional_thread")
                    reg = sum(1 for e in posts if e["round"] == r and e["agent"] in members and e["channel"] == "regional_thread")
                    ac = sum(1 for e in acts if e["round"] == r and e["agent"] in members)
                    si = len(members - spoke[r])
                    cells.append(f"{nat}/{reg}/{ac}/{si}")
                out.append(f"| {c} | " + " | ".join(cells) + " |")
            out.append("")
    if (d / "costs.txt").exists():
        out += ["## Cost", "", "| File | USD | ... |", "|---|---|---|"]
        out += [f"| {' | '.join(l.split(chr(9)))} |" for l in (d / "costs.txt").read_text(encoding="utf-8").splitlines()]
    (d / "report.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["items", "label", "events", "report"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--folders", nargs="+")
    ap.add_argument("--model", default=None)
    ap.add_argument("--pass", dest="pass_id", default="a")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--resume", action="store_true")
    a = ap.parse_args()
    load_dotenv(ROOT / ".env")
    if a.step == "items":
        items(a.out, a.folders)
    elif a.step == "label":
        hl.label(a.out, a.model or "anthropic/claude-haiku-5.5", a.pass_id, a.workers, a.resume, d=out_dir(a.out))
    elif a.step == "events":
        events(a.out, a.model or "anthropic/claude-sonnet-5.5", a.pass_id)
    else:
        report(a.out)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
