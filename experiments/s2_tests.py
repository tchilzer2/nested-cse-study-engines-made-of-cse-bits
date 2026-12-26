"""Step 2 tests B1-B8 (PREDICTIONS_STEP2.md). Writes results/S2_results.json and results/S2_trees.jsonl.

Usage: python experiments/s2_tests.py            (the scored run: seeds 17 and 19, 200 trees each)
       python experiments/s2_tests.py --smoke    (seed 1, 8 trees, B1 with 500 vectors, B2 on the 2 smallest sets)
"""
from __future__ import annotations

import itertools
import json
import random
import sys
import time
from collections import Counter

import numpy as np

from common import (RESULTS, CSE, Tree, all_bits, canon, flat_rows, lcm_all, nested, parts, v2)
from ncse.lab.core import joint_ticks
from ncse.lab.engine import Construct
from ncse.nested import flatten_cse, leaf_view

SMOKE = "--smoke" in sys.argv
P = parts()
BY = {p.name: p for p in P}
SMALL = [p for p in P if p.T <= 20000]


# ------------------------------------------------------------------ the Pairwise Rule
def rule_solutions(ps, offs):
    """The Pairwise Rule as stated: per pair, d_ij must be 0 or g/2, then one GF(2) equation. Returns the solvable s."""
    n = len(ps)
    eqs = []  # (i, j or None, value): s_i ^ s_j = value, or s_i = value
    for i, j in itertools.combinations(range(n), 2):
        Ti, Tj = ps[i].T, ps[j].T
        g = np.gcd(Ti, Tj)
        d = ((ps[i].ticks[0] - offs[i]) - (ps[j].ticks[0] - offs[j])) % g
        if d not in (0, g // 2):
            return []
        val = int(d == g // 2)
        if v2(Ti) == v2(Tj):
            eqs.append((i, j, val))
        elif v2(Ti) < v2(Tj):
            eqs.append((i, None, val))
        else:
            eqs.append((j, None, val))
    sols = []
    for s in itertools.product((0, 1), repeat=n):
        if all((s[i] ^ s[j] if j is not None else s[i]) == val for i, j, val in eqs):
            sols.append(s)
    return sols


def exact(ps, offs):
    """Exact joint ticks by the generalized CRT over the parts' admissible sets, and the state vector at each."""
    sets = [[(x - o) % p.T for x in p.ticks] for p, o in zip(ps, offs)]
    tk, L = joint_ticks(sets, [p.T for p in ps])
    states = sorted(tuple(p.ticks.index((t + o) % p.T) for p, o in zip(ps, offs)) for t in tk)
    return tk, L, states


def b1(rng, n_vec):
    A = Counter()
    for k in range(n_vec):
        ps = [rng.choice(SMALL) for _ in range(rng.randint(2, 6))]
        mode = k % 2
        if mode == 0:
            offs = [rng.randrange(p.T) for p in ps]
        else:  # a two-state configuration with one offset moved
            s = [rng.randint(0, 1) for _ in ps]
            t = rng.randrange(lcm_all([p.T for p in ps]))
            offs = [(p.ticks[0] + si * p.T // 2 - t) % p.T for p, si in zip(ps, s)]
            i = rng.randrange(len(ps))
            g = np.gcd(ps[i].T, lcm_all([q.T for j, q in enumerate(ps) if j != i]))
            choice = rng.randint(0, 2)
            shift = 0 if choice == 0 else (g // 2 if choice == 1 else rng.randrange(ps[i].T))
            offs[i] = (offs[i] + shift) % ps[i].T
        tk, L, states = exact(ps, offs)
        sols = rule_solutions(ps, offs)
        A["vectors"] += 1
        A[f"mode{mode}"] += 1
        A["ticks_0_or_2"] += len(tk) in (0, 2)
        A["agree"] += sorted(sols) == states
        A["two_state"] += len(tk) == 2
    return dict(A)


# ------------------------------------------------------------------ the Two-State Theorem: full enumeration
B2_SETS = [["pair_7_19", "inner_7_97_17"], ["pair_7_19", "triple_17_19_97"], ["inner_7_97_17", "triple_17_19_97"],
           ["triple_17_19_97", "quad_17_19_97_193"], ["pair_7_19", "inner_7_97_17", "triple_17_19_97"],
           ["pair_7_19", "inner_7_97_17", "triple_17_19_97", "quad_17_19_97_193"]]


def b2(names):
    """Joint tick count of EVERY offset vector by brute force over all t in [0, L)."""
    ps = [BY[n] for n in names]
    L = lcm_all([p.T for p in ps])
    t = np.arange(L)
    adm = []
    for p in ps:
        a = np.zeros(p.T, bool)
        a[p.ticks] = True
        adm.append(a)
    last = ps[-1]
    M = np.stack([adm[-1][(t + o) % last.T] for o in range(last.T)], axis=1).astype(np.float32)  # L x T_last
    hist = Counter()
    for combo in itertools.product(*[range(p.T) for p in ps[:-1]]):
        B = np.ones(L, bool)
        for p, a, o in zip(ps[:-1], adm[:-1], combo):
            B &= a[(t + o) % p.T]
        cnt = B.astype(np.float32) @ M
        for v, c in zip(*np.unique(np.rint(cnt).astype(int), return_counts=True)):
            hist[int(v)] += int(c)
    total = int(np.prod([p.T for p in ps], dtype=object))
    pred = 2 ** (len(ps) - 1) * L
    return dict(parts=names, L=L, vectors=total, histogram={str(k): v for k, v in sorted(hist.items())},
                predicted_two_state=pred, ok=hist.get(2, 0) == pred and set(hist) <= {0, 2} and sum(hist.values()) == total)


# ------------------------------------------------------------------ the new sample
def random_tree2(rng, depth, repeats, max_leaves=12, max_children=4):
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


def build_record(tree, bits):
    """Build like Tree.build, also recording every little CSE: its roster, leaf range, offset from the root."""
    it = iter(bits)
    counter = [0]

    def rec(t):
        if t.leaf:
            counter[0] += 1
            return t.leaf, [0], []
        l0 = counter[0]
        units, sub_offs, sub_recs = [], [], []
        for k in t.kids:
            u, so, rr = rec(k)
            units.append(u)
            sub_offs.append(so)
            sub_recs.append(rr)
        own = tuple(next(it) for _ in range(len(units) - 1))
        offs = CSE(units).offsets(own)
        f = flatten_cse(t.name, units, own)
        lo = [o + s for o, so in zip(offs, sub_offs) for s in so]
        recs = [dict(r, off=r["off"] + o) for o, rr in zip(offs, sub_recs) for r in rr]
        recs.append(dict(name=t.name, f=f, leaves=list(range(l0, counter[0])), lo=lo, off=0))
        return f, lo, recs
    f, lo, recs = rec(tree)
    return f, lo, recs


def node_list(tree):
    out, bit = [], [0]

    def walk(t):
        if t.leaf:
            return
        b0 = bit[0]
        for k in t.kids:
            walk(k)
        own = list(range(bit[0], bit[0] + len(t.kids) - 1))
        bit[0] += len(t.kids) - 1
        out.append(dict(name=t.name, node=t, own=own, sub=list(range(b0, bit[0]))))
    walk(tree)
    return out


def b3_node(t, rng):
    """The Write Lemma on one little CSE, checked with the engine's own coupling (Construct, direct mode)."""
    res = Counter()
    for inner in ("zero", "random"):
        units = [k.build([rng.randint(0, 1) if inner == "random" else 0 for _ in range(k.n_bits())])[0] for k in t.kids]
        f = CSE(units)
        cvec = [int(v2(u.T) == v2(f.L)) for u in units]
        c0 = f.carriers[0]
        nw = len(f.written)
        for base in ((0,) * nw, tuple(rng.randint(0, 1) for _ in range(nw))):
            cb = Construct(units, base, "direct")
            sb = cb.part_states(cb.ticks[0])
            rb = [x ^ (sb[c0] & c) for x, c in zip(sb, cvec)]
            for j, i in enumerate(f.written):
                w = list(base)
                w[j] ^= 1
                cw = Construct(units, tuple(w), "direct")
                res["writes"] += 1
                if cw.N != 2:
                    continue
                res["two_state"] += 1
                sw = cw.part_states(cw.ticks[0])
                rw = [x ^ (sw[c0] & c) for x, c in zip(sw, cvec)]
                res["flip_exact"] += [a ^ b for a, b in zip(rb, rw)] == [int(q == i) for q in range(len(units))]
    return res


def tree_tests(tree, rng):
    leaves = tree.leaves()
    n, nb = len(leaves), tree.n_bits()
    nodes = node_list(tree)
    out = dict(n=n, bits=nb, depth=tree.depth(), repeats=len({p.name for p in leaves}) < n, spec=tree.spec())
    r3 = Counter()
    for node in nodes:
        r3.update(b3_node(node["node"], rng))
    out["B3"] = dict(r3)
    fr, f = flat_rows(leaves)
    for rule in ("smaller", "first-unit"):
        nested.LABEL = rule
        try:
            rows, b4_bad, b4_checks = {}, 0, 0
            for b in all_bits(nb):
                root, lo, recs = build_record(tree, b)
                X = root.ticks[0]
                s = leaf_view(leaves, lo, X)
                s1 = leaf_view(leaves, lo, X + root.T // 2)
                rows[b] = (s, tuple(x ^ y for x, y in zip(s, s1)), root.T)
                for rc in recs:  # the Decomposition Lemma
                    U = rc["f"]
                    idx = rc["leaves"]
                    sub = [leaves[i] for i in idx]
                    tau = (X + rc["off"]) % U.T
                    sigma = U.ticks.index(tau)
                    SU = leaf_view(sub, rc["lo"], U.ticks[0])
                    cU = [int(v2(p.T) == v2(U.T)) for p in sub]
                    pred = [x ^ (sigma & c) for x, c in zip(SU, cU)]
                    b4_checks += 1
                    b4_bad += pred != [s[i] for i in idx]
            ok_valid = True
        except (ValueError, IndexError):
            ok_valid = False
            out[rule] = dict(valid=False)
            continue
        cvec = rows[(0,) * nb][1]
        L = rows[(0,) * nb][2]
        top = tuple(int(v2(p.T) == v2(L)) for p in leaves)
        # B5 locality
        leaks = 0
        recs0 = build_record(tree, (0,) * nb)[2]
        ranges = {rc["name"]: rc["leaves"] for rc in recs0}
        for node in nodes:
            idx = ranges[node["name"]]
            cu = [int(v2(leaves[i].T) == v2(lcm_all([leaves[j].T for j in idx]))) for i in idx]
            R = {b: canon([v[0][i] for i in idx], cu) for b, v in rows.items()}
            for i in range(nb):
                if i not in node["sub"] and any(R[b] != R[tuple(x ^ (j == i) for j, x in enumerate(b))] for b in R):
                    leaks += 1
        cn = {canon(v[0], cvec) for v in rows.values()}
        cf = {canon(r["s"], cvec) for r in fr}
        out[rule] = dict(valid=ok_valid, B4_checks=b4_checks, B4_bad=b4_bad, B5_leaks=leaks,
                         B6=(nb == n - 1 == len(f.written) and len(cn) == 2 ** nb and cn == cf and L == f.L),
                         B7=(all(v[1] == cvec for v in rows.values()) and cvec == top))
    nested.LABEL = "smaller"
    return out


def main():
    t0 = time.time()
    rng = random.Random(1 if SMOKE else 2026_12_10)
    res = dict(smoke=SMOKE)
    res["B1"] = b1(rng, 500 if SMOKE else 20000)
    print("B1", res["B1"], round(time.time() - t0, 1), "s", flush=True)
    res["B2"] = [b2(s) for s in (B2_SETS[:2] if SMOKE else B2_SETS)]
    for r in res["B2"]:
        print("B2", r["parts"], r["histogram"], "pred", r["predicted_two_state"], r["ok"], flush=True)
    print(round(time.time() - t0, 1), "s", flush=True)
    seeds = (1,) if SMOKE else (17, 19)
    per = 8 if SMOKE else 200
    trees = []
    for seed in seeds:
        trng = random.Random(seed)
        for k in range(per):
            depth = (2, 3, 4, 5)[k % 4]
            tree = random_tree2(trng, depth, repeats=(seed == 19 or (SMOKE and k % 2 == 1)))
            r = tree_tests(tree, random.Random(seed * 1000 + k))
            r.update(seed=seed, k=k)
            trees.append(r)
        print("seed", seed, "done", round(time.time() - t0, 1), "s", flush=True)
    S = Counter()
    for r in trees:
        grp = "repeats" if r["repeats"] else "distinct"
        S["trees"] += 1
        S[f"trees_{grp}"] += 1
        S[f"depth{r['depth']}"] += 1
        S["B3_writes"] += r["B3"].get("writes", 0)
        S["B3_two_state"] += r["B3"].get("two_state", 0)
        S["B3_flip_exact"] += r["B3"].get("flip_exact", 0)
        for rule in ("smaller", "first-unit"):
            x = r[rule]
            S[f"{rule}_valid"] += x["valid"]
            if not x["valid"]:
                continue
            S[f"{rule}_B4_checks"] += x["B4_checks"]
            S[f"{rule}_B4_bad"] += x["B4_bad"]
            S[f"{rule}_B5_clean"] += x["B5_leaks"] == 0
            S[f"{rule}_B6"] += x["B6"]
            S[f"{rule}_B7"] += x["B7"]
            S[f"{rule}_{grp}_all_pass"] += (x["B4_bad"] == 0 and x["B5_leaks"] == 0 and x["B6"] and x["B7"])
        S[f"{grp}_B3_pass"] += r["B3"].get("flip_exact", 0) == r["B3"].get("writes", 0)
    res["sample"] = dict(S)
    res["seconds"] = round(time.time() - t0, 1)
    print(json.dumps(res["sample"], indent=1))
    tag = "S2_smoke" if SMOKE else "S2"
    (RESULTS / f"{tag}_results.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    (RESULTS / f"{tag}_trees.jsonl").write_text("\n".join(json.dumps(r) for r in trees) + "\n", encoding="utf-8")
    print(res["seconds"], "s")


if __name__ == "__main__":
    main()
