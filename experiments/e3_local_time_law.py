"""E3: the local time law. Inside every little CSE of the 300 E1 trees, with every other bit 0: does writing
bit i move that little CSE's tick exactly when the written child's period does not divide the lcm of its siblings'
periods? (The Phase 5 law, Delta_i = 0 iff T_i | lcm(others), applied to each little CSE on its own.)
Writes results/E3_local_time_law.json."""
import json
from collections import Counter

from common import CSE, RESULTS, lcm_all, nested, node_info, parts, tree_from_spec

nested.LABEL = "smaller"
byname = {p.name: p for p in parts()}
trees = [json.loads(l) for l in (RESULTS / "E1_trees.jsonl").read_text().splitlines()]
A = Counter()
mismatches = []
for r in trees:
    tree = tree_from_spec(r["spec"], byname)
    for node in node_info(tree):
        t, sb, own = node["node"], node["sub"], node["own"]
        units = [k.build([0] * k.n_bits())[0] for k in t.kids]
        f = CSE(units)
        base = t.build([0] * len(sb))[0]
        for j, i in enumerate(f.written):
            loc = [0] * len(sb)
            loc[sb.index(own[j])] = 1
            u = t.build(loc)[0]
            moved = min(u.ticks) % (u.T // 2) != min(base.ticks) % (base.T // 2)
            others = lcm_all([x.T for q, x in enumerate(units) if q != i])
            law = others % units[i].T != 0
            A["bits"] += 1
            A["agree"] += moved == law
            A["moved"] += moved
            if moved != law:
                mismatches.append(dict(seed=r["seed"], k=r["k"], node=node["name"], bit=own[j]))
res = dict(A) | dict(mismatches=mismatches)
(RESULTS / "E3_local_time_law.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print(res)
