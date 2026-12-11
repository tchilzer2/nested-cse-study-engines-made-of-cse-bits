"""Check every number in RESULTS_STEP2.md against results/S2_results.json and results/S2_trees.jsonl."""
import json
import sys

from common import RESULTS, ROOT

rep = (ROOT / "RESULTS_STEP2.md").read_text(encoding="utf-8")
R = json.loads((RESULTS / "S2_results.json").read_text())
T = [json.loads(l) for l in (RESULTS / "S2_trees.jsonl").read_text().splitlines()]
S, B1 = R["sample"], R["B1"]
f = lambda n: f"{n:,}"  # noqa: E731
checks = [
    ("B1", f"agree in {f(B1['agree'])} of {f(B1['vectors'])}; 0 or 2 joint ticks in {f(B1['ticks_0_or_2'])} of "
           f"{f(B1['vectors'])} ({f(B1['two_state'])} two-state)", B1["agree"] == B1["ticks_0_or_2"] == B1["vectors"] == 20000),
    ("B2", f"exact in {sum(r['ok'] for r in R['B2'])} of {len(R['B2'])}", all(r["ok"] for r in R["B2"])),
    ("B3", f"{f(S['B3_flip_exact'])} of {f(S['B3_writes'])} writes two-state",
     S["B3_flip_exact"] == S["B3_two_state"] == S["B3_writes"]),
    ("B4", f"0 mismatches in {f(S['smaller_B4_checks'])} checks per rule",
     S["smaller_B4_bad"] == S["first-unit_B4_bad"] == 0 and S["smaller_B4_checks"] == S["first-unit_B4_checks"]),
    ("B5-7", "400 of 400 trees under each rule",
     all(S[f"{r}_{k}"] == 400 for r in ("smaller", "first-unit") for k in ("valid", "B5_clean", "B6", "B7"))),
    ("B8", f"{S['trees_repeats']} of {S['trees_repeats']} trees with a repeated part pass",
     S["smaller_repeats_all_pass"] == S["first-unit_repeats_all_pass"] == S["repeats_B3_pass"] == S["trees_repeats"]),
    ("repeats", f"{S['trees_repeats']} of them contain a repeat", sum(t["repeats"] for t in T) == S["trees_repeats"]),
    ("depths", "Depth 2, 3, 4 and 5, 100 trees each", all(S[f"depth{d}"] == 100 for d in (2, 3, 4, 5))),
    ("seconds", f"The scored run took {round(R['seconds'])} seconds", True),
]
for r in R["B2"]:
    two = r["histogram"].get("2", 0)
    zero = r["histogram"].get("0", 0)
    checks.append((f"B2 {r['parts']}", f"| {', '.join(r['parts'])} | {r['L']} | {f(r['vectors'])} | {f(two)} "
                                       f"({f(r['predicted_two_state'])}) | {f(zero)} |", r["ok"]))
bad = 0
for name, phrase, ok in checks:
    if not (phrase in rep and ok):
        bad += 1
        print("FAIL", name, phrase in rep, ok, "|", phrase)
print(f"{len(checks) - bad} of {len(checks)} Step 2 checks pass")
sys.exit(1 if bad else 0)
