"""Tests for the nested engine. Run with pytest, or plainly: python tests/test_nested.py"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments"))

from ncse import nested  # noqa: E402
from ncse.nested import CSE, Tree, leaf_view, parts  # noqa: E402
from ncse.lab.core import hit_indicator  # noqa: E402
from ncse.lab.engine import Construct  # noqa: E402
from common import all_bits, canon, node_info, lcm_all, v2  # noqa: E402

P = {p.name: p for p in parts()}
HAND = [[P["inner_7_97_17"], P["triple_17_19_97"]], [P["quad_17_19_97_193"], P["inner5_17_19_109_433_1297"]]]


def brute_ticks(planes, L):
    """Every t in [0, L) at which all planes Hit: full enumeration, no CRT."""
    t = np.arange(L)
    ok = np.ones(L, bool)
    for p, d in planes:
        h = hit_indicator(p, 10, 3, 1, d)
        ok &= h[t % len(h)]
    return [int(x) for x in np.nonzero(ok)[0]]


def test_catalog_size():
    assert len(P) == 51 and all(p.N == 2 for p in P.values())


def test_hand_tree_brute_force():
    nested.LABEL = "smaller"
    tree = Tree(HAND)
    assert tree.n_bits() == 3 == len(tree.leaves()) - 1
    for b in all_bits(3):
        root, _ = tree.build(b)
        assert root.T == 5184
        assert brute_ticks(root.planes, root.T) == sorted(root.ticks)


def test_depth_one_equals_flat_cse():
    nested.LABEL = "smaller"
    leaves = [P["inner_7_97_17"], P["triple_17_19_97"], P["quad_17_19_97_193"]]
    tree, f = Tree(list(leaves)), CSE(leaves)
    for b in all_bits(2):
        root, lo = tree.build(b)
        assert lo == f.offsets(b)
        assert sorted(root.ticks) == sorted(f.predict(b, 0)["ticks"])


def test_depth_one_matches_built_construct():
    leaves = [P["inner_7_97_17"], P["triple_17_19_97"], P["quad_17_19_97_193"]]
    tree = Tree(list(leaves))
    for b in all_bits(2):
        root, lo = tree.build(b)
        c = Construct(leaves, b, "direct")
        assert c.N == 2 and sorted(c.ticks) == sorted(root.ticks) and list(c.offsets) == lo


def test_conservation_and_same_configurations():
    nested.LABEL = "smaller"
    tree = Tree(HAND)
    leaves = tree.leaves()
    f = CSE(leaves)
    cn, cf = set(), set()
    for b in all_bits(3):
        root, lo = tree.build(b)
        X = root.ticks[0]
        s = leaf_view(leaves, lo, X)
        c = [x ^ y for x, y in zip(s, leaf_view(leaves, lo, X + root.T // 2))]
        cn.add(canon(s, c))
        offs = f.offsets(b)
        Y = f.predict(b, 0)["ticks"][0]
        cf.add(canon(leaf_view(leaves, offs, Y), c))
    assert len(cn) == 8 and cn == cf


def test_locality_hand_tree():
    nested.LABEL = "smaller"
    tree = Tree(HAND)
    leaves = tree.leaves()
    states = {}
    for b in all_bits(3):
        root, lo = tree.build(b)
        states[b] = leaf_view(leaves, lo, root.ticks[0])
    for node in node_info(tree):
        idx = node["leaves"]
        cu = [int(v2(leaves[i].T) == v2(lcm_all([leaves[j].T for j in idx]))) for i in idx]
        R = {b: canon([s[i] for i in idx], cu) for b, s in states.items()}
        for i in range(3):
            if i not in node["sub"]:
                assert all(R[b] == R[tuple(x ^ (j == i) for j, x in enumerate(b))] for b in R)


def test_first_unit_rule_hand_tree_brute_force():
    nested.LABEL = "first-unit"
    try:
        tree = Tree(HAND)
        for b in all_bits(3):
            root, _ = tree.build(b)
            assert brute_ticks(root.planes, root.T) == sorted(root.ticks)
    finally:
        nested.LABEL = "smaller"


def test_bad_label_raises():
    nested.LABEL = "nonsense"
    try:
        Tree(HAND).build((0, 0, 0))
        raise AssertionError("expected ValueError")
    except ValueError:
        pass
    finally:
        nested.LABEL = "smaller"


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print("pass", t.__name__)
    print(len(tests), "tests passed")
