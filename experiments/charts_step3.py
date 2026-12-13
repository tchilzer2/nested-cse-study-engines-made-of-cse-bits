"""Charts for Step 3, drawn only from files in results/. Writes charts/C4_*.png to charts/C6_*.png."""
import json
import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from common import RESULTS, ROOT  # noqa: E402

CH = ROOT / "charts"
ACCENT, GREY, INK, QUIET = "#2a78d6", "#c3c3b8", "#1a1a1a", "#6b6b6b"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": QUIET, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": QUIET})

TOY = json.loads((RESULTS / "S3_toybox.json").read_text(encoding="utf-8"))
RES = json.loads((RESULTS / "S3_results.json").read_text(encoding="utf-8"))
DEV = json.loads((RESULTS / "S3_dev.json").read_text(encoding="utf-8"))

# C4: the half-circle law on the smallest AND gadget
g = next(x for x in TOY["gadgets"] if x["function"] == "AND" and x["controls"] == 2)
L, t0, (Da, Db) = g["L_core"], g["tau0"], g["D"]
fig, ax = plt.subplots(figsize=(6.4, 6.4))
th = [2 * math.pi * k / 400 for k in range(401)]
ax.plot([math.cos(t) for t in th], [math.sin(t) for t in th], color=GREY, lw=2)
up = [t for t in th if t <= math.pi + 1e-9]
ax.fill([0] + [math.cos(t) for t in up] + [0], [0] + [math.sin(t) for t in up] + [0], color=ACCENT, alpha=0.10)
ax.text(0, 0.45, "upper half: [L/2, L)\nthe target flips", ha="center", color=ACCENT, fontweight="bold")
ax.text(0, -0.45, "lower half: [0, L/2)\nno flip", ha="center", color=QUIET)


def ang(t):
    """Tick -> angle: 0 at the left, through the lower half to L/2 at the right, then the upper half back to L."""
    return math.pi + 2 * math.pi * ((t % L) / L)


for (lab, t) in [("a=0, b=0", t0), ("a=1, b=0", t0 + Da), ("a=0, b=1", t0 + Db), ("a=1, b=1", t0 + Da + Db)]:
    a = ang(t)
    x, y = math.cos(a), math.sin(a)
    on = (t % L) >= L // 2
    ax.plot([x], [y], "o", ms=11, color=ACCENT if on else INK, mec="white", mew=2, zorder=3)
    ax.annotate(f"{lab}\n{'flip' if on else 'no flip'}", (x, y), (x * 1.32, y * 1.32), ha="center", va="center",
                fontsize=10, color=INK)
ax.set_xlim(-1.7, 1.7)
ax.set_ylim(-1.7, 1.7)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("AND from a wrap: the target flips only when both\nwrites push the tick past half a turn",
             loc="left", fontweight="bold")
ax.text(-1.08, 0, "0", ha="right", va="center", color=QUIET)
ax.text(1.08, 0, "L/2", ha="left", va="center", color=QUIET)
fig.text(0.01, 0.01, f"Gadget TOY-2-AND, core period L = {L:,}; steps D = {Da:,} and {Db:,}, start {t0:,} "
         "(results/S3_toybox.json)", color=QUIET, fontsize=8)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(CH / "C4_half_circle_AND.png", dpi=150)
plt.close(fig)

# C5: how many 3-part cores give each two-input function
cnt = TOY["S2a"]["counts"]
items = sorted(cnt.items(), key=lambda x: -x[1])
lin = {"ZERO", "ONE", "XOR", "XNOR", "A", "NOT_A", "B", "NOT_B"}
fig, ax = plt.subplots(figsize=(9, 4.6))
ax.barh([k for k, _ in items][::-1], [v for _, v in items][::-1],
        color=[GREY if k in lin else ACCENT for k, _ in items][::-1])
ax.set_xscale("log")
for i, (k, v) in enumerate(items[::-1]):
    ax.text(v * 1.08, i, f"{v:,}", va="center", fontsize=9, color=INK)
ax.set_title(f"All 16 two-input gates appear among the {TOY['S2a']['cores']:,} three-part cores",
             loc="left", fontweight="bold")
ax.set_xlabel("Cores with this wrap function (log scale); blue = AND-class (needs an AND), grey = linear")
fig.tight_layout()
fig.savefig(CH / "C5_two_input_functions.png", dpi=150)
plt.close(fig)

# C6: share of trees with an AND by depth, development (Report 1) and held-out (Step 3)
dev = {}
for t in DEV["trees"]:
    d = dev.setdefault(t["depth"], [0, 0])
    d[0] += 1
    d[1] += t["eng_degree"] >= 2
fig, ax = plt.subplots(figsize=(8, 4.2))
ds = [2, 3, 4, 5]
ho = [RES["and_share_by_depth"][str(d)] if str(d) in RES["and_share_by_depth"] else RES["and_share_by_depth"][d]
      for d in ds]
dv = [dev[d][1] / dev[d][0] if d in dev else None for d in ds]
ax.bar([i - 0.2 for i in range(4)], [v or 0 for v in dv], 0.38, color=GREY, label="Report 1 trees (development)")
ax.bar([i + 0.2 for i in range(4)], ho, 0.38, color=ACCENT, label="New trees (scored)")
for i, (a, b) in enumerate(zip(dv, ho)):
    if a is not None:
        ax.text(i - 0.2, a + 0.01, f"{a:.0%}", ha="center")
    ax.text(i + 0.2, b + 0.01, f"{b:.0%}", ha="center", fontweight="bold")
ax.set_xticks(range(4), [f"Depth {d}" for d in ds])
ax.set_yticks([])
ax.spines["left"].set_visible(False)
ax.set_ylim(0, max(ho + [v or 0 for v in dv]) * 1.25)
ax.set_title("Deeper trees carry more ANDs", loc="left", fontweight="bold")
ax.legend(frameon=False, loc="upper left")
fig.text(0.01, 0.01, "Share of trees with an AND term (results/S3_dev.json, results/S3_results.json); "
         "Report 1 had no depth-5 trees", color=QUIET, fontsize=9)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(CH / "C6_and_share_by_depth.png", dpi=150)
plt.close(fig)
print("charts written")
