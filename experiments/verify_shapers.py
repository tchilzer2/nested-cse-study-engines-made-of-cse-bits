"""Independent check of the nested 3-bit ordered shapers: rebuild each tree, and for the 8 input levels recompute the
root roster's ticks plane by plane with the generalized CRT (exact_ticks), not from the CSE data sheets."""
import json
import random
import sys

import nested
from nested import parts
from probe import random_tree, exact_ticks, OUT
from study import tables, shapers

nested.LABEL = "smaller"
P = parts()
small_pool = [p for p in P if p.T <= 20000]
targets = {(7, 30), (7, 34), (7, 58), (11, 33), (11, 42), (11, 86)}
out = []
for seed in (7, 11):
    rng = random.Random(seed)
    for k in range(100):
        depth = (2, 2, 3, 4)[k % 4]
        pool = small_pool if k % 5 == 0 else P
        tree = random_tree(pool, rng, depth, 11 if depth < 4 else 12)
        if (seed, k) not in targets:
            continue
        rows = tables(tree)
        nb = tree.n_bits()
        sh = shapers(rows, nb)
        perm, ticks = sh[0]
        ok = True
        for lev in range(8):
            b = [0] * nb
            for j, i in enumerate(perm):
                b[i] = lev >> j & 1
            root, _ = tree.build(b)
            tk, T = exact_ticks(root.planes)
            ok &= sorted(tk) == sorted(root.ticks) and len(tk) == 2 and min(tk) % (T // 2) == ticks[lev]
        L2 = rows[0]["L"] // 2
        rec = dict(seed=seed, k=k, depth=tree.depth(), leaves=[p.name for p in tree.leaves()], bits=nb,
                   n_shapers=len(sh), perm=perm, ticks=ticks, L_half=str(L2),
                   fractions=[round(t / L2, 4) for t in ticks], exact_crt_ok=bool(ok),
                   structure=repr([[getattr(c.leaf, "name", None) or [getattr(g.leaf, "name", None) or "subtree" for g in c.kids]
                                    for c in tree.kids]]))
        print(json.dumps(rec), flush=True)
        out.append(rec)
(OUT / "shapers_verified.json").write_text(json.dumps(out, indent=1))
