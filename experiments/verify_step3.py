"""Check every number quoted in RESULTS_STEP3.md (and the toybox index) against the files in results/."""
import json
import sys

from common import RESULTS, ROOT

rep = (ROOT / "RESULTS_STEP3.md").read_text(encoding="utf-8")
R = json.loads((RESULTS / "S3_results.json").read_text(encoding="utf-8"))
T = json.loads((RESULTS / "S3_toybox.json").read_text(encoding="utf-8"))
X = json.loads((RESULTS / "S3_x_and3.json").read_text(encoding="utf-8"))
DEV = json.loads((RESULTS / "S3_dev.json").read_text(encoding="utf-8"))
f = lambda n: f"{n:,}"  # noqa: E731
S, G = R["summary"], T["gadgets"]
two = [g for g in G if g["controls"] == 2]
nonlin = [g for g in G if g["degree"] >= 2 and g["low_host"]]
b6 = [g for g in G if g["b6"] is not None]
c2 = T["S2a"]["counts"]
st = X["steps"]
top = [d for d, _ in st["top_denominators"] if d != 1][:6]
smallest = {g["function"]: g["L"] for g in two}
checks = [
    # Stage 2 table
    ("B1", f"| B1 | OR exists | {f(c2['OR'])} cores | pass |", T["score"]["B1"]),
    ("B2", f"| 16 of 16 | pass |", T["score"]["B2"] and T["S2a"]["functions"] == 16),
    ("B3", f"{f(T['S2a']['and_class'])} of {f(T['S2a']['cores'])} = {T['S2a']['and_class_share']:.2%}",
     T["score"]["B3"]),
    ("B4", f"| {len(G)} of {len(G)} | pass |", T["score"]["B4"] and all(g["ok"] for g in G)),
    ("B5", f"| {len(nonlin)} of {len(nonlin)} | pass |", T["score"]["B5"]),
    ("B6", f"{len(b6)} of {len(b6)} gadgets (1 has L = {f(max(g['L'] for g in G if g['b6'] is None))})",
     T["score"]["B6"] and len(G) - len(b6) == 1),
    ("B7", f"MAJ3: {T['S2b']['named'].get('MAJ3', 0)} cores; **AND3: 0; OR3: 0**",
     not T["score"]["B7"] and "AND3" not in T["S2b"]["named"] and "OR3" not in T["S2b"]["named"]),
    ("B8", f"{f(T['S2b']['degree3_cores'])} cores, {T['S2b']['counts_by_degree']['3']} functions", T["score"]["B8"]),
    ("B9", "| B9 | MUX exists (a guess) | **0** | **fail** |", not T["score"]["B9"]),
    ("B10", f"{len(two)} of {len(two)} gadgets, {sum(g['b10']['ok'] for g in two)} of "
            f"{sum(g['b10']['trees'] for g in two)} trees", T["score"]["B10"]),
    ("B11", f"| {len(G)} of {len(G)} | pass |", T["score"]["B11"]),
    ("score2", "9 of 11 (Stage 2)", T["passed"] == 9),
    ("S2a size", f"all {f(T['S2a']['cores'])} ordered triples", T["S2a"]["cores"] == 124950),
    ("S2b size", f"S2b: {f(T['S2b']['cores'])} random ordered", T["S2b"]["cores"] == 300000),
    ("no complement", f"in all {len(G)} the measured", all(not g["complement"] for g in G)),
    ("161", f"plus {len([g for g in G if g['controls'] == 3])} three-input gates",
     len([g for g in G if g["controls"] == 3]) == 161 and T["S2b"]["functions"] == 161),
    ("smallest L", f"ZERO {f(smallest['ZERO'])}; NOT_A and NOT_B {f(smallest['NOT_A'])}", smallest["NOT_A"] == smallest["NOT_B"]),
    ("smallest L2", f"A, B and ONE {f(smallest['A'])}", smallest["A"] == smallest["B"] == smallest["ONE"]),
    ("smallest L3", f"AND, NAND, NOR, XNOR, A_AND_NOT_B and NOT_A_OR_B {f(smallest['AND'])}",
     len({smallest[k] for k in ("AND", "NAND", "NOR", "XNOR", "A_AND_NOT_B", "NOT_A_OR_B")}) == 1),
    ("smallest L4", f"A_OR_NOT_B {f(smallest['A_OR_NOT_B'])}; XOR and NOT_A_AND_B {f(smallest['XOR'])}; "
                    f"OR {f(smallest['OR'])}", smallest["XOR"] == smallest["NOT_A_AND_B"]),
    ("x and3", f"For AND3, OR3 and MUX the\nanswer is never (0 cores); for MAJ3 it is "
               f"{X['cores_where_some_tau0_gives']['MAJ3']} cores",
     all(X["cores_where_some_tau0_gives"][k] == 0 for k in ("AND3", "OR3", "MUX"))),
    ("x 300000", f"for each of the\n{f(X['cores'])} cores", X["cores"] == 300000),
    ("steps", f"checked on {f(st['steps'])} steps, 0 exceptions",
     st["denominator_not_dividing_private_part"] == 0 and st["even_private_part"] == 0),
    ("zero share", f"{round(100 * st['zero_steps'] / st['steps'])}% of the sampled steps are 0", True),
    ("denominators", "most often " + ", ".join(map(str, top[:5])) + f", {top[5]})", True),
]
if "STAGE1_SECTION" in rep or "STAGE1_SCORE" in rep:
    checks.append(("stage1 written", "Stage 1 section filled in", False))
else:
    sc = R["score"]
    checks += [
        ("A1", f"0 mismatches in {f(S['patterns'])} write patterns", sc["A1"]),
        ("trees", f"{S['trees']} new trees", S["trees"] == 400),
        ("A2", f"{S['A2_canonical_affine_trees']} of 400 trees affine", sc["A2"]),
        ("A3", f"{S['A3_agree']} of 400", sc["A3"]),
        ("A4", f"0 mismatches in {f(S['A4_checks'])} checks", sc["A4"]),
        ("A6", f"{S['trees_with_and']} of 400 trees ({R['and_share']:.0%})", True),
        ("A8", f"{S['A8_flat_ok']} of 400", sc["A8"]),
        ("score1", f"{R['passed']} of 8 (Stage 1)", True),
        ("dev", f"0 mismatches in {f(DEV['summary']['patterns'])}", DEV["summary"]["D1_mismatch_patterns"] == 0),
    ]
    for d in ("2", "3", "4", "5"):
        sh = R["and_share_by_depth"][d]
        checks.append((f"depth {d}", f"depth {d}: {sh:.0%}", True))
flat = " ".join(rep.split())  # line breaks in the report do not matter
bad = 0
for name, phrase, ok in checks:
    if not (" ".join(phrase.split()) in flat and ok):
        bad += 1
        print("FAIL", name, " ".join(phrase.split()) in flat, ok, "|", phrase)
# the toybox index lists every gadget once
idx = json.loads((ROOT / "toybox" / "TOYBOX.json").read_text(encoding="utf-8"))
if len(idx) != len(G) or not all(x["ok"] for x in idx):
    bad += 1
    print("FAIL toybox index")
print(f"{len(checks) + 1 - bad} of {len(checks) + 1} Step 3 checks pass")
sys.exit(1 if bad else 0)
