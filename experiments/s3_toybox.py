"""Step 3, Stage 2 scored run: the gate toybox, predictions B1-B11 of PREDICTIONS_STEP3.md.

  S2a  all 124,950 ordered triples of distinct catalog parts as gate cores (2 controls)
  S2b  300,000 random ordered quadruples (seed 3) as gate cores (3 controls)
  Selection per function found: smallest L_core (ties: search order) with a host available; host = smallest-period
  part outside the core with v2(host) >= v2(L_core) (ties: catalog order).
  B4/B5/B6/B11 on every selected gadget; B10 composition in 20 random bigger trees per 2-control gadget (seed 41).

Usage: python experiments/s3_toybox.py   -> results/S3_toybox.json
"""
import itertools
import json
import math
import random
import sys
import time
from collections import Counter

from common import RESULTS, Tree, all_bits, anf, degree, exact_ticks, leaf_view, node_info, parts
from ncse import nested
from ncse.carry import tick_law, wrap_fn
from ncse.gates import coords, gadget_tree, gate_name, verify_gadget
from ncse.lab.core import v2

P = parts()
IDX = {p.name: i for i, p in enumerate(P)}


def host_for(core, low=False):
    L = math.lcm(*[p.T for p in core])
    cand = [p for p in P if p not in core and ((v2(p.T) < v2(L)) if low else (v2(p.T) >= v2(L)))]
    return min(cand, key=lambda p: (p.T, IDX[p.name])) if cand else None


def search(cores, nbits):
    counts, best = Counter(), {}
    for n, core in enumerate(cores):
        law = tick_law(list(core))
        tt = tuple(wrap_fn(law, list(range(nbits))))
        counts[tt] += 1
        if (tt not in best or law["L"] < best[tt][0]) and host_for(core) is not None:
            best[tt] = (law["L"], n, [p.name for p in core])
    return counts, best


def gadget_from(names, host):
    return gadget_tree([P[IDX[x]] for x in names], host)


def b6_check(tree):
    """Independent plane-by-plane CRT recomputation of the root roster's ticks at every pattern."""
    for b in all_bits(tree.n_bits()):
        root, _ = tree.build(b)
        if exact_ticks(root.planes)[0] != sorted(root.ticks):
            return False
    return True


def b10(names, host, n_trees=20, seed=41):
    """The gadget as a child inside bigger trees: its own coordinates must match the standalone gadget exactly."""
    core = [P[IDX[x]] for x in names]
    alone = verify_gadget(gadget_tree(core, host))
    e, off = alone["measured"], alone["ctrl_offset"]
    rng = random.Random(seed)
    used = set(names) | {host.name}
    pool = [p for p in P if p.name not in used and p.T <= 10 ** 7]
    trials = ok = 0
    while trials < n_trees:
        gspec = [list(core), host]
        others = []
        for _ in range(rng.randint(1, 3)):
            if rng.random() < 0.5:
                others.append(rng.choice(pool))
            else:
                others.append(rng.sample(pool, rng.randint(2, 3)))
        kids = others[:]
        kids.insert(rng.randint(0, len(kids)), gspec)
        spec = kids if rng.random() < 0.5 else [kids, rng.choice(pool)]
        tree = Tree(spec)
        if tree.n_bits() > 9:  # keeps the exhaustive check fast; such trees are redrawn, not counted
            continue
        want = [p.name for p in core] + [host.name]
        g = next(x for x in node_info(tree)
                 if [tree.leaves()[i].name for i in x["leaves"]] == want and len(x["node"].kids) == 2)
        li, gb = g["leaves"], g["sub"]
        trials += 1
        good = True
        for b in all_bits(tree.n_bits()):
            root, lo = tree.build(b)
            if len(root.ticks) != 2:
                good = False
                break
            s = leaf_view(tree.leaves(), lo, root.ticks[0])
            r_ctrl, r_t = coords(core, host, [s[i] for i in li])
            ctrl = [b[i] for i in gb[:-1]]
            w = b[gb[-1]]
            k = sum(x << i for i, x in enumerate(ctrl))
            if list(r_ctrl) != [c ^ o for c, o in zip(ctrl, off)] or r_t != w ^ e[k]:
                good = False
                break
        ok += good
    return dict(trees=trials, ok=ok)


