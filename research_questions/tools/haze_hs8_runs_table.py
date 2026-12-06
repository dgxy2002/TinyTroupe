"""Tables across several HS8 runs, for the results summary (no model calls).

Usage (from the repo root):
  python research_questions/tools/haze_hs8_runs_table.py --scores hs8-score-pilot1 hs8-score-e2e2 hs8-score-e2e3 \
      --out hs8-summary-3runs

Each --scores folder is one run scored by haze_hs8_score.py (items + Haiku labels). Real side: the same relevant,
country-filtered YouTube labels as haze_hs8_score.report (real_cells). Writes research_questions/outputs/<out>/tables.md
and refuses an existing --out.

Definitions (as in the one-run summary):
- % = share of relevant posts (comments) scoring 3 or more in a window; "pooled" = MY, ID and SG posts together in
  each window; overall = mean over the 9 windows (windows without posts are left out). With several runs, each run is
  computed on its own and the runs are averaged.
- Hostility / support = the highest score towards any other country; level tables use the 1-5 means.
- Blamed and Wanted: a category is present in a window at 10% of posts, and the simulated side also needs at least
  2 posts. Mapping cells give the real side and the number of runs in which the simulated side has it.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import haze_hs8_score as hs  # noqa: E402
import haze_labeller as hl  # noqa: E402

DATES = ["4 Sep", "18 Sep", "9 Oct", "11 Oct", "16 Oct", "21 Oct", "26 Oct", "30 Oct", "16 Nov"]
NAMES = {"SG": "Singapore", "MY": "Malaysia", "ID": "Indonesia", "BN": "Brunei (control)"}
BLAMED_NAMES = {"own_government": "Own government", "indonesian_government": "Indonesian government",
                "other_government": "Other government", "companies_linked_to_sg_my": "SG/MY-linked companies",
                "companies_other": "Other companies", "smallholders_farmers": "Smallholders, farmers",
                "nature": "Nature", "indonesia_people": "Indonesia as a people"}
DEMAND_NAMES = {"apology": "Apology", "compensation_or_legal_action": "Compensation or legal action",
                "boycott_or_sanctions": "Boycott or sanctions", "action_against_companies": "Action against companies",
                "own_government_act": "Own government to act", "other_government_act": "Other government to act",
                "cooperation": "Cooperation"}


def levels(lab: dict, c: str) -> dict:
    tw = {t.get("country"): t for t in (lab.get("toward") or []) if isinstance(t, dict)}
    others = hs.OTHERS.get(c, ["ID", "MY", "SG"])
    return {"anger": lab.get("anger") or 1, "worry": lab.get("worry") or 1, "relief": lab.get("relief") or 1,
            "hostility": max([(tw.get(o) or {}).get("hostility") or 1 for o in others] or [1]),
            "support": max([(tw.get(o) or {}).get("support") or 1 for o in others] or [1])}


def row(lab: dict, c: str) -> dict:
    b = hl.binary(lab)
    lv = levels(lab, c)
    b["hostility"] = lv["hostility"] >= 3
    b["support"] = lv["support"] >= 3
    return {"bin": b, "lv": lv}


def load_sim(folder: str) -> dict:
    d = hs.out_dir(folder)
    items = {r["id"]: r for r in map(json.loads, open(d / "items.jsonl", encoding="utf-8"))}
    cells = defaultdict(list)
    for lab in map(json.loads, open(d / "labels_claude-haiku-5.5_a.jsonl", encoding="utf-8")):
        it = items.get(lab["id"])
        if it and lab.get("relevant"):
            cells[(it["country"], it["window"])].append(row(lab, it["country"]))
    return cells


def load_real() -> dict:
    items = {r["id"]: r for r in map(json.loads, open(hs.REAL / "items.jsonl", encoding="utf-8"))}
    cells = defaultdict(list)
    for lab in map(json.loads, open(hs.REAL_LABELS, encoding="utf-8")):
        it = items.get(lab["id"])
        if not it or not it.get("round"):
            continue
        c = it["country"]
        if lab.get("language") in hs.FIT.get(c, ()) and lab.get("writer") == "same" and lab.get("relevant"):
            cells[(c, it["round"])].append(row(lab, c))
    return cells


def get(cells: dict, c: str, w: str) -> list:
    if c == "POOL":
        return [x for k in ("SG", "MY", "ID") for x in cells.get((k, w), [])]
    return cells.get((c, w), [])


def pct(rows: list, dim: str) -> float | None:
    return sum(r["bin"][dim] for r in rows) / len(rows) if rows else None


def lvl(rows: list, dim: str) -> float | None:
    return sum(r["lv"][dim] for r in rows) / len(rows) if rows else None


def mean(xs: list) -> float | None:
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def f_pct(x):
    return "–" if x is None else f"{x * 100:.0f}"


def f_lvl(x):
    return "–" if x is None else f"{x:.1f}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--scores", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out_d = hs.out_dir(a.out)
    if out_d.exists():
        sys.exit(f"{out_d} exists; choose a new --out")
    sims = [load_sim(s) for s in a.scores]
    real = load_real()
    n = len(sims)
    W = hs.WINDOWS
    real_of = lambda c, w: get(real, "POOL" if c in ("POOL", "BN") else c, w)  # noqa: E731
    out = [f"# HS8 tables across {n} runs", "", "Score folders: " + ", ".join(a.scores) + ".",
           "Values: simulated (mean of runs) vs real. % = share scoring 3 or more; levels = 1-5 means. Brunei is "
           "compared with the pooled MY/SG/ID real line.", ""]

    def sim_series(c, dim, f):
        return [mean([f(get(s, c, w), dim) for s in sims]) for w in W]

    def overall(series):
        return mean(series)

    dims = ["anger", "worry", "relief", "hostility", "support"]
    # 1. overall pooled, %
    out += ["## 1. Overall, MY/ID/SG pooled (% scoring 3+, mean over the 9 windows)", "",
            "| Dimension | Simulated (mean) | " + " | ".join(f"Run {i + 1}" for i in range(n)) +
            " | Real | Simulated peak | Real peak |", "|---|---|" + "---|" * n + "---|---|---|"]
    for dim in dims:
        ss = sim_series("POOL", dim, pct)
        rs = [pct(real_of("POOL", w), dim) for w in W]
        per_run = [overall([pct(get(s, "POOL", w), dim) for w in W]) for s in sims]
        sp = max(range(len(W)), key=lambda i: ss[i] or 0)
        rp = max(range(len(W)), key=lambda i: rs[i] or 0)
        out.append(f"| {dim} | {f_pct(overall(ss))} | " + " | ".join(f_pct(x) for x in per_run) +
                   f" | {f_pct(overall(rs))} | {W[sp]} {f_pct(ss[sp])} | {W[rp]} {f_pct(rs[rp])} |")
    out.append("")
    # 2. by round, pooled %
    out += ["## 2. By round, pooled (% scoring 3+; simulated mean of runs / real)", "",
            "| | " + " | ".join(W) + " |", "|---|" + "---|" * len(W)]
    for dim in dims:
        ss = sim_series("POOL", dim, pct)
        rs = [pct(real_of("POOL", w), dim) for w in W]
        out.append(f"| {dim} | " + " | ".join(f"{f_pct(x)} / {f_pct(y)}" for x, y in zip(ss, rs)) + " |")
    out.append("")
    # 3. by country, % and levels
    for f, fmt, title in ((pct, f_pct, "% scoring 3+"), (lvl, f_lvl, "mean level 1-5")):
        out += [f"## 3{'a' if f is pct else 'b'}. By country ({title}; mean over windows; simulated vs real)", "",
                "| Country | " + " | ".join(d.capitalize() for d in dims) + " |", "|---|" + "---|" * len(dims)]
        for c in ("SG", "MY", "ID", "BN", "POOL"):
            cells = []
            for dim in dims:
                s = overall(sim_series(c, dim, f))
                r = overall([f(real_of(c, w), dim) for w in W])
                cells.append(f"{fmt(s)} vs {fmt(r)}")
            out.append(f"| {NAMES.get(c, 'MY, ID, SG pooled')} | " + " | ".join(cells) + " |")
        out.append("")
    # 3c. per run, by country, anger % and hostility %
    out += ["## 3c. Run by run (pooled MY/ID/SG, % scoring 3+, mean over windows)", "",
            "| Run | " + " | ".join(d.capitalize() for d in dims) + " | Relevant posts |",
            "|---|" + "---|" * (len(dims) + 1)]
    for i, s in enumerate(sims):
        nrel = sum(len(get(s, "POOL", w)) for w in W)
        out.append(f"| {a.scores[i]} | " + " | ".join(f_pct(overall([pct(get(s, 'POOL', w), d) for w in W]))
                                                      for d in dims) + f" | {nrel} |")
    out.append("")
    # 4. levels by country and round
    for dim in dims:
        out += [f"## 4. {dim.capitalize()} by round (mean level 1-5; simulated mean of runs / real)", "",
                "| | " + " | ".join(DATES) + " |", "|---|" + "---|" * len(W)]
        for c in ("SG", "MY", "ID", "BN"):
            ss = sim_series(c, dim, lvl)
            rs = [lvl(real_of(c, w), dim) for w in W]
            out.append(f"| {NAMES[c]} | " + " | ".join(f"{f_lvl(x)} / {f_lvl(y)}" for x, y in zip(ss, rs)) + " |")
        out.append("")
    # 5. blamed / wanted mapping
    for prefix, names, title in (("blamed:", BLAMED_NAMES, "Blamed"), ("demand:", DEMAND_NAMES, "Wanted")):
        for c in ("SG", "MY", "ID"):
            lines = []
            tally = {"hit": 0, "miss": 0, "fa": 0}
            for k, nm in names.items():
                cat = prefix + k
                cells, any_ = [], False
                for w in W:
                    rc = real_of(c, w)
                    rp = bool(rc) and pct(rc, cat) >= 0.10
                    k_runs = 0
                    for s in sims:
                        rows = get(s, c, w)
                        cnt = sum(r["bin"][cat] for r in rows)
                        k_runs += bool(rows) and cnt / len(rows) >= 0.10 and cnt >= 2
                        if rc:
                            sp = bool(rows) and cnt / len(rows) >= 0.10 and cnt >= 2
                            tally["hit" if rp and sp else "miss" if rp else "fa" if sp else "none"] = \
                                tally.get("hit" if rp and sp else "miss" if rp else "fa" if sp else "none", 0) + 1
                    if rp or k_runs:
                        any_ = True
                    cells.append(("real" if rp else "") + ("; " if rp and k_runs else "") +
                                  (f"sim {k_runs}/{n}" if k_runs else ""))
                if any_:
                    lines.append(f"| {nm} | " + " | ".join(cells) + " |")
            out += [f"## 5. {title}: {NAMES[c]} (real present at 10%; sim = runs with it present)", "",
                    f"Cells summed over runs: hits {tally['hit']}, misses {tally['miss']}, false alarms {tally['fa']}.",
                    "", "| | " + " | ".join(DATES) + " |", "|---|" + "---|" * len(W)] + lines + [""]
    out_d.mkdir(parents=True)
    (out_d / "tables.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
