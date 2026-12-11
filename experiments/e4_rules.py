"""E4: two design rules tested on the same 300 E1 trees.

  E4a labelling rule: rebuild every tree with LABEL = "first-unit" (state 0 of a little CSE = the tick at which its
      first child is in state 0) and compare the AND count with the default "smaller tick" rule. Validity, bit count,
      configuration set and locality are rechecked under the new rule.
  E4b frozen coupling (control): the node above couples its children at the offsets it would use if every inner bit
      were 0, and inner writes ride on top without re-coupling. Count the trees in which every write pattern stays
      two-state.

Writes results/E4_rules.json.
"""
import json
from collections import Counter

from common import (CSE, RESULTS, Tree, all_bits, anf, canon, degree, lcm_all, nested, nested_rows, node_info, parts,
                    relative, tree_from_spec, v2)
from ncse.lab.cse import _crt_two
from ncse.lab.parts import Part


def frozen_build(t: Tree, it):
    """Like Tree._build, with the node's coupling offsets fixed at the all-zero inner write."""
    if t.leaf:
        return t.leaf, [0]
    units, sub_offs = [], []
    for k in t.kids:
        u, so = frozen_build(k, it)
        units.append(u)
        sub_offs.append(so)
    own = tuple(next(it) for _ in range(len(units) - 1))
    zero_units = [frozen_build(k, iter([0] * k.n_bits()))[0] for k in t.kids]
    offs = CSE(zero_units).offsets(own)
    planes = []
    for u, o in zip(units, offs):
        for (pr, d), m in zip(u.planes, u.m):
            planes.append((pr, (d + o) % m))
    states, period = sorted((x - offs[0]) % units[0].T for x in units[0].ticks), units[0].T
    for u, o in zip(units[1:], offs[1:]):
        states, period = _crt_two(states, period, u, o)
    f = Part(t.name, planes, "frozen", "nested", [u.name for u in units])
    f.__dict__["T"] = period
    f.__dict__["ticks"] = states
    return f, [o + s for o, so in zip(offs, sub_offs) for s in so]


def and_degree(tree):
    rows = nested_rows(tree)
    cvec = rows[0]["c"]
    nb = tree.n_bits()
    order = [r["b"] for r in rows]
    rel = {r["b"]: relative(r, cvec) for r in rows}
    deg = max(degree(anf([rel[b][j] for b in order], nb)) for j in range(len(cvec)))
    full = len({canon(r["s"], cvec) for r in rows}) == 2 ** nb
    leaves = tree.leaves()
    clean = True
    for node in node_info(tree):
        idx = node["leaves"]
        Lu = lcm_all([leaves[i].T for i in idx])
        cu = [int(v2(leaves[i].T) == v2(Lu)) for i in idx]
        R = {r["b"]: canon([r["s"][i] for i in idx], cu) for r in rows}
        for i in range(nb):
            if i not in node["sub"] and any(R[b] != R[tuple(x ^ (j == i) for j, x in enumerate(b))] for b in R):
                clean = False
    return deg, full, clean


byname = {p.name: p for p in parts()}
trees = [json.loads(l) for l in (RESULTS / "E1_trees.jsonl").read_text().splitlines()]
A = Counter()
per_tree = []
for r in trees:
    tree = tree_from_spec(r["spec"], byname)
    nested.LABEL = "first-unit"
    deg_fu, full_fu, clean_fu = and_degree(tree)
    nested.LABEL = "smaller"
    n_two = sum(len(frozen_build(tree, iter(b))[0].ticks) == 2 for b in all_bits(tree.n_bits()))
    total = 2 ** tree.n_bits()
    A["trees"] += 1
    A["and_smaller"] += r["degree"] >= 2
    A["and_first_unit"] += deg_fu >= 2
    A["and_both"] += r["degree"] >= 2 and deg_fu >= 2
    A["first_unit_full_config_set"] += full_fu
    A["first_unit_locality_clean"] += clean_fu
    A[f"depth{r['depth']}_and_first_unit"] += deg_fu >= 2
    A["frozen_all_two_state"] += n_two == total
    A["frozen_writes_two_state"] += n_two
    A["frozen_writes"] += total
    per_tree.append(dict(seed=r["seed"], k=r["k"], degree_smaller=r["degree"], degree_first_unit=deg_fu,
                         frozen_two_state=n_two, writes=total))
res = dict(summary=dict(A), trees=per_tree)
(RESULTS / "E4_rules.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps(dict(A), indent=1))
