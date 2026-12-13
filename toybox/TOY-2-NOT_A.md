# TOY-2-NOT_A: NOT_A gadget

**Gate:** NOT_A on 2 control bits, in reversible form:
target = w XOR f(controls). ANF degree 1. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner5_17_19_61_97_181', 'pair_7_19'], 'inner_7_97_17']` (a gate core U over the first
3 parts, coupled with the host part). Bit order: U's 2 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_61_97_181`, b = writes `pair_7_19`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `pair_7_19`: period 18, planes 7@0, 19@1
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 1,440; period of the gadget L = 1,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 1,248 and
D = 576, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 0]; measured on the built gadget: [1, 0, 1, 0]
(identical).

| a | b | f (target flips) |
|---|---|---|
| 0 | 0 | 1 |
| 1 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (none exists) | n/a |
| Inside bigger trees (composition) | 20 of 20 trees keep the gate |

Cores in the search with this same function: 10,581.