def main():
    nested.LABEL = "smaller"
    t0 = time.time()
    c2, best2 = search(itertools.permutations(P, 3), 2)
    print("S2a", sum(c2.values()), "cores", round(time.time() - t0), "s", flush=True)
    rng = random.Random(3)
    quads = [rng.sample(P, 4) for _ in range(300_000)]
    c3, best3 = search(quads, 3)
    print("S2b", sum(c3.values()), "cores", round(time.time() - t0), "s", flush=True)

    gadgets = []
    for tt, (L, n, names) in sorted(list(best2.items()) + list(best3.items()), key=lambda x: (len(x[0]), x[0])):
        core = [P[IDX[x]] for x in names]
        host = host_for(core)
        tree = gadget_from(names, host)
        v = verify_gadget(tree)
        nonlin = degree(anf(list(tt), len(names) - 1)) >= 2
        low = host_for(core, low=True) if nonlin else None
        absorbed = None
        if low is not None:
            va = verify_gadget(gadget_from(names, low))
            absorbed = len(set(va["measured"])) == 1
        b6 = b6_check(tree) if v["L"] <= 10 ** 9 else None
        rec = dict(function=gate_name(tt), table=list(tt), controls=len(names) - 1, degree=degree(anf(list(tt), len(names) - 1)),
                   core=names, host=host.name, low_host=low.name if low else None, absorbed=absorbed, b6=b6,
                   cores_with_this_function=(c2 if len(tt) == 4 else c3)[tt], **{k: v[k] for k in v if k not in ("core", "host")})
        if len(tt) == 4:
            rec["b10"] = b10(names, host)
        gadgets.append(rec)
        print(rec["function"], rec["ok"], rec.get("b10"), round(time.time() - t0), "s", flush=True)

    n2 = sum(c2.values())
    and_class = sum(v for tt, v in c2.items() if sum(tt) % 2 == 1)
    names3 = {gate_name(tt) for tt in c3}
    deg3 = sum(v for tt, v in c3.items() if degree(anf(list(tt), 3)) == 3)
    sel = gadgets
    nonlin_sel = [g for g in sel if g["degree"] >= 2 and g["low_host"]]
    b6_sel = [g for g in sel if g["b6"] is not None]
    two = [g for g in sel if g["controls"] == 2]
    score = dict(
        B1=c2.get((0, 1, 1, 1), 0) >= 1,
        B2=len(c2) == 16,
        B3=0.005 <= and_class / n2 <= 0.05,
        B4=all(g["ok"] for g in sel),
        B5=all(g["absorbed"] for g in nonlin_sel),
        B6=all(g["b6"] for g in b6_sel),
        B7=all(x in names3 for x in ("AND3", "OR3", "MAJ3")),
        B8=deg3 >= 1,
        B9="MUX" in names3,
        B10=all(g["b10"]["ok"] == g["b10"]["trees"] and g["b10"]["trees"] > 0 for g in two),
        B11=all(g["configs_one_to_one"] for g in sel),
    )
    res = dict(
        S2a=dict(cores=n2, functions=len(c2), and_class=and_class, and_class_share=and_class / n2,
                 counts={gate_name(tt): v for tt, v in sorted(c2.items(), key=lambda x: -x[1])}),
        S2b=dict(cores=sum(c3.values()), functions=len(c3), degree3_cores=deg3,
                 named={gate_name(tt): v for tt, v in c3.items() if not gate_name(tt).startswith("f")},
                 counts_by_degree=dict(Counter(degree(anf(list(tt), 3)) for tt in c3)),
                 cores_by_degree=dict(sum((Counter({degree(anf(list(tt), 3)): v}) for tt, v in c3.items()), Counter()))),
        gadgets=sel, nonlinear_with_low_host=len(nonlin_sel), b6_checked=len(b6_sel),
        score=score, passed=sum(score.values()), seconds=round(time.time() - t0))
    (RESULTS / "S3_toybox.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(dict(score=score, passed=res["passed"], S2a=res["S2a"], seconds=res["seconds"]), indent=1))


if __name__ == "__main__":
    sys.exit(main())
