# TOY-3-PARITY3: PARITY3 gadget

**Gate:** PARITY3 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 1. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner5_17_19_109_433_1297', 'inner6_17_19_97_181_433_541', 'inner6_19_29_97_113_379_433'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner6_17_19_97_181_433_541`, c = writes `inner6_19_29_97_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner6_19_29_97_113_379_433`: period 6,048, planes 19@0, 29@0, 97@0, 113@52040, 379@0, 433@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 30,240, 36,288, 38,880. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 0, 1, 0, 0, 1]; measured on the built gadget: [0, 1, 1, 0, 1, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (none exists) | n/a |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 8.
