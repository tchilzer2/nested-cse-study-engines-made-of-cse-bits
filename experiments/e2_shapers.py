"""E2: independent check of every nested 3-bit ordered shaper found in E1. For each of the 8 input levels the root
roster's ticks are recomputed plane by plane with the generalized CRT (exact_ticks), not from the CSE data sheets.
Also records each shaper's step sizes (is the map additive?) and its spread over the half-period.
Writes results/E2_shapers.json."""
import json

from common import RESULTS, exact_ticks, nested, parts, tree_from_spec

nested.LABEL = "smaller"
byname = {p.name: p for p in parts()}
trees = [json.loads(l) for l in (RESULTS / "E1_trees.jsonl").read_text().splitlines()]
out = []
for r in trees:
    if not r["shapers_nested"]:
        continue
    tree = tree_from_spec(r["spec"], byname)
    nb = tree.n_bits()
    checks = []
    for ex in r["shaper_examples"]:
        perm, ticks = ex["order"], [int(x) for x in ex["ticks"]]
        ok = True
        for lev in range(8):
            b = [0] * nb
            for j, i in enumerate(perm):
                b[i] = lev >> j & 1
            root, _ = tree.build(b)
            tk, T = exact_ticks(root.planes)
            ok &= len(tk) == 2 and tk == sorted(root.ticks) and tk[0] % (T // 2) == ticks[lev]
        L2 = int(r["L"]) // 2
        steps = [ticks[1] - ticks[0], ticks[2] - ticks[0], ticks[4] - ticks[0]]
        additive = all(ticks[lev] == ticks[0] + sum(steps[j] for j in range(3) if lev >> j & 1) for lev in range(8))
        checks.append(dict(order=perm, order_owners=[r["bit_owner"][i] for i in perm], ticks=ticks,
                           fractions_of_half_period=[round(t / L2, 4) for t in ticks],
                           steps=steps, additive=additive, exact_crt_ok=bool(ok),
                           span_fraction=round((ticks[-1] - ticks[0]) / L2, 4),
                           min_gap_fraction=round(min(b - a for a, b in zip(ticks, ticks[1:])) / L2, 4)))
    out.append(dict(seed=r["seed"], k=r["k"], depth=r["depth"], spec=r["spec"], bits=nb, L=r["L"],
                    n_shapers=r["shapers_nested"], checked=checks))
    print(r["seed"], r["k"], r["depth"], nb, r["shapers_nested"],
          [(c["exact_crt_ok"], c["additive"], c["span_fraction"], c["min_gap_fraction"]) for c in checks])
(RESULTS / "E2_shapers.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(len(out), "trees,", sum(len(o["checked"]) for o in out), "shapers checked,",
      sum(c["exact_crt_ok"] for o in out for c in o["checked"]), "pass")
