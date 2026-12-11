"""Check every key number in REPORT_INITIAL_TESTING.md against the result files: each check recomputes a value from
results/ and asserts that the report contains the phrase with that value. Exit code 1 on any failure."""
import gzip
import json
import sys

from common import RESULTS, ROOT, SMALL_T, parts

rep = (ROOT / "REPORT_INITIAL_TESTING.md").read_text(encoding="utf-8")
S = json.loads((RESULTS / "E1_summary.json").read_text())
A = S["all"]
E2 = json.loads((RESULTS / "E2_shapers.json").read_text())
E3 = json.loads((RESULTS / "E3_local_time_law.json").read_text())
E4 = json.loads((RESULTS / "E4_rules.json").read_text())["summary"]
T = [json.loads(l) for l in (RESULTS / "E1_trees.jsonl").read_text().splitlines()]
P = parts()
f = lambda n: f"{n:,}"  # noqa: E731
pct = lambda a, b: f"{round(100 * a / b)}%"  # noqa: E731
D = S["by_depth"]
shap = [c for t in E2 for c in t["checked"]]

checks = [
    ("trees", f"on 300 random nesting trees of the {len(P)} certified parts", A["trees"] == 300),
    ("builds", f"({f(sum(2 ** t['bits'] for t in T))} builds in all)", True),
    ("crt", f"{A['crt_ok']} of {A['crt_checked']} agree", A["crt_ok"] == A["crt_checked"] == 30),
    ("bits", f"the same as the flat CSE ({A['bits_equal_leaves_minus_1_and_flat']} of 300)", True),
    ("configs", f"each from a different write ({A['full_and_same_config_set']} of 300)", True),
    ("locality", f"inside it ({A['locality_clean']} of 300 trees)", True),
    ("time", f"{A['root_time_bits_nested']} bits move the output tick, against {A['root_time_bits_flat']}", True),
    ("ratio", f"{A['root_time_bits_nested'] / A['root_time_bits_flat']:.1f} times as many", True),
    ("ticks", f"{f(A['distinct_ticks_nested'])} against {A['distinct_ticks_flat']}", True),
    ("e3", f"({f(E3['agree'])} of {f(E3['bits'])} bits)", E3["agree"] == E3["bits"]),
    ("shapers", f"{A['trees_with_shaper_nested']} trees hold 3-bit ordered shapers ({len(shap)} shapers in all, all "
                f"{sum(c['exact_crt_ok'] for c in shap)} rechecked", A["trees_with_shaper_flat"] == 0),
    ("flat linear", f"XOR ({A['flat_linear']} of 300 trees)", True),
    ("and", f"AND terms in {A['trees_with_and']} trees ({pct(A['trees_with_and'], 300)})", True),
    ("and by depth", f"{pct(D['2']['trees_with_and'], D['2']['trees'])}, {pct(D['3']['trees_with_and'], D['3']['trees'])}, "
                     f"{pct(D['4']['trees_with_and'], D['4']['trees'])} at depths 2, 3, 4", True),
    ("degrees", f"{A['degree_1']} linear, {A['degree_2']} of degree 2, {A['degree_3_plus']} of degree 3", True),
    ("and terms", f"{A['and_terms']} AND terms in {A['trees_with_and']} trees", True),
    ("where", f"{A['and_terms_where']['same little CSE']} join two bits of the same little CSE, "
              f"{A['and_terms_where']['ancestor and descendant']} join a little CSE and one of its descendants, "
              f"{A['and_terms_where']['siblings']} join two siblings", True),
    ("and local", f"Every one of the {A['and_terms']} terms contains a local time bit",
     A["and_terms_with_local_time_bit"] == A["and_terms"]),
    ("more fewer", f"more in {A['more_time_bits']} trees, fewer in {A['fewer_time_bits']}", True),
    ("local bits", f"{A['local_time_bits']} local time bits", A["local_time_bits"] == E3["moved"]),
    ("e2", f"{len(shap)} of {len(shap)} pass the CRT recheck; {sum(c['additive'] for c in shap)} additive, "
           f"{sum(not c['additive'] for c in shap)} not", all(c["exact_crt_ok"] for c in shap)),
    ("e4a", f"AND terms in {E4['and_first_unit']} trees under the first-unit rule ({E4['and_smaller']} under the "
            f"default; {E4['and_both']} under both)",
     E4["first_unit_full_config_set"] == E4["first_unit_locality_clean"] == 300),
    ("e4b", f"in {E4['frozen_all_two_state']} of 300 trees; {f(E4['frozen_writes_two_state'])} of "
            f"{f(E4['frozen_writes'])} writes ({pct(E4['frozen_writes_two_state'], E4['frozen_writes'])})", True),
    ("e4b fail", f"{100 - round(100 * E4['frozen_writes_two_state'] / E4['frozen_writes'])}% of all writes fail", True),
    ("small pool", f"the {sum(p.T <= SMALL_T for p in P)} parts with T ≤ 20,000", True),
    ("T range", f"T from {min(p.T for p in P)} to {f(max(p.T for p in P))}", True),
    ("parts range", f"Trees have {min(t['n_leaves'] for t in T)} to {max(t['n_leaves'] for t in T)} parts, up to "
                    f"{max(t['bits'] for t in T)} bits", True),
    ("L min", f"periods L from {f(min(int(t['L']) for t in T))}", True),
]
for d in ("2", "3", "4"):
    v = D[d]
    checks.append((f"depth {d}", f"| {d} | {v['trees']} | {v['bits']} | {v['root_time_bits_nested']} "
                                 f"({pct(v['root_time_bits_nested'], v['bits'])}) | {v['root_time_bits_flat']} "
                                 f"({pct(v['root_time_bits_flat'], v['bits'])}) | {v['trees_with_and']} "
                                 f"({pct(v['trees_with_and'], v['trees'])}) | {v['trees_with_shaper_nested']} |", True))
for s, v in S["by_seed"].items():
    checks.append((f"seed {s}", f"| {s} | {v['bits']} | {v['root_time_bits_nested']} | {v['root_time_bits_flat']} | "
                                f"{v['trees_with_and']} | {v['trees_with_shaper_nested']} | {v['locality_clean']} of "
                                f"{v['trees']} |", True))
best = max(shap, key=lambda c: c["min_gap_fraction"])
checks.append(("best shaper", ", ".join(f(t) for t in best["ticks"][:-1]) + f" and {f(best['ticks'][-1])}", True))
for t in E2:
    for c in t["checked"]:
        if c["additive"]:
            checks.append((f"shaper {t['seed']},{t['k']}", "; ".join(f(x) for x in c["steps"]), True))
# the stored tables are complete
with gzip.open(RESULTS / "E1_tables.jsonl.gz", "rt", encoding="utf-8") as g:
    n_rows = sum(len(json.loads(l)["nested"]) for l in g)
checks.append(("tables", f"({f(n_rows)} builds in all)", n_rows == sum(2 ** t["bits"] for t in T)))

bad = 0
for name, phrase, ok in checks:
    found = phrase in rep
    if not (found and ok):
        bad += 1
        print("FAIL", name, "| phrase found:", found, "| value check:", ok, "|", phrase)
print(f"{len(checks) - bad} of {len(checks)} report checks pass")
sys.exit(1 if bad else 0)
