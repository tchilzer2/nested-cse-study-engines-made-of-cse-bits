"""Step 3, Stage 1 scored run: predictions A1-A8 of PREDICTIONS_STEP3.md on held-out trees (seeds 23 and 29).

Usage: python experiments/s3_tests.py   -> results/S3_results.json, results/S3_trees.jsonl
"""
import json
import random
import sys
import time
from collections import Counter

from common import RESULTS, Tree, all_bits, anf, degree, parts
from s3_dev import check_tree
from ncse import nested
from ncse.carry import wraps

P = parts()


def random_tree2(rng, depth, repeats, max_leaves=12, max_children=4):
    """The Step 2 sampler (experiments/s2_tests.py), copied unchanged so this script runs on its own."""
    while True:
        pool = list(P)
        rng.shuffle(pool)
        it = iter(pool)

        def leaf():
            return rng.choice(P) if repeats else next(it)

        def make(d):
            if d == 0:
                return leaf()
            k = rng.randint(2, max_children)
            return [make(d - 1 if (rng.random() < 0.55 or d == 1) else 0) for _ in range(k)]
        try:
            spec = make(depth)
        except StopIteration:
            continue
        t = Tree(spec)
        if len(t.leaves()) <= max_leaves and t.depth() == depth:
            return t


def flat_control(tree):
    """A8: the tree's leaves as one depth-1 CSE: wrap flips constant and the configuration map affine."""
    from s3_dev import config, rel
    flat = Tree(list(tree.leaves()))
    nb = flat.n_bits()
    flips, rows = set(), []
    for b in all_bits(nb):
        flips.add(tuple(w["flip"] for w in wraps(flat, b)))
        s, c = config(flat, lambda t, x: t.build(x), b)
        rows.append(rel(s, c))
    deg = max(degree(anf([r[j] for r in rows], nb)) for j in range(len(rows[0])))
    return dict(flat_flips_constant=len(flips) == 1, flat_degree=deg)


def main():
    nested.LABEL = "smaller"
    out, t0 = [], time.time()
    for seed in (23, 29):
        trng = random.Random(seed)
        for k in range(200):
            depth = (2, 3, 4, 5)[k % 4]
            tree = random_tree2(trng, depth, repeats=(seed == 29))
            r = check_tree(tree, random.Random(seed * 1000 + k))
            r.update(flat_control(tree))
            r.update(seed=seed, k=k, depth=depth, spec=tree.spec(), n_leaves=len(tree.leaves()))
            out.append(r)
        print("seed", seed, "done", round(time.time() - t0), "s", flush=True)
    S = Counter()
    by_depth = {d: Counter() for d in (2, 3, 4, 5)}
    for x in out:
        S["trees"] += 1
        S["patterns"] += x["patterns"]
        S["A1_mismatch_patterns"] += x["D1_mismatch"]
        S["A2_mismatch_patterns"] += x["D2_mismatch"]
        S["A2_canonical_affine_trees"] += x["can_degree"] <= 1
        S["A3_agree"] += (x["eng_degree"] >= 2) == (x["flip_degree"] >= 2)
        S["A4_checks"] += x["D4_checks"]
        S["A4_mismatch"] += x["D4_mismatch"]
        S["trees_with_and"] += x["eng_degree"] >= 2
        S[f"degree_{x['eng_degree']}"] += 1
        S["A8_flat_ok"] += x["flat_flips_constant"] and x["flat_degree"] <= 1
        by_depth[x["depth"]]["trees"] += 1
        by_depth[x["depth"]]["with_and"] += x["eng_degree"] >= 2
    share = {d: v["with_and"] / v["trees"] for d, v in by_depth.items()}
    max_deg = max(x["eng_degree"] for x in out)
    score = dict(
        A1=S["A1_mismatch_patterns"] == 0,
        A2=S["A2_mismatch_patterns"] == 0 and S["A2_canonical_affine_trees"] == 400,
        A3=S["A3_agree"] == 400,
        A4=S["A4_mismatch"] == 0,
        A5=share[5] > share[2],
        A6=0.15 <= S["trees_with_and"] / 400 <= 0.40,
        A7=S["degree_3"] >= 1 and max_deg <= 4,
        A8=S["A8_flat_ok"] == 400,
    )
    res = dict(summary=dict(S), and_share_by_depth=share, and_share=S["trees_with_and"] / 400, max_degree=max_deg,
               score=score, passed=sum(score.values()), seconds=round(time.time() - t0))
    (RESULTS / "S3_results.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    (RESULTS / "S3_trees.jsonl").write_text("\n".join(json.dumps(x) for x in out) + "\n", encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    sys.exit(main())
