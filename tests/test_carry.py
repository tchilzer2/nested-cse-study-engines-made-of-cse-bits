"""Tests for ncse/carry.py (Step 3: the canonical engine and the wrap decomposition).

Run with pytest, or plainly: python tests/test_carry.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments"))

from ncse import nested  # noqa: E402
from ncse.nested import Tree, leaf_view, parts, tree_from_spec  # noqa: E402
from common import all_bits, anf, canon, degree, exact_ticks, nested_rows, v2  # noqa: E402
from ncse.carry import canonical_build, predicted_config, wraps  # noqa: E402

P = {p.name: p for p in parts()}
HAND = [[P["inner_7_97_17"], P["triple_17_19_97"]], [P["quad_17_19_97_193"], P["inner5_17_19_109_433_1297"]]]


def small_trees(k=6, max_bits=6):
    """The first k Report 1 trees with at most max_bits bits (development set), plus the hand tree."""
    out = [Tree(HAND)]
    for line in (ROOT / "results" / "E1_trees.jsonl").read_text().splitlines():
        r = json.loads(line)
        t = tree_from_spec(r["spec"], P)
        if t.n_bits() <= max_bits and t.depth() >= 2:
            out.append(t)
        if len(out) > k:
            break
    return out + and_trees()


AND_TREES = [(11, 21), (13, 20), (13, 59)]  # Report 1 trees with AND terms and at most 5 bits (development set)


def and_trees():
    out = []
    for line in (ROOT / "results" / "E1_trees.jsonl").read_text().splitlines():
        r = json.loads(line)
        if (r["seed"], r["k"]) in AND_TREES:
            assert r["degree"] >= 2
            out.append(tree_from_spec(r["spec"], P))
    return out


def config_rows(tree, builder):
    """Leaf states at the root's first tick, the root carrier vector, for every bit pattern."""
    leaves = tree.leaves()
    rows = {}
    for b in all_bits(tree.n_bits()):
        root, lo = builder(tree, b)
        X = root.ticks[0]
        s0 = leaf_view(leaves, lo, X)
        s1 = leaf_view(leaves, lo, X + root.T // 2)
        rows[b] = (tuple(s0), tuple(a ^ c for a, c in zip(s0, s1)))
    return rows


def test_canonical_two_state():
    for tree in small_trees():
        for b in all_bits(tree.n_bits()):
            root, _ = canonical_build(tree, b)
            assert len(root.ticks) == 2 and root.ticks[1] - root.ticks[0] == root.T // 2
            if root.T <= 10 ** 6:
                assert exact_ticks(root.planes)[0] == sorted(root.ticks)


def test_canonical_affine():
    """Every leaf state relative to the first carrier is XOR-linear (affine) in the bits."""
    for tree in small_trees():
        nb = tree.n_bits()
        rows = config_rows(tree, canonical_build)
        c = next(iter(rows.values()))[1]
        c0 = c.index(1)
        order = list(all_bits(nb))
        rel = [tuple(a ^ (s[c0] & ci) for a, ci in zip(s, c)) for s, _ in (rows[b] for b in order)]
        for j in range(len(c)):
            assert degree(anf([r[j] for r in rel], nb)) <= 1, (tree.spec(), j)


def test_decomposition():
    """Engine configuration = canonical configuration XOR the wrap flips, up to the root free bit."""
    nested.LABEL = "smaller"
    for tree in small_trees():
        eng = config_rows(tree, lambda t, b: t.build(b))
        for b, (s, c) in eng.items():
            assert canon(predicted_config(tree, b), c) == canon(s, c), (tree.spec(), b)


def test_wraps_needed_for_and_trees():
    """Sensitivity: on trees with AND terms, the canonical map alone (all wraps 0) gets some patterns wrong."""
    nested.LABEL = "smaller"
    for tree in and_trees():
        eng = config_rows(tree, lambda t, b: t.build(b))
        assert any(canon(predicted_config(tree, b, []), c) != canon(s, c) for b, (s, c) in eng.items())


def test_flat_wraps_constant():
    """In a depth-1 tree (the flat CSE) the wrap flips never depend on the bits (so no AND can appear)."""
    leaves = [P["inner_7_97_17"], P["triple_17_19_97"], P["quad_17_19_97_193"], P["inner5_17_19_109_433_1297"]]
    tree = Tree(list(leaves))
    seen = {tuple(w["flip"] for w in wraps(tree, b)) for b in all_bits(tree.n_bits())}
    assert len(seen) == 1


def random_cses(n=20, seed=5):
    import random
    rng = random.Random(seed)
    cat = list(P.values())
    return [rng.sample(cat, rng.choice([3, 4])) for _ in range(n)]


def test_tick_law_matches_build():
    """Anchor tick of the real (smaller-tick) little CSE = tau0 + sum w_i D_i (mod L), D_i from data sheets."""
    from ncse.carry import anchor_tick, tick_law
    from ncse.nested import flatten_cse
    for units in random_cses():
        law = tick_law(units)
        nb = len(units) - 1
        for w in all_bits(nb):
            f = flatten_cse("u", units, w)
            offs = CSE_offsets(units, w)
            t = anchor_tick(f.ticks, f.T, units, offs)
            assert t == (law["tau0"] + sum(x * d for x, d in zip(w, law["D"]))) % law["L"], (units, w)


def test_wrap_fn_is_label_disagreement():
    """wrap_fn = [anchor tick >= L/2] = the little CSE's label (smaller tick) is not its anchor tick."""
    from ncse.carry import anchor_tick, tick_law, wrap_fn
    from ncse.nested import flatten_cse
    for units in random_cses(seed=6):
        law = tick_law(units)
        nb = len(units) - 1
        tt = wrap_fn(law, list(range(nb)))
        for k, w in enumerate(all_bits(nb)):
            f = flatten_cse("u", units, w)
            beta = int(f.ticks[0] != anchor_tick(f.ticks, f.T, units, CSE_offsets(units, w)))
            assert tt[k] == beta


def CSE_offsets(units, w):
    from ncse.lab.cse import CSE
    return CSE(units).offsets(w)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("pass", name)
