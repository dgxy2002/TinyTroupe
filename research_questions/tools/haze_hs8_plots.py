"""Figures for the HS8 results summary: simulated vs real by round, and one-to-one maps (no model calls).

Usage (from the repo root):
  python research_questions/tools/haze_hs8_plots.py --scores hs8-score-pilot1 hs8-score-e2e2 hs8-score-e2e3 \
      --out research_questions/figures/hs8

Writes PNGs into --out (refuses an existing folder):
- lines_overall.png: MY, ID and SG pooled; one panel per dimension; simulated (mean of runs) vs real.
- lines_<SG|MY|ID|BN>.png: the same for each country (Brunei against the pooled MY/SG/ID real line).
- blamed_<SG|MY|ID>.png: who is blamed, category x round; top half real, bottom half simulated (runs with it).
- did_events.png: the 12 real events; top half the real window, bottom half the round each run first did it.

Values come from haze_hs8_runs_table (same definitions as tables.md): % = share of relevant posts (comments) scoring 3
or more; hostility and support = highest score towards any other country; Blamed present at 10% of posts, with at least
2 simulated posts. Did marks are the event coder's pass a marks (kept after the hand check, see each check.md).
The real side needs research_news_sources/youtube/label-full-v1/ (gitignored).
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import haze_hs8_runs_table as t  # noqa: E402

hs = t.hs
SIM, REAL = "#257de0", "#f47230"  # categorical slots 1 and 2 (validated: CVD dE 26.6, normal 35.2)
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
DIMS = ["anger", "worry", "relief", "hostility", "support"]
TITLES = {"anger": "Anger", "worry": "Worry", "relief": "Relief", "hostility": "Hostility to another country",
          "support": "Support for another country"}
XL = [f"{r}\n{d}" for r, d in zip(hs.WINDOWS, t.DATES)]
THIN = 10  # cells with fewer posts (simulated, summed over runs) are drawn hollow
EVENTS = [("MY1", "MY boycott of Indonesian products"), ("MY2", "MY mockery of \"oxygen\""),
          ("MY3", "MY NGO protest or march"), ("MY4", "MY MPs ask for haze law / compensation"),
          ("MY5", "MY mockery of Prabowo's apology"), ("ID1", "ID online apologies to neighbours"),
          ("ID2", "ID street protests"), ("ID3", "ID lawsuit or class action"), ("ID4", "ID mutual aid"),
          ("SG1", "SG mask buying; shelters little used"), ("SG2", "SG petition / campaign for prosecutions"),
          ("SG3", "SG hostile retaliation idea")]

plt.rcParams.update({"font.size": 9, "axes.edgecolor": GRID, "axes.labelcolor": INK2, "xtick.color": INK2,
                     "ytick.color": INK2, "text.color": INK, "axes.titlesize": 10, "axes.titleweight": "bold",
                     "axes.titlecolor": INK, "figure.dpi": 150, "savefig.bbox": "tight"})


def series(sims, real, c, dim):
    sim = [t.mean([t.pct(t.get(s, c, w), dim) for s in sims]) for w in hs.WINDOWS]
    n_sim = [sum(len(t.get(s, c, w)) for s in sims) for w in hs.WINDOWS]
    rc = "POOL" if c in ("POOL", "BN") else c
    rl = [t.pct(t.get(real, rc, w), dim) for w in hs.WINDOWS]
    n_real = [len(t.get(real, rc, w)) for w in hs.WINDOWS]
    return sim, n_sim, rl, n_real


def line(ax, ys, ns, color, marker, label, dy=0):
    xs = list(range(len(ys)))
    seg_x, seg_y = [], []
    for x, y in zip(xs, ys):  # break the line where a round has no posts
        if y is None:
            if seg_x:
                ax.plot(seg_x, seg_y, color=color, lw=2, solid_capstyle="round", solid_joinstyle="round")
            seg_x, seg_y = [], []
        else:
            seg_x.append(x)
            seg_y.append(y * 100)
    if seg_x:
        ax.plot(seg_x, seg_y, color=color, lw=2, solid_capstyle="round", solid_joinstyle="round")
    for x, y, n in zip(xs, ys, ns):
        if y is not None:
            full = n >= THIN
            ax.plot(x, y * 100, marker=marker, ms=6, mew=1.5, color=color,
                    mfc=color if full else "white", mec=color if full else color, zorder=3)
    last = max((i for i, y in enumerate(ys) if y is not None), default=None)
    if last is not None:
        ax.annotate(f"{label} {ys[last] * 100:.0f}", (last, ys[last] * 100), xytext=(6, dy),
                    textcoords="offset points", va="center", fontsize=8, color=INK)


def ylim_for(sims, real, countries):
    lim = {}
    for dim in DIMS:
        top = 0.0
        for c in countries:
            s, _, r, _ = series(sims, real, c, dim)
            top = max([top] + [v for v in s + r if v is not None])
        lim[dim] = min(100, max(20, (int(top * 100) // 10 + 1) * 10))
    return lim


def lines_figure(sims, real, c, title, real_label, lim, path):
    fig, grid = plt.subplots(2, 3, figsize=(15, 7.2))
    axes = list(grid.flat)
    for ax, dim in zip(axes, DIMS):
        s, ns, r, nr = series(sims, real, c, dim)
        ends = [next((v for v in reversed(x) if v is not None), None) for x in (r, s)]
        close = None not in ends and abs(ends[0] - ends[1]) * 100 < lim[dim] * 0.07
        up = close and ends[0] >= ends[1]
        line(ax, r, nr, REAL, "s", "Real", dy=(6 if up else -6) if close else 0)
        line(ax, s, ns, SIM, "o", "Sim", dy=(-6 if up else 6) if close else 0)
        ax.set_title(TITLES[dim], loc="left")
        ax.set_ylim(0, lim[dim])
        ax.set_xticks(range(len(hs.WINDOWS)), XL, fontsize=7.5)
        ax.yaxis.grid(True, color=GRID, lw=0.8)
        ax.set_axisbelow(True)
        for sp in ("top", "right", "left"):
            ax.spines[sp].set_visible(False)
        ax.tick_params(length=0)
        ax.set_xlim(-0.4, len(hs.WINDOWS) + 0.7)
        ax.set_ylabel("% scoring 3+ of 5")
    key = axes[5]
    key.axis("off")
    handles = [plt.Line2D([], [], color=SIM, lw=2, marker="o", ms=6, label=f"Simulated (mean of {len(sims)} runs)"),
               plt.Line2D([], [], color=REAL, lw=2, marker="s", ms=6, label=real_label),
               plt.Line2D([], [], color=SIM, lw=0, marker="o", ms=6, mfc="white", mew=1.5,
                          label=f"Fewer than {THIN} simulated posts\nin that round (summed over runs)")]
    key.legend(handles=handles, loc="upper left", frameon=False, fontsize=9, labelspacing=1.2)
    key.text(0.02, 0.22, "% = share of relevant posts (comments) scoring\n3 or more on the 1-5 scale. A gap: no posts "
             "that\nround. Each round is a news round plus the\nquiet round after it. Hostility and support: the\n"
             "highest score towards any other country.", transform=key.transAxes, fontsize=8, color=INK2, va="bottom")
    fig.suptitle(title, x=0.01, ha="left", fontsize=12, fontweight="bold")
    fig.tight_layout(h_pad=2.5)
    fig.savefig(path)
    plt.close(fig)


def grid_axes(ax, rows, ncols):
    ax.set_xlim(0, ncols)
    ax.set_ylim(len(rows), 0)
    ax.set_xticks([i + 0.5 for i in range(ncols)], XL, fontsize=7)
    ax.xaxis.tick_top()
    ax.set_yticks([i + 0.5 for i in range(len(rows))], rows, fontsize=8.5)
    ax.tick_params(length=0)
    for sp in ax.spines.values():
        sp.set_visible(False)
    for i in range(len(rows) + 1):
        ax.axhline(i, color="white", lw=2)
    for j in range(ncols + 1):
        ax.axvline(j, color="white", lw=2)


def half(ax, j, i, top, color, alpha=1.0, text="", text_color=INK):
    y = i + (0.04 if top else 0.5)
    ax.add_patch(Rectangle((j + 0.04, y), 0.92, 0.46, color=color, alpha=alpha, lw=0))
    if text:
        ax.text(j + 0.5, y + 0.23, text, ha="center", va="center", fontsize=7, color=text_color)


def empty(ax, j, i):
    ax.add_patch(Rectangle((j + 0.04, i + 0.04), 0.92, 0.92, color="#f4f4f4", lw=0, zorder=0))


def blamed_figure(sims, real, c, path):
    n = len(sims)
    rows, data, tally = [], [], {"hit": 0, "miss": 0, "fa": 0}
    for k, nm in t.BLAMED_NAMES.items():
        cat = "blamed:" + k
        cells = []
        for w in hs.WINDOWS:
            rc = t.get(real, c, w)
            rp = bool(rc) and t.pct(rc, cat) >= 0.10
            kr = 0
            for s in sims:
                rs = t.get(s, c, w)
                cnt = sum(r["bin"][cat] for r in rs)
                sp = bool(rs) and cnt / len(rs) >= 0.10 and cnt >= 2
                kr += sp
                if rc:
                    tally["hit" if rp and sp else "miss" if rp else "fa" if sp else "none"] = \
                        tally.get("hit" if rp and sp else "miss" if rp else "fa" if sp else "none", 0) + 1
            cells.append((rp, kr))
        if any(rp or kr for rp, kr in cells):
            rows.append(nm)
            data.append(cells)
    fig, ax = plt.subplots(figsize=(11, 0.62 * len(rows) + 1.4))
    grid_axes(ax, rows, len(hs.WINDOWS))
    for i, cells in enumerate(data):
        for j, (rp, kr) in enumerate(cells):
            empty(ax, j, i)
            if rp:
                half(ax, j, i, True, REAL, text="real")
            if kr:
                half(ax, j, i, False, SIM, alpha=0.35 + 0.65 * kr / n, text=f"sim {kr}/{n}",
                     text_color="white" if kr / n > 0.5 else INK)
    ax.set_title(f"Who is blamed: {t.NAMES[c]}", loc="left", fontsize=12, fontweight="bold", pad=70)
    ax.annotate("Top half: real (orange). Bottom half: simulated, number of runs with it (blue; darker = more runs)."
            f"\nCells summed over runs: hits {tally['hit']}, misses {tally['miss']}, false alarms {tally['fa']}.",
            (0, 1), xycoords="axes fraction", xytext=(0, 32), textcoords="offset points", fontsize=8.5,
            color=INK2, va="bottom")
    ax.text(0, len(rows) + 0.25, "Present = at least 10% of relevant posts (comments) in that round; the simulated "
            "side also needs at least 2 posts.", fontsize=7.5, color=INK2, va="top")
    fig.savefig(path)
    plt.close(fig)


def did_figure(score_folders, path):
    runs = []
    for i, s in enumerate(score_folders):
        d = json.load(open(hs.out_dir(s) / "events_claude-sonnet-5.5_a.json", encoding="utf-8"))
        (v,) = d.values()
        runs.append(("P" if i == 0 else str(i + 1), {it["id"]: it for it in v["items"]}))
    rows = [nm for _, nm in EVENTS]
    fig, ax = plt.subplots(figsize=(12.5, 0.55 * len(rows) + 1.6))
    grid_axes(ax, rows, len(hs.WINDOWS))
    ax.set_xlim(0, len(hs.WINDOWS) + 1.3)
    ax.text(len(hs.WINDOWS) + 0.65, -0.15, "Runs\nyes / partly", ha="center", va="bottom", fontsize=7, color=INK2)
    for i, (eid, _) in enumerate(EVENTS):
        real_w = {hs.window_of(r) for a, b in hs.EVENT_ROUNDS[eid] for r in range(a, b + 1)}
        sim_w = {}
        for lab, items in runs:
            it = items.get(eid) or {}
            if it.get("mark") in ("yes", "partly") and it.get("round"):
                sim_w.setdefault(hs.window_of(it["round"]), []).append((lab, it["mark"]))
        for j, w in enumerate(hs.WINDOWS):
            empty(ax, j, i)
            if w in real_w:
                half(ax, j, i, True, REAL, text="real")
            if w in sim_w:
                marks = sim_w[w]
                strong = any(m == "yes" for _, m in marks)
                txt = ", ".join(f"{lab} {'yes' if m == 'yes' else 'pt'}" for lab, m in marks)
                half(ax, j, i, False, SIM, alpha=1.0 if strong else 0.4, text=txt,
                     text_color="white" if strong else INK)
        ny = sum((items.get(eid) or {}).get("mark") == "yes" for _, items in runs)
        npt = sum((items.get(eid) or {}).get("mark") == "partly" for _, items in runs)
        ax.text(len(hs.WINDOWS) + 0.65, i + 0.5, f"{ny} / {npt} of {len(runs)}", ha="center", va="center",
                fontsize=8, color=INK)
    for b in (5, 9):
        ax.axhline(b, color=INK2, lw=0.8)
    ax.set_title("What people did: the 12 real events", loc="left", fontsize=12, fontweight="bold", pad=56)
    ax.annotate("Top half: the real window (orange). Bottom half: the round in which the event first appears in "
            "each run (blue; dark = yes, light = partly).", (0, 1), xycoords="axes fraction",
                xytext=(0, 32), textcoords="offset points", fontsize=8.5, color=INK2, va="bottom")
    ax.text(0, len(rows) + 0.25, "P = pilot, 2 = run 2, 3 = run 3; pt = partly. Marks are the event coder's (pass a), kept "
             "after the hand check; borderline marks are listed in each run's check.md. Rounds are grouped as news "
             "round + quiet round (R2 counts in R1).", fontsize=7.5, color=INK2, va="top")
    fig.savefig(path)
    plt.close(fig)


def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def r1(x, scale=100):
    return "" if x is None else round(x * scale, 1)


def export_data(sims, real, score_folders, out):
    """The values behind every chart, as CSV (same definitions as the figures)."""
    runs = [f"run{i + 1}" for i in range(len(sims))]
    rows = []
    for c in ("POOL", "SG", "MY", "ID", "BN"):
        rc = "POOL" if c in ("POOL", "BN") else c
        for dim in DIMS:
            for w, d in zip(hs.WINDOWS, t.DATES):
                per_run = [t.pct(t.get(s, c, w), dim) for s in sims]
                per_run_lv = [t.lvl(t.get(s, c, w), dim) for s in sims]
                rr = t.get(real, rc, w)
                rows.append([c, dim, w, d, r1(t.mean(per_run)), *[r1(x) for x in per_run], r1(t.pct(rr, dim)),
                             r1(t.mean(per_run_lv), 1), r1(t.lvl(rr, dim), 1),
                             *[len(t.get(s, c, w)) for s in sims], len(rr)])
    # AVG: plain average of the SG, MY and ID values (each country counts equally), simulated and real alike
    by = {(r[0], r[1], r[2]): r for r in rows}
    nr = len(sims)
    for dim in DIMS:
        for w, d in zip(hs.WINDOWS, t.DATES):
            cs = [by[(c, dim, w)] for c in ("SG", "MY", "ID")]
            col = lambda k: t.mean([None if x[k] == "" else x[k] for x in cs])  # noqa: E731
            per_run = [col(5 + i) for i in range(nr)]
            out_row = ["AVG", dim, w, d, r1(t.mean(per_run), 1), *[r1(x, 1) for x in per_run], r1(col(5 + nr), 1),
                       r1(col(6 + nr), 1), r1(col(7 + nr), 1),
                       *[sum(x[8 + nr + i] for x in cs) for i in range(nr)], sum(x[8 + 2 * nr] for x in cs)]
            rows.append(out_row)
    write_csv(out / "lines.csv",
              ["country", "dimension", "round", "date", "sim_pct_mean", *[f"sim_pct_{r}" for r in runs], "real_pct",
               "sim_level_mean", "real_level", *[f"sim_n_{r}" for r in runs], "real_n"], rows)
    rows = []
    for c in ("SG", "MY", "ID"):
        for k, nm in t.BLAMED_NAMES.items():
            cat = "blamed:" + k
            for w, d in zip(hs.WINDOWS, t.DATES):
                rr = t.get(real, c, w)
                rp = t.pct(rr, cat)
                per_run, present = [], []
                for s in sims:
                    rs = t.get(s, c, w)
                    cnt = sum(r["bin"][cat] for r in rs)
                    per_run.append(cnt / len(rs) if rs else None)
                    present.append(int(bool(rs) and cnt / len(rs) >= 0.10 and cnt >= 2))
                rows.append([c, nm, w, d, r1(rp), int(rp is not None and rp >= 0.10), *[r1(x) for x in per_run],
                             *present, sum(present)])
    write_csv(out / "blamed.csv",
              ["country", "blamed", "round", "date", "real_pct", "real_present", *[f"sim_pct_{r}" for r in runs],
               *[f"sim_present_{r}" for r in runs], "sim_runs_present"], rows)
    rows = []
    for i, sf in enumerate(score_folders):
        d = json.load(open(hs.out_dir(sf) / "events_claude-sonnet-5.5_a.json", encoding="utf-8"))
        (v,) = d.values()
        items = {it["id"]: it for it in v["items"]}
        for eid, nm in EVENTS:
            it = items.get(eid) or {}
            rnd = it.get("round") if it.get("mark") in ("yes", "partly") else None
            real_w = sorted({hs.window_of(r) for a, b in hs.EVENT_ROUNDS[eid] for r in range(a, b + 1)},
                            key=hs.WINDOWS.index)
            rows.append([eid, nm, " ".join(real_w), runs[i], sf, it.get("mark", ""), rnd or "",
                         hs.window_of(rnd) if rnd else "", hs.timing(eid, rnd) if rnd else ""])
    write_csv(out / "did.csv", ["event", "description", "real_windows", "run", "score_folder", "mark",
                                "first_round", "first_window", "timing"], rows)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--scores", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--data-only", action="store_true", help="write the CSV values only, no figures")
    a = ap.parse_args()
    out = Path(a.out)
    if out.exists():
        sys.exit(f"{out} exists; choose a new --out")
    sims = [t.load_sim(s) for s in a.scores]
    real = t.load_real()
    out.mkdir(parents=True)
    export_data(sims, real, a.scores, out)
    if a.data_only:
        print("wrote", ", ".join(sorted(p.name for p in out.iterdir())))
        return
    lim = ylim_for(sims, real, ("POOL", "SG", "MY", "ID"))
    n = len(sims)
    lines_figure(sims, real, "POOL", f"Malaysia, Indonesia and Singapore pooled: simulated ({n} runs) vs real "
                 "YouTube comments", "Real (YouTube comments)", lim, out / "lines_overall.png")
    for c in ("SG", "MY", "ID"):
        lines_figure(sims, real, c, f"{t.NAMES[c]}: simulated ({n} runs) vs real YouTube comments",
                     "Real (YouTube comments)", lim, out / f"lines_{c}.png")
    lines_figure(sims, real, "BN", "Brunei (control): simulated vs the pooled MY/SG/ID real line",
                 "Real, MY/SG/ID pooled (no Bruneian data)", ylim_for(sims, real, ("BN",)), out / "lines_BN.png")
    for c in ("SG", "MY", "ID"):
        blamed_figure(sims, real, c, out / f"blamed_{c}.png")
    did_figure(a.scores, out / "did_events.png")
    print("wrote", ", ".join(sorted(p.name for p in out.iterdir())))


if __name__ == "__main__":
    main()
