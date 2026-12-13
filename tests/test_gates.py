"""Tests for ncse/gates.py (Step 3, Stage 2: gate gadgets). Run with pytest, or: python tests/test_gates.py"""
import itertools
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments"))

from ncse.nested import parts  # noqa: E402
from ncse.carry import tick_law, wrap_fn  # noqa: E402
from ncse.gates import GATES2, gate_name, gadget_tree, host_ok, verify_gadget  # noqa: E402

P = parts()


def first_triple_with(table):
    for tri in itertools.permutations(P, 3):
        if tuple(wrap_fn(tick_law(list(tri)), [0, 1])) == table:
            return list(tri)
    raise LookupError(table)


def first_host(tri):
    from ncse.lab.core import v2
    import math
    L = math.lcm(*[p.T for p in tri])
    return next(p for p in P if p not in tri and host_ok(L, p))


def test_gate_names():
    assert GATES2["AND"] == (0, 0, 0, 1) and GATES2["OR"] == (0, 1, 1, 1) and GATES2["XOR"] == (0, 1, 1, 0)
    assert gate_name((1, 1, 1, 0)) == "NAND" and gate_name((0, 1, 0, 0)) == "A_AND_NOT_B"


def test_and_gadget_is_toffoli():
    """A little CSE whose wrap function is AND, under a host part: (a, b, w) -> (a, b, w XOR ab), up to constants."""
    tri = first_triple_with(GATES2["AND"])
    v = verify_gadget(gadget_tree(tri, first_host(tri)))
    assert v["ok"], v
    assert v["gate"] in ("AND", "NAND")  # a constant complement is a relabelling of the target
    assert v["reversible"] and v["controls_identity"] and v["other_rows_affine"]


def test_linear_wrap_gives_no_gate():
    """Control: a little CSE whose wrap function is constant gives an affine (gate-free) gadget."""
    tri = first_triple_with((0, 0, 0, 0))
    v = verify_gadget(gadget_tree(tri, first_host(tri)))
    assert v["ok"] and v["gate"] in ("ZERO", "ONE")


def test_wrong_host_absorbs_gate():
    """A host whose period has a smaller power of 2 than the core: the wrap is absorbed by the free bit (no gate)."""
    import math
    from ncse.lab.core import v2
    tri = first_triple_with(GATES2["AND"])
    L = math.lcm(*[p.T for p in tri])
    low = [p for p in P if p not in tri and v2(p.T) < v2(L)]
    assert low
    v = verify_gadget(gadget_tree(tri, low[0]))
    assert v["gate"] in ("ZERO", "ONE") and not v["matches_prediction"]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("pass", name)
