"""Draw the HS8 haze society (27 citizens, national feeds, regional thread) in the style of the HS7A figure.

Writes research_questions/figures/hs8_agents_channels.png. Roles are short labels for the agents in
society/haze_society.py (AGENTS_V8), in the preset's order.
"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parents[1] / "figures" / "hs8_agents_channels.png"

GREY_FILL, GREY_EDGE, TEXT, SUB = "#ECECEC", "#5A5A5A", "#222222", "#666666"
COUNTRIES = [
    ("Singapore feed", "#C9573F", [
        "parent", "business owner", "clean-air volunteer", "opposition MP",
        "online voice", "retired hawker", "academic, columnist", "young office worker"]),
    ("Malaysia feed", "#2E6F96", [
        "parent", "tour agency owner", "NGO campaigner", "MP, governing coalition",
        "MP, opposition", "video maker", "roadside stall seller", "retired engineer"]),
    ("Indonesia feed", "#B8860B", [
        "NGO campaigner", "mother, market trader", "oil-palm smallholder", "ride-hailing driver",
        "legal aid lawyer", "student union officer", "member of parliament", "political commentator"]),
    ("Brunei feed (control)", "#4E7D45", [
        "parent", "fish stall owner", "student, Instagram"]),
]

W, H = 12.6, 7.0
fig = plt.figure(figsize=(W, H), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")


def box(x0, y0, x1, y1, fill, edge, lw=1.6, pad=0.06):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle=f"round,pad=0,rounding_size={pad * 1.5}",
                                fc=fill, ec=edge, lw=lw))


def arrow(x, y0, y1, both=True, color="#999999", style="-"):
    ax.annotate("", xy=(x, y1), xytext=(x, y0),
                arrowprops=dict(arrowstyle="<|-|>" if both else "-|>", color=color, lw=1.4, ls=style,
                                shrinkA=0, shrinkB=0, mutation_scale=11))


LEFT, RIGHT = 0.4, 12.2
COL_W, GAP = 2.75, (RIGHT - LEFT - 4 * 2.75) / 3
cols = [LEFT + i * (COL_W + GAP) for i in range(4)]
centres = [c + COL_W / 2 for c in cols]

# Corner notes
ax.text(0.45, 6.72, "Gemini 3.1 Pro for every agent; no web search.\n18 rounds; no government agents.",
        ha="left", va="center", fontsize=9.5, color=SUB, linespacing=1.4)
ax.text(12.15, 6.72, "Each round every agent writes once: its national feed,\nthe regional thread or nothing; it may also ACT.",
        ha="right", va="center", fontsize=9.5, color=SUB, linespacing=1.4)

# News
box(4.15, 6.42, 8.45, 6.95, "#F2F2F2", GREY_EDGE)
ax.text(6.3, 6.77, "News: 9 dated bulletins of real 2026 events",
        ha="center", va="center", fontsize=10.5, color=TEXT)
ax.text(6.3, 6.56, "read by everyone; includes what governments said and did",
        ha="center", va="center", fontsize=8.8, color=SUB)
arrow(6.3, 6.42, 6.12, both=False)

# Regional thread
box(LEFT, 5.45, RIGHT, 6.08, "#E8E8E8", GREY_EDGE)
ax.text(6.3, 5.86, "Regional thread", ha="center", va="center", fontsize=13, weight="bold", color=TEXT)
ax.text(6.3, 5.6, "all 27 citizens can read and post", ha="center", va="center", fontsize=9.5, color=SUB)
for c in centres:
    arrow(c, 5.38, 4.98)

# National feeds
TOP, HEAD, LINE = 4.92, 0.42, 0.36
bottoms = []
for x0, (name, colour, roles) in zip(cols, COUNTRIES):
    bottom = TOP - HEAD - len(roles) * LINE - 0.32
    bottoms.append(bottom)
    box(x0, bottom, x0 + COL_W, TOP, colour, colour, lw=0)
    box(x0, bottom, x0 + COL_W, TOP - HEAD, "white", "white", lw=0)
    box(x0, bottom, x0 + COL_W, TOP, "none", colour, lw=2.0)
    ax.text(x0 + COL_W / 2, TOP - HEAD / 2, name, ha="center", va="center", fontsize=11.5, weight="bold",
            color="white")
    for i, role in enumerate(roles):
        ax.text(x0 + 0.2, TOP - HEAD - 0.27 - i * LINE, role, ha="left", va="center", fontsize=10.5, color=TEXT)
    ax.text(x0 + COL_W - 0.15, bottom + 0.17, f"{len(roles)} citizens", ha="right", va="center",
            fontsize=8.5, color=colour, style="italic")

# Trending digest
for c, b in zip(centres, bottoms):
    arrow(c, b - 0.06, 0.95, both=True)
box(LEFT, 0.3, RIGHT, 0.88, "#E8E8E8", GREY_EDGE)
ax.text(6.3, 0.67, "Trending elsewhere (digest)", ha="center", va="center", fontsize=13, weight="bold", color=TEXT)
ax.text(6.3, 0.43, "each feed sees the 2 most-replied posts of the previous round in every other country's feed",
        ha="center", va="center", fontsize=9.5, color=SUB)

OUT.parent.mkdir(exist_ok=True)
fig.savefig(OUT, dpi=200, facecolor="white")
print(OUT)
