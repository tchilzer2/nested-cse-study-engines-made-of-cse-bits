# TOY-2-A_OR_NOT_B: A_OR_NOT_B gadget

**Gate:** A_OR_NOT_B on 2 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'inner5_17_29_97_193_337', 'inner6_17_19_97_109_193_433'], 'inner6_17_29_113_193_257_337']` (a gate core U over the first
3 parts, coupled with the host part). Bit order: U's 2 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_29_97_193_337`, b = writes `inner6_17_19_97_109_193_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040

Period of the core L_core = 12,096; period of the gadget L = 48,384. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 11,148 and
D = 8,640, 4,032. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 1]; measured on the built gadget: [1, 1, 0, 1]
(identical).

| a | b | f (target flips) |
|---|---|---|
| 0 | 0 | 1 |
| 1 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | 20 of 20 trees keep the gate |

Cores in the search with this same function: 834.
