"""Charts for the initial-testing report, drawn only from files in results/. Writes charts/*.png."""
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from common import RESULTS, ROOT  # noqa: E402

CH = ROOT / "charts"
CH.mkdir(exist_ok=True)
ACCENT, GREY, INK, QUIET = "#2a78d6", "#c3c3b8", "#1a1a1a", "#6b6b6b"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": QUIET, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": QUIET})

S = json.loads((RESULTS / "E1_summary.json").read_text())
E4 = json.loads((RESULTS / "E4_rules.json").read_text())
E2 = json.loads((RESULTS / "E2_shapers.json").read_text())
depths = sorted(S["by_depth"], key=int)

# C1: share of write bits that move the root tick
fig, ax = plt.subplots(figsize=(8, 4.2))
x = range(len(depths))
nest = [S["by_depth"][d]["root_time_bits_nested"] / S["by_depth"][d]["bits"] for d in depths]
flat = [S["by_depth"][d]["root_time_bits_flat"] / S["by_depth"][d]["bits"] for d in depths]
ax.bar([i - 0.2 for i in x], nest, 0.38, color=ACCENT, label="Nested")
ax.bar([i + 0.2 for i in x], flat, 0.38, color=GREY, label="Flat CSE, same parts")
for i, (a, b) in enumerate(zip(nest, flat)):
    ax.text(i - 0.2, a + 0.008, f"{a:.0%}", ha="center", fontweight="bold")
    ax.text(i + 0.2, b + 0.008, f"{b:.0%}", ha="center")
ax.set_xticks(list(x), [f"Depth {d}\n({S['by_depth'][d]['bits']} bits)" for d in depths])
ax.set_ylim(0, max(nest + flat) * 1.22)
ax.set_yticks([])
ax.spines["left"].set_visible(False)
a = S["all"]
ax.set_title(f"Nesting lets {a['root_time_bits_nested'] / a['root_time_bits_flat']:.1f} times as many bits move the "
             f"output tick", loc="left", fontweight="bold")
ax.legend(frameon=False, loc="upper right")
fig.text(0.01, 0.01, "Share of write bits that move the root tick; 300 trees (results/E1_summary.json)",
         color=QUIET, fontsize=9)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(CH / "C1_time_bits_by_depth.png", dpi=150)
plt.close(fig)

# C2: trees with an AND term, by depth, under the two labelling rules
fu = {d: E4["summary"][f"depth{d}_and_first_unit"] for d in depths}
fig, ax = plt.subplots(figsize=(8, 4.2))
sm = [S["by_depth"][d]["trees_with_and"] / S["by_depth"][d]["trees"] for d in depths]
f1 = [fu[d] / S["by_depth"][d]["trees"] for d in depths]
ax.bar([i - 0.2 for i in x], sm, 0.38, color=ACCENT, label="Rule: smaller tick is state 0 (default)")
ax.bar([i + 0.2 for i in x], f1, 0.38, color=GREY, label="Rule: first child in state 0")
for i, (a_, b_) in enumerate(zip(sm, f1)):
    ax.text(i - 0.2, a_ + 0.006, f"{a_:.0%}", ha="center", fontweight="bold")
    ax.text(i + 0.2, b_ + 0.006, f"{b_:.0%}", ha="center")
ax.set_xticks(list(x), [f"Depth {d}\n({S['by_depth'][d]['trees']} trees)" for d in depths])
ax.set_ylim(0, max(sm + f1) * 1.3)
ax.set_yticks([])
ax.spines["left"].set_visible(False)
ax.set_title("AND terms appear under both labelling rules and are more common deeper", loc="left", fontweight="bold")
ax.legend(frameon=False, loc="upper left")
fig.text(0.01, 0.01, "Share of trees whose configuration map has GF(2) degree >= 2 (results/E1_summary.json, "
         "results/E4_rules.json)", color=QUIET, fontsize=9)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(CH / "C2_and_terms_by_depth.png", dpi=150)
plt.close(fig)

# C3: every verified shaper, 8 levels -> tick as a fraction of the half-period
fig, ax = plt.subplots(figsize=(8, 4.6))
best = max((c for t in E2 for c in t["checked"]), key=lambda c: c["min_gap_fraction"])
for t in E2:
    for c in t["checked"]:
        is_best = c is best
        ax.plot(range(8), c["fractions_of_half_period"], marker="o", ms=4 if not is_best else 6,
                color=ACCENT if is_best else GREY, lw=2.2 if is_best else 1, zorder=3 if is_best else 2,
                ls="-" if c["additive"] else "--")
ax.set_xlabel("Input level (3 bits as a binary number)")
ax.set_ylabel("Output tick / (L/2)")
ax.set_xticks(range(8))
ax.set_title(f"{sum(len(t['checked']) for t in E2)} verified 3-bit shapers; the best covers "
             f"{best['span_fraction']:.0%} of the half-period", loc="left", fontweight="bold")
fig.text(0.01, 0.01, "Blue: widest smallest gap (seed 11, tree 86). Dashed: non-additive maps. "
         "(results/E2_shapers.json)", color=QUIET, fontsize=9)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(CH / "C3_shapers.png", dpi=150)
plt.close(fig)
print("charts written:", sorted(p.name for p in CH.glob("*.png")))
