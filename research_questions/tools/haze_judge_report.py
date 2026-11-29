"""Judge results for one or more runs: overall, by country, by news stage, and stage x country (user, 2026-11-29).

Reads the similarity judge's two passes per run (public scores_long.csv and, if present, government
gov_scores_long.csv) and prints a markdown report. Works for judge v2 and v3 folders; never pools the two versions.

    python research_questions/tools/haze_judge_report.py \
        --passes haze-similarity-v3-hs7a-pilot1-a haze-similarity-v3-hs7a-pilot1-b [--md path/to/report.md]

--passes takes pairs (a b) of judge folders under research_questions/outputs, one pair per run. Values follow
haze_hs6_summary.py: each judge dimension is match 1, partly 0.5, mismatch 0 (no_data left out), averaged over the two
passes; a dimension's value in a slice is its mean per run, then averaged over runs; a summary dimension is the
equal-weight mean of its judge dimensions. "Overall" is the judge's own 0-10 rating. Every figure is shown for the
real stage (matched) and the wrong-stage control. Sign tests use stage x country pairs averaged over runs.
"""

from __future__ import annotations

import argparse
import sys
from math import comb
from pathlib import Path

import pandas as pd

OUT = Path(__file__).resolve().parents[1] / "outputs"
VAL = {"match": 1.0, "partly": 0.5, "mismatch": 0.0}
PEOPLE = {"Feel": ["emotion", "triggers"], "Blame": ["blame", "framing", "division"], "Others": ["stance"],
          "Act": ["actions", "demands"]}
GOVS = {"Tone": ["tone"], "Foresight": ["anticipation"], "Moves": ["specificity", "cooperation", "conflict"]}
NAMES = {"MY": "Malaysia", "ID": "Indonesia", "SG": "Singapore", "BN": "Brunei"}


def sign(w: int, l: int) -> float:
    n, k = w + l, max(w, l)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k, n + 1)) / 2 ** n) if n else 1.0


def load(a: str, b: str, gov: bool) -> tuple[pd.DataFrame, pd.DataFrame] | None:
    name, tk = ("gov_scores_long.csv", "truth") if gov else ("scores_long.csv", "truth_stage")
    if not (OUT / a / name).exists():
        return None
    pa, pb = pd.read_csv(OUT / a / name), pd.read_csv(OUT / b / name)
    pa, pb = pa[pa.dimension != "all"], pb[pb.dimension != "all"]
    m = pa.merge(pb, on=["run", "stage", "country", "kind", tk, "dimension"], suffixes=("_a", "_b"))
    m["v"] = (m.score_a.map(VAL) + m.score_b.map(VAL)) / 2
    m["run"] = a  # one pair of folders per run, so the folder names the run
    ov = m.drop_duplicates(["stage", "country", "kind"]).copy()
    ov["overall"] = (pd.to_numeric(ov.overall_a, errors="coerce") + pd.to_numeric(ov.overall_b, errors="coerce")) / 2
    return m.dropna(subset=["v"]), ov[["run", "stage", "country", "kind", "overall"]]


def dims_in(m: pd.DataFrame, kind: str, groups: dict) -> dict[str, float]:
    """Per run per dimension mean, averaged over runs; summary dimension = mean of its judge dimensions present."""

    per = m[m.kind == kind].groupby(["run", "dimension"]).v.mean().groupby("dimension").mean()
    out = {}
    for label, parts in groups.items():
        got = [per[p] for p in parts if p in per]
        out[label] = sum(got) / len(got) if got else float("nan")
    return out


def overall_in(ov: pd.DataFrame, kind: str) -> float:
    x = ov[ov.kind == kind]
    return x.groupby("run").overall.mean().mean() if len(x) else float("nan")


def fmt(x: float) -> str:
    return "–" if pd.isna(x) else f"{x:.2f}"


