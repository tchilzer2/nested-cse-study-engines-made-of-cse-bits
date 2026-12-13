"""Step 3, development check (declared development set: Report 1's 300 trees, results/E1_trees.jsonl).

Checks, for every tree and every write pattern:
  D1 decomposition   real engine configuration == predicted_config (tree shape + write bits + wrap bits, pure GF(2)),
                     up to the root free bit
  D2 canonical       the physical canonical engine (ncse.carry.canonical_build) == predicted_config with all wraps 0,
                     and its relative configuration is affine (ANF degree <= 1) in the bits
  D3 AND source      the tree has an AND term  <=>  some wrap flip, as a function of the bits, has ANF degree >= 2
  D4 half-circle law for every little CSE (not the root), its label wrap beta as a function of its own bits, with
                     every bit below it at 0 and at one random setting, equals wrap_fn(tick_law(...))
Writes results/S3_dev.json. This is development: the law may be corrected here, and every correction is recorded.
"""
import json
import random
import sys
import time
from collections import Counter

from common import (RESULTS, all_bits, anf, canon, degree, leaf_view, node_info, parts, tree_from_spec)
from ncse import nested
from ncse.carry import anchor_tick, canonical_build, predicted_config, tick_law, wrap_fn, wraps


def rel(s, c):
    c0 = c.index(1)
    return tuple(a ^ (s[c0] & ci) for a, ci in zip(s, c))


def config(tree, builder, b):
    leaves = tree.leaves()
    root, lo = builder(tree, b)
    X = root.ticks[0]
    s0 = leaf_view(leaves, lo, X)
    s1 = leaf_view(leaves, lo, X + root.T // 2)
    return tuple(s0), tuple(a ^ x for a, x in zip(s0, s1))


def subtree_build(node, bits_below):
    """Real engine build of one internal node's children, given the bits of everything below the node."""
    it = iter(bits_below)
    kids = []
    for k in node.kids:
        part, lo = k._build(it)
        kids.append((part, lo, k.leaves()))
    return kids


def check_tree(tree, rng):
    nested.LABEL = "smaller"
    nb = tree.n_bits()
    order = list(all_bits(nb))
    out = Counter()
    eng_rel, can_rel, flips = [], [], {}
    for b in order:
        s, c = config(tree, lambda t, x: t.build(x), b)
        W = wraps(tree, b)
        p = predicted_config(tree, b, W)
        out["patterns"] += 1
        out["D1_mismatch"] += canon(p, c) != canon(s, c)
        cs, cc = config(tree, canonical_build, b)
        p0 = predicted_config(tree, b, [])
        out["D2_mismatch"] += canon(p0, cc) != canon(cs, cc)
        eng_rel.append(rel(s, c))
        can_rel.append(rel(cs, cc))
        for w in W:
            flips.setdefault((w["node"], w["k"]), []).append(w["flip"])
    n = len(eng_rel[0])
    eng_deg = max(degree(anf([r[j] for r in eng_rel], nb)) for j in range(n))
    can_deg = max(degree(anf([r[j] for r in can_rel], nb)) for j in range(n))
    flip_deg = max((degree(anf(v, nb)) for v in flips.values()), default=0)
    # D4: half-circle law on every non-root little CSE
    d4 = Counter()
    for info in node_info(tree):
        node = info["node"]
        if node is tree or node.leaf:
            continue
        below = [i for i in info["sub"] if i not in info["own"]]
        for setting in ("zero", "random"):
            bits_below = [0] * len(below) if setting == "zero" else [rng.randint(0, 1) for _ in below]
            kids = subtree_build(node, bits_below)
            units = [k[0] for k in kids]
            law = tick_law(units, [k[2] for k in kids], [k[1] for k in kids])
            tt = wrap_fn(law, list(range(len(units) - 1)))
            for idx, w in enumerate(all_bits(len(units) - 1)):
                f = nested.flatten_cse(node.name, units, w)
                offs = nested.CSE(units).offsets(w)
                lv = [p for k in kids for p in k[2]]
                lo = [o + s for o, k in zip(offs, kids) for s in k[1]]
                beta = int(f.ticks[0] != anchor_tick(f.ticks, f.T, lv, lo))
                d4["checks"] += 1
                d4["mismatch"] += beta != tt[idx]
            d4["wrap_fns"] += 1
            d4["nonlinear_wrap_fns"] += degree(anf(tt, len(units) - 1)) >= 2
    return dict(bits=nb, eng_degree=eng_deg, can_degree=can_deg, flip_degree=flip_deg,
                D1_mismatch=out["D1_mismatch"], D2_mismatch=out["D2_mismatch"], patterns=out["patterns"],
                D4_checks=d4["checks"], D4_mismatch=d4["mismatch"], D4_wrap_fns=d4["wrap_fns"],
                D4_nonlinear=d4["nonlinear_wrap_fns"])


def main():
    byname = {p.name: p for p in parts()}
    trees = [json.loads(l) for l in (RESULTS / "E1_trees.jsonl").read_text().splitlines()]
    rng = random.Random(2026_12_13)
    rows, t0 = [], time.time()
    for i, r in enumerate(trees):
        tree = tree_from_spec(r["spec"], byname)
        res = check_tree(tree, rng)
        assert res["eng_degree"] == r["degree"], (r["seed"], r["k"], res["eng_degree"], r["degree"])
        rows.append(dict(seed=r["seed"], k=r["k"], depth=r["depth"], **res))
        if i % 25 == 0:
            print(i, round(time.time() - t0), "s", flush=True)
    S = Counter()
    for x in rows:
        S["trees"] += 1
        S["patterns"] += x["patterns"]
        S["D1_mismatch_patterns"] += x["D1_mismatch"]
        S["D2_mismatch_patterns"] += x["D2_mismatch"]
        S["D2_canonical_nonaffine_trees"] += x["can_degree"] >= 2
        S["trees_with_and"] += x["eng_degree"] >= 2
        S["trees_with_nonlinear_flip"] += x["flip_degree"] >= 2
        S["D3_agree"] += (x["eng_degree"] >= 2) == (x["flip_degree"] >= 2)
        S["D4_checks"] += x["D4_checks"]
        S["D4_mismatch"] += x["D4_mismatch"]
        S["D4_wrap_fns"] += x["D4_wrap_fns"]
        S["D4_nonlinear_wrap_fns"] += x["D4_nonlinear"]
    res = dict(note="Development set (Report 1's 300 trees). Corrections made during development: none yet.",
               summary=dict(S), seconds=round(time.time() - t0), trees=rows)
    (RESULTS / "S3_dev.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(dict(S), indent=1))


if __name__ == "__main__":
    sys.exit(main())
