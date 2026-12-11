"""E1: the main study. For each of the 300 sampled trees, every write pattern of the nested engine against the flat CSE
over the same parts:

  S1 validity   every write two-state (data sheets); depth-2 small-pool trees rechecked by the generalized CRT
  S2 bits       nested bits == leaves - 1 == flat bits; same period L; same configuration set; one config per write
  S3 locality   does a bit outside a little CSE ever change the relations inside it?
  S4 algebra    GF(2) degree of the configuration map; the AND terms and where their bits sit in the tree
  S5 time       bits that move the root tick, distinct root ticks, nested vs flat
  S6 shaping    3-bit ordered shapers (8 levels -> 8 strictly increasing ticks), nested vs flat

Writes results/E1_trees.jsonl (one record per tree), results/E1_tables.jsonl.gz (every write pattern of every tree,
nested and flat) and results/E1_summary.json.
"""
from __future__ import annotations

import gzip
import json
import time
from collections import Counter, defaultdict

from common import (RESULTS, all_bits, anf, canon, degree, exact_ticks, flat_rows, lcm_all, nested, nested_rows,
                    node_info, relation, relative, sample_trees, shapers, v2)


def analyse(entry):
    tree = entry["tree"]
    leaves = tree.leaves()
    n, nb = len(leaves), tree.n_bits()
    rows = nested_rows(tree)
    fr, f = flat_rows(leaves)
    r = dict(seed=entry["seed"], k=entry["k"], depth=tree.depth(), spec=tree.spec(), n_leaves=n, bits=nb,
             flat_bits=len(f.written), L=str(rows[0]["L"]), L_equal_flat=rows[0]["L"] == f.L,
             leaf_T=[p.T for p in leaves], leaf_v2=[v2(p.T) for p in leaves])
    # S1
    r["two_state_all"] = True  # leaf_view raised otherwise; root.ticks always has 2 entries by construction
    if entry["crt_check"]:
        ok = True
        for row in rows:
            tk, T = exact_ticks(row["root"].planes)
            ok &= T == row["L"] and tk == sorted(row["root"].ticks)
        r["crt_check"] = bool(ok)
    # S2
    cvec = rows[0]["c"]
    r["carrier_vector"] = list(cvec)
    r["carrier_vector_fixed"] = all(row["c"] == cvec for row in rows)
    r["carrier_vector_is_top_v2"] = list(cvec) == [int(v2(p.T) == v2(rows[0]["L"])) for p in leaves]
    cn = {canon(row["s"], cvec) for row in rows}
    cf = {canon(row["s"], cvec) for row in fr}
    r["configs_nested"], r["configs_flat"] = len(cn), len(cf)
    r["same_config_set"] = cn == cf
    # S3
    info = node_info(tree)
    leaks = []
    by_bits = {row["b"]: row for row in rows}
    for node in info:
        idx = node["leaves"]
        Lu = lcm_all([leaves[i].T for i in idx])
        cu = [int(v2(leaves[i].T) == v2(Lu)) for i in idx]
        R = {b: canon([row["s"][i] for i in idx], cu) for b, row in by_bits.items()}
        for i in range(nb):
            if i in node["sub"]:
                continue
            if any(R[b] != R[tuple(x ^ (j == i) for j, x in enumerate(b))] for b in R):
                leaks.append([node["name"], i])
    r["locality_leaks"] = leaks
    r["n_little_cses"] = len(info)
    # S4
    owner = {i: node["name"] for node in info for i in node["own"]}
    r["bit_owner"] = [owner[i] for i in range(nb)]
    order = [row["b"] for row in rows]
    rel = {row["b"]: relative(row, cvec) for row in rows}
    degs, mons = [], set()
    for j in range(n):
        co = anf([rel[b][j] for b in order], nb)
        degs.append(degree(co))
        for kk, c in enumerate(co):
            if c and bin(kk).count("1") >= 2:
                mons.add(tuple(i for i in range(nb) if kk >> i & 1))
    r["degree"] = max(degs)
    r["leaf_degrees"] = degs
    r["and_terms"] = [dict(bits=list(m), owners=[owner[i] for i in m],
                           where=relation(owner[m[0]], owner[m[1]]) if len(m) == 2 else "three or more bits")
                      for m in sorted(mons)]
    rf = {row["b"]: relative(row, cvec) for row in fr}
    r["flat_degree"] = max(degree(anf([rf[b][j] for b in [row["b"] for row in fr]], len(f.written))) for j in range(n))
    # S5
    X = {row["b"]: row["X"] for row in rows}
    z = tuple([0] * nb)
    r["root_time_bits"] = [i for i in range(nb) if X[tuple(int(j == i) for j in range(nb))] != X[z]]
    Xf = {row["b"]: row["X"] for row in fr}
    zf = tuple([0] * len(f.written))
    r["flat_time_bits"] = [i for i in range(len(f.written))
                           if Xf[tuple(int(j == i) for j in range(len(f.written)))] != Xf[zf]]
    r["distinct_ticks_nested"], r["distinct_ticks_flat"] = len(set(X.values())), len(set(Xf.values()))
    # local time: does bit i (others 0) move the tick of the little CSE that owns it?
    local = []
    for node in info:
        t, sb = node["node"], node["sub"]
        base = t.build([0] * len(sb))[0]
        for i in node["own"]:
            loc = [0] * len(sb)
            loc[sb.index(i)] = 1
            u = t.build(loc)[0]
            if min(u.ticks) % (u.T // 2) != min(base.ticks) % (base.T // 2):
                local.append(i)
    r["local_time_bits"] = sorted(local)
    r["and_terms_with_local_time_bit"] = sum(any(i in local for i in m["bits"]) for m in r["and_terms"])
    # S6
    sh = shapers(X, nb)
    shf = shapers(Xf, len(f.written))
    r["shapers_nested"] = len(sh)
    r["shapers_flat"] = len(shf)
    r["shaper_examples"] = [dict(order=p, ticks=[str(x) for x in t]) for p, t in sh[:4]]
    tables = dict(seed=entry["seed"], k=entry["k"],
                  nested=[[list(row["b"]), str(row["X"]), list(row["s"])] for row in rows],
                  flat=[[list(row["b"]), str(row["X"]), list(row["s"])] for row in fr])
    return r, tables


def summarise(R):
    def block(rs):
        c = Counter()
        c["trees"] = len(rs)
        c["leaves"] = sum(r["n_leaves"] for r in rs)
        c["bits"] = sum(r["bits"] for r in rs)
        c["bits_equal_leaves_minus_1_and_flat"] = sum(r["bits"] == r["n_leaves"] - 1 == r["flat_bits"] for r in rs)
        c["L_equal_flat"] = sum(r["L_equal_flat"] for r in rs)
        c["carrier_vector_fixed_and_top_v2"] = sum(r["carrier_vector_fixed"] and r["carrier_vector_is_top_v2"] for r in rs)
        c["full_and_same_config_set"] = sum(r["configs_nested"] == 2 ** r["bits"] and r["same_config_set"] for r in rs)
        c["crt_checked"] = sum("crt_check" in r for r in rs)
        c["crt_ok"] = sum(r.get("crt_check", False) for r in rs)
        c["locality_clean"] = sum(not r["locality_leaks"] for r in rs)
        c["flat_linear"] = sum(r["flat_degree"] <= 1 for r in rs)
        c["degree_1"] = sum(r["degree"] <= 1 for r in rs)
        c["degree_2"] = sum(r["degree"] == 2 for r in rs)
        c["degree_3_plus"] = sum(r["degree"] >= 3 for r in rs)
        c["trees_with_and"] = sum(r["degree"] >= 2 for r in rs)
        c["and_terms"] = sum(len(r["and_terms"]) for r in rs)
        c["and_terms_with_local_time_bit"] = sum(r["and_terms_with_local_time_bit"] for r in rs)
        c["root_time_bits_nested"] = sum(len(r["root_time_bits"]) for r in rs)
        c["root_time_bits_flat"] = sum(len(r["flat_time_bits"]) for r in rs)
        c["local_time_bits"] = sum(len(r["local_time_bits"]) for r in rs)
        c["more_time_bits"] = sum(len(r["root_time_bits"]) > len(r["flat_time_bits"]) for r in rs)
        c["fewer_time_bits"] = sum(len(r["root_time_bits"]) < len(r["flat_time_bits"]) for r in rs)
        c["distinct_ticks_nested"] = sum(r["distinct_ticks_nested"] for r in rs)
        c["distinct_ticks_flat"] = sum(r["distinct_ticks_flat"] for r in rs)
        c["trees_with_shaper_nested"] = sum(r["shapers_nested"] > 0 for r in rs)
        c["trees_with_shaper_flat"] = sum(r["shapers_flat"] > 0 for r in rs)
        where = Counter(t["where"] for r in rs for t in r["and_terms"])
        return dict(c) | {"and_terms_where": dict(where)}
    by_depth, by_seed = defaultdict(list), defaultdict(list)
    for r in R:
        by_depth[r["depth"]].append(r)
        by_seed[r["seed"]].append(r)
    return dict(all=block(R), by_depth={d: block(v) for d, v in sorted(by_depth.items())},
                by_seed={s: block(v) for s, v in sorted(by_seed.items())})


if __name__ == "__main__":
    t0 = time.time()
    nested.LABEL = "smaller"
    R = []
    with gzip.open(RESULTS / "E1_tables.jsonl.gz", "wt", encoding="utf-8") as tf:
        for e in sample_trees():
            r, tables = analyse(e)
            R.append(r)
            tf.write(json.dumps(tables) + "\n")
    (RESULTS / "E1_trees.jsonl").write_text("\n".join(json.dumps(r) for r in R) + "\n", encoding="utf-8")
    S = summarise(R)
    S["seconds"] = round(time.time() - t0, 1)
    (RESULTS / "E1_summary.json").write_text(json.dumps(S, indent=1), encoding="utf-8")
    print(json.dumps(S["all"], indent=1))
    print("by depth:", json.dumps({d: {k: v[k] for k in ("trees", "bits", "root_time_bits_nested", "root_time_bits_flat",
                                                         "trees_with_and", "trees_with_shaper_nested")}
                                   for d, v in S["by_depth"].items()}))
    print(S["seconds"], "s")