def section(title: str, m: pd.DataFrame, ov: pd.DataFrame, groups: dict, stages: list[int]) -> list[str]:
    lines = [f"## {title}", ""]
    labels = list(groups)
    head = "| | Overall (0-10) | " + " | ".join(labels) + " |"
    rule = "|---|---|" + "---|" * len(labels)

    def row(name: str, mm: pd.DataFrame, oo: pd.DataFrame) -> list[str]:
        r, c = dims_in(mm, "matched", groups), dims_in(mm, "control", groups)
        return [f"| {name}, real stage | {fmt(overall_in(oo, 'matched'))} | " + " | ".join(fmt(r[k]) for k in labels) + " |",
                f"| {name}, wrong stage | {fmt(overall_in(oo, 'control'))} | " + " | ".join(fmt(c[k]) for k in labels) + " |"]

    # overall, with the sign test on stage x country pairs averaged over runs
    piv = ov.pivot_table(index=["run", "country", "stage"], columns="kind", values="overall").dropna()
    pairs = piv.groupby(level=["country", "stage"]).mean() if len(piv) else piv
    w = int((pairs.get("matched", 0) > pairs.get("control", 0)).sum()) if len(pairs) else 0
    l = int((pairs.get("matched", 0) < pairs.get("control", 0)).sum()) if len(pairs) else 0
    lines += ["### Overall", "", head, rule, *row("All", m, ov), "",
              f"Real stage rated higher than the wrong stage in {w} of {len(pairs)} stage-country pairs, lower in {l} "
              f"(sign test p = {sign(w, l):.3f}).", ""]
    lines += ["### By country", "", head, rule]
    for code in [c for c in NAMES if c in set(m.country) | set(ov.country)]:
        lines += row(NAMES[code], m[m.country == code], ov[ov.country == code])
    lines += ["", "### By news stage", "", head, rule]
    for s in stages:
        if (m.stage == s).any() or (ov.stage == s).any():
            lines += row(f"Stage {s}", m[m.stage == s], ov[ov.stage == s])
    for code in [c for c in NAMES if c in set(m.country) | set(ov.country)]:
        lines += ["", f"### By news stage: {NAMES[code]}", "", head, rule]
        mc, oc = m[m.country == code], ov[ov.country == code]
        for s in stages:
            if (mc.stage == s).any() or (oc.stage == s).any():
                lines += row(f"Stage {s}", mc[mc.stage == s], oc[oc.stage == s])
    countries = [c for c in NAMES if c in set(ov.country)]
    lines += ["", "### Overall (0-10) by stage and country: real stage (wrong stage)", "",
              "| Stage | " + " | ".join(NAMES[c] for c in countries) + " |", "|---|" + "---|" * len(countries)]
    for s in stages:
        cells = []
        for c in countries:
            x = ov[(ov.stage == s) & (ov.country == c)]
            cells.append(f"{fmt(overall_in(x, 'matched'))} ({fmt(overall_in(x, 'control'))})" if len(x) else "–")
        lines.append(f"| {s} | " + " | ".join(cells) + " |")
    return lines + [""]


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--passes", nargs="+", required=True, help="pairs of judge folders: run1-a run1-b run2-a run2-b ...")
    p.add_argument("--md", help="also write the report to this markdown file (refuses an existing file)")
    args = p.parse_args()
    if len(args.passes) % 2:
        sys.exit("--passes needs pairs of folders (a b) per run")
    pairs = list(zip(args.passes[::2], args.passes[1::2]))
    versions = {(OUT / a / "version.txt").read_text().strip() if (OUT / a / "version.txt").exists()
                else "haze-similarity-v2" for a, _ in pairs}
    if len(versions) > 1:
        sys.exit(f"judge versions differ ({versions}); never pool them")
    lines = [f"# Judge report ({versions.pop()}, {len(pairs)} run{'s' if len(pairs) > 1 else ''})", "",
             "Each cell: closeness to what really happened, 0 to 1 for the summary dimensions (match 1, partly 0.5, "
             "mismatch 0) and the judge's own 0-10 rating; real stage against a wrong stage (control).", ""]
    for gov, title, groups, stages in ((False, "People", PEOPLE, list(range(1, 9))),
                                       (True, "Governments", GOVS, list(range(1, 8)))):
        loaded = [load(a, b, gov) for a, b in pairs]
        if any(x is None for x in loaded):
            continue
        m = pd.concat([x[0] for x in loaded])
        ov = pd.concat([x[1] for x in loaded]).dropna(subset=["overall"])
        # Overall ratings only where a stage-country has both a real-stage and a wrong-stage rating (like for like,
        # as in haze_hs6_summary.py).
        both = ov.groupby(["run", "country", "stage"]).kind.transform("nunique") == 2
        ov = ov[both]
        lines += section(title, m, ov, groups, stages)
    text = "\n".join(lines)
    print(text)
    if args.md:
        path = Path(args.md)
        if path.exists():
            sys.exit(f"{path} exists; choose a new --md")
        path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
