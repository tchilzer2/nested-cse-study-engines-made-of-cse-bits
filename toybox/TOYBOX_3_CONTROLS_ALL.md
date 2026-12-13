# Three-control gadgets without a common name (all in one file)

Each section is one gadget's data sheet; functions are named f + truth table (index k = a + 2b + 4c).

# TOY-3-f00001011: f00001011 gadget

**Gate:** f00001011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_181_433_541', 'quad_17_19_97_193', 'inner6_17_19_29_113_379_433', 'inner5_17_19_109_433_1297'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_97_181_433_541`, b = writes `inner6_17_19_29_113_379_433`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 36,288, 155,520, 120,960. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 0, 1, 0, 1, 1]; measured on the built gadget: [0, 0, 0, 0, 1, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f00001101: f00001101 gadget

**Gate:** f00001101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_181_433_541', 'inner6_19_29_109_113_337_379', 'inner5_17_19_97_109_1297', 'quad_17_19_97_193'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_97_181_433_541`, b = writes `inner6_19_29_109_113_337_379`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner6_19_29_109_113_337_379`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 379@0
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 36,288, 155,520, 60,480. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 0, 1, 1, 0, 1]; measured on the built gadget: [0, 0, 0, 0, 1, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f00010000: f00010000 gadget

**Gate:** f00010000 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_61_97_109_1621', '7core', '23shared_7', 'inner6_17_29_113_193_257_337'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_61_97_109_1621`, b = writes `7core`, c = writes `23shared_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_61_97_109_1621`: period 12,960, planes 17@0, 19@0, 61@0, 97@0, 109@0, 1621@1835
* `7core`: period 846,720, planes 7@0, 19@0, 109@0, 17@0, 29@0, 61@0, 97@0, 379@0, 3137@0, 7057@0, 1153@0
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 55,883,520; period of the gadget L = 55,883,520. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 6,032,177 and
D = 18,627,840, 7,983,360, 50,803,200. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 1, 0, 0, 0, 0]; measured on the built gadget: [0, 0, 0, 1, 0, 0, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f00010101: f00010101 gadget

**Gate:** f00010101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_109_193_433', 'inner6_17_19_109_181_433_541', 'inner5_17_19_97_109_1297', '23shared_7'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_109_181_433_541`, b = writes `inner5_17_19_97_109_1297`, c = writes `23shared_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 1,995,840; period of the gadget L = 1,995,840. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 933,281 and
D = 1,197,504, 1,330,560, 1,840,320. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 1, 0, 1, 0, 1]; measured on the built gadget: [0, 0, 0, 1, 0, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f00010110: f00010110 gadget

**Gate:** f00010110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner5_17_19_109_433_1297', '7core_7', 'inner6_17_19_109_181_433_541'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `7core_7`, c = writes `inner6_17_19_109_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 4,416 and
D = 30,240, 38,880, 18,144. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 1, 0, 1, 1, 0]; measured on the built gadget: [0, 0, 0, 1, 0, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 6.

---

# TOY-3-f00011010: f00011010 gadget

**Gate:** f00011010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_109_433_1297', 'inner6_17_19_109_181_433_541', 'inner6_17_19_29_113_379_433', 'inner_7_97_17'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner6_17_19_109_181_433_541`, c = writes `inner6_17_19_29_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 1,241 and
D = 30,240, 18,144, 64,800. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 1, 1, 0, 1, 0]; measured on the built gadget: [0, 0, 0, 1, 1, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 1, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f00011100: f00011100 gadget

**Gate:** f00011100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_29_113_193_257_337', 'inner6_19_29_109_337_379_1297', 'inner5_17_19_61_97_181', '23shared_7'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_109_337_379_1297`, b = writes `inner5_17_19_61_97_181`, c = writes `23shared_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `inner6_19_29_109_337_379_1297`: period 9,072, planes 19@0, 29@0, 109@0, 337@52040, 379@0, 1297@52040
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 7,983,360; period of the gadget L = 7,983,360. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 3,324,833 and
D = 6,209,280, 4,790,016, 2,903,040. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 1, 1, 1, 0, 0]; measured on the built gadget: [0, 0, 0, 1, 1, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 5.

---

# TOY-3-f00100011: f00100011 gadget

**Gate:** f00100011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_181_433_541', 'inner5_17_19_109_433_1297', 'quad_17_19_97_193', 'inner6_19_29_109_113_379_433'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_97_181_433_541`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner6_19_29_109_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_19_29_109_113_379_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 379@0, 433@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 36,288, 120,960, 155,520. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 0, 0, 0, 1, 1]; measured on the built gadget: [0, 0, 1, 0, 0, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f00100101: f00100101 gadget

**Gate:** f00100101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_97_109_1297', 'inner6_29_97_113_337_379_433', 'inner5_17_19_61_97_181', 'inner6_17_19_97_109_193_433'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_29_97_113_337_379_433`, c = writes `inner5_17_19_61_97_181`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_29_97_113_337_379_433`: period 6,048, planes 29@0, 97@0, 113@52040, 337@52040, 379@0, 433@52040
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 13,553 and
D = 60,480, 129,600, 72,576. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 0, 0, 1, 0, 1]; measured on the built gadget: [0, 0, 1, 0, 0, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f00100110: f00100110 gadget

**Gate:** f00100110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['23shared_7', 'inner5_17_19_97_109_1297', 'inner6_17_29_113_193_257_337', 'inner6_19_29_109_181_379_541'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `23shared_7`, b = writes `inner5_17_19_97_109_1297`, c = writes `inner6_19_29_109_181_379_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `inner6_19_29_109_181_379_541`: period 3,780, planes 19@0, 29@0, 109@0, 181@1835, 379@0, 541@52040
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 7,983,360; period of the gadget L = 7,983,360. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 534,313 and
D = 2,903,040, 5,322,240, 1,596,672. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 0, 0, 1, 1, 0]; measured on the built gadget: [0, 0, 1, 0, 0, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f00101001: f00101001 gadget

**Gate:** f00101001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_29_113_379_433', 'inner_7_97_17', 'inner6_17_19_97_181_433_541', 'inner5_17_19_109_433_1297'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_29_113_379_433`, b = writes `inner6_17_19_97_181_433_541`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 64,800, 36,288, 30,240. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 0, 1, 0, 0, 1]; measured on the built gadget: [0, 0, 1, 0, 1, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 7.

---

# TOY-3-f00101100: f00101100 gadget

**Gate:** f00101100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_61_97_181_433_541', 'inner6_29_97_113_337_379_433', 'inner5_17_19_97_109_1297', 'quad_17_19_97_193'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_61_97_181_433_541`, b = writes `inner6_29_97_113_337_379_433`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner6_29_97_113_337_379_433`: period 6,048, planes 29@0, 97@0, 113@52040, 337@52040, 379@0, 433@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 36,288, 129,600, 60,480. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 0, 1, 1, 0, 0]; measured on the built gadget: [0, 0, 1, 0, 1, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f00101111: f00101111 gadget

**Gate:** f00101111 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_109_433_1297', '23shared_7', '7core', 'inner6_17_29_113_193_257_337'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `23shared_7`, c = writes `7core`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `7core`: period 846,720, planes 7@0, 19@0, 109@0, 17@0, 29@0, 61@0, 97@0, 379@0, 3137@0, 7057@0, 1153@0
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 55,883,520; period of the gadget L = 55,883,520. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 1,376,945 and
D = 18,627,840, 50,803,200, 35,126,784. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 0, 1, 1, 1, 1]; measured on the built gadget: [0, 0, 1, 0, 1, 1, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f00110001: f00110001 gadget

**Gate:** f00110001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_181_433_541', 'quad_17_19_97_193', 'inner5_17_19_97_109_1297', 'inner6_17_19_29_113_379_433'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_97_181_433_541`, b = writes `inner5_17_19_97_109_1297`, c = writes `inner6_17_19_29_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 36,288, 60,480, 155,520. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 1, 0, 0, 0, 1]; measured on the built gadget: [0, 0, 1, 1, 0, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f00110100: f00110100 gadget

**Gate:** f00110100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_109_181_433_541', 'inner6_19_29_109_113_337_433', 'inner5_17_19_109_433_1297', 'inner_7_97_17'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_109_181_433_541`, b = writes `inner6_19_29_109_113_337_433`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner6_19_29_109_113_337_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 5,777 and
D = 18,144, 64,800, 30,240. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 1, 0, 1, 0, 0]; measured on the built gadget: [0, 0, 1, 1, 0, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 1, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f00111000: f00111000 gadget

**Gate:** f00111000 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_61_109_181_433', 'inner_7_97_17', 'inner6_29_97_113_337_379_433', 'inner5_17_19_97_109_1297'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_61_109_181_433`, b = writes `inner6_29_97_113_337_379_433`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_29_97_113_337_379_433`: period 6,048, planes 29@0, 97@0, 113@52040, 337@52040, 379@0, 433@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 13,337 and
D = 18,144, 38,880, 60,480. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 1, 1, 0, 0, 0]; measured on the built gadget: [0, 0, 1, 1, 1, 0, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 11.

---

# TOY-3-f00111011: f00111011 gadget

**Gate:** f00111011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_109_193_433', 'inner6_17_61_97_181_433_541', 'inner5_17_19_109_433_1297', 'inner6_17_19_29_113_379_433'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_61_97_181_433_541`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner6_17_19_29_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 22,625 and
D = 36,288, 120,960, 155,520. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 1, 1, 0, 1, 1]; measured on the built gadget: [0, 0, 1, 1, 1, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f00111110: f00111110 gadget

**Gate:** f00111110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'inner6_19_29_109_113_379_433', 'inner6_17_19_61_109_181_433', 'inner5_17_19_109_433_1297'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_109_113_379_433`, b = writes `inner6_17_19_61_109_181_433`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_19_29_109_113_379_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 379@0, 433@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 49,740 and
D = 155,520, 108,864, 120,960. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 1, 1, 1, 1, 0]; measured on the built gadget: [0, 0, 1, 1, 1, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f01000011: f01000011 gadget

**Gate:** f01000011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_19_29_109_113_379_433', 'inner5_17_19_97_109_1297', 'quad_17_19_97_193', 'inner6_17_19_97_181_433_541'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_109_113_379_433`, b = writes `inner5_17_19_97_109_1297`, c = writes `inner6_17_19_97_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_19_29_109_113_379_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 379@0, 433@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 22,625 and
D = 155,520, 60,480, 36,288. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 0, 0, 0, 1, 1]; measured on the built gadget: [0, 1, 0, 0, 0, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f01000110: f01000110 gadget

**Gate:** f01000110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner6_17_19_29_113_379_433', 'inner5_17_19_109_433_1297', 'inner6_17_19_109_181_433_541'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_29_113_379_433`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner6_17_19_109_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 4,416 and
D = 64,800, 30,240, 18,144. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 0, 0, 1, 1, 0]; measured on the built gadget: [0, 1, 0, 0, 0, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 5.

---

# TOY-3-f01001001: f01001001 gadget

**Gate:** f01001001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner6_17_19_97_181_433_541', 'inner6_19_29_109_113_379_433', 'inner5_17_19_109_433_1297'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_97_181_433_541`, b = writes `inner6_19_29_109_113_379_433`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner6_19_29_109_113_379_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 379@0, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 36,288, 64,800, 30,240. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 0, 1, 0, 0, 1]; measured on the built gadget: [0, 1, 0, 0, 1, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 12.

---

# TOY-3-f01001010: f01001010 gadget

**Gate:** f01001010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_97_109_1297', 'inner6_17_19_97_109_193_433', 'inner6_19_29_109_113_337_433', 'inner6_17_19_61_109_181_433'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_19_29_109_113_337_433`, c = writes `inner6_17_19_61_109_181_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_19_29_109_113_337_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 433@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 49,841 and
D = 60,480, 155,520, 108,864. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 0, 1, 0, 1, 0]; measured on the built gadget: [0, 1, 0, 0, 1, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 5.

---

# TOY-3-f01010001: f01010001 gadget

**Gate:** f01010001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_97_109_1297', 'inner6_17_61_97_181_433_541', 'quad_17_19_97_193', 'inner6_19_29_109_113_337_379'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_17_61_97_181_433_541`, c = writes `inner6_19_29_109_113_337_379`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_19_29_109_113_337_379`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 379@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 60,480, 36,288, 155,520. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 1, 0, 0, 0, 1]; measured on the built gadget: [0, 1, 0, 1, 0, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f01010010: f01010010 gadget

**Gate:** f01010010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner6_19_29_109_113_337_379', 'inner6_17_19_61_109_181_433', 'inner5_17_19_109_433_1297'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_109_113_337_379`, b = writes `inner6_17_19_61_109_181_433`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner6_19_29_109_113_337_379`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 379@0
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 4,416 and
D = 64,800, 18,144, 30,240. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 1, 0, 0, 1, 0]; measured on the built gadget: [0, 1, 0, 1, 0, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f01011000: f01011000 gadget

**Gate:** f01011000 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_97_109_1297', 'inner6_17_61_97_181_433_541', 'quad_17_19_97_193', '7core_7'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_17_61_97_181_433_541`, c = writes `7core_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 60,480, 36,288, 129,600. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 1, 1, 0, 0, 0]; measured on the built gadget: [0, 1, 0, 1, 1, 0, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f01011101: f01011101 gadget

**Gate:** f01011101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_109_433_1297', 'inner6_17_19_97_109_193_433', 'inner6_17_61_97_181_433_541', 'inner6_17_19_29_113_379_433'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner6_17_61_97_181_433_541`, c = writes `inner6_17_19_29_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 22,625 and
D = 120,960, 36,288, 155,520. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 1, 1, 1, 0, 1]; measured on the built gadget: [0, 1, 0, 1, 1, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f01011110: f01011110 gadget

**Gate:** f01011110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_109_181_433_541', 'inner6_17_19_97_109_193_433', 'inner6_19_29_109_113_337_433', 'inner5_17_19_109_433_1297'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_109_181_433_541`, b = writes `inner6_19_29_109_113_337_433`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_19_29_109_113_337_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 58,697 and
D = 108,864, 155,520, 120,960. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 1, 1, 1, 1, 0]; measured on the built gadget: [0, 1, 0, 1, 1, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f01100001: f01100001 gadget

**Gate:** f01100001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner6_29_97_113_337_379_433', 'inner6_17_61_97_181_433_541', 'inner5_17_19_97_109_1297'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_29_97_113_337_379_433`, b = writes `inner6_17_61_97_181_433_541`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner6_29_97_113_337_379_433`: period 6,048, planes 29@0, 97@0, 113@52040, 337@52040, 379@0, 433@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,488 and
D = 38,880, 36,288, 60,480. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 0, 0, 0, 0, 1]; measured on the built gadget: [0, 1, 1, 0, 0, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 10.

---

# TOY-3-f01100010: f01100010 gadget

**Gate:** f01100010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['23shared_7', 'inner6_17_29_113_193_257_337', 'inner5_17_19_97_109_1297', 'inner6_17_19_97_181_433_541'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `23shared_7`, b = writes `inner5_17_19_97_109_1297`, c = writes `inner6_17_19_97_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 7,983,360; period of the gadget L = 7,983,360. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 2,130,985 and
D = 2,903,040, 5,322,240, 6,386,688. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 0, 0, 0, 1, 0]; measured on the built gadget: [0, 1, 1, 0, 0, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f01100100: f01100100 gadget

**Gate:** f01100100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_109_193_433', 'inner5_17_19_97_109_1297', 'inner6_29_97_113_337_379_433', 'inner6_17_61_97_181_433_541'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_29_97_113_337_379_433`, c = writes `inner6_17_61_97_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_29_97_113_337_379_433`: period 6,048, planes 29@0, 97@0, 113@52040, 337@52040, 379@0, 433@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,265 and
D = 60,480, 129,600, 36,288. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 0, 0, 1, 0, 0]; measured on the built gadget: [0, 1, 1, 0, 0, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f01100111: f01100111 gadget

**Gate:** f01100111 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner6_19_29_109_113_337_379', 'inner5_17_19_97_109_1297', 'inner6_17_19_61_109_181_433'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_109_113_337_379`, b = writes `inner5_17_19_97_109_1297`, c = writes `inner6_17_19_61_109_181_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner6_19_29_109_113_337_379`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 379@0
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 4,416 and
D = 64,800, 60,480, 18,144. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 0, 0, 1, 1, 1]; measured on the built gadget: [0, 1, 1, 0, 0, 1, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f01101000: f01101000 gadget

**Gate:** f01101000 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner5_17_19_109_433_1297', 'inner6_17_19_61_109_181_433', 'inner6_19_29_97_109_113_433'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner6_17_19_61_109_181_433`, c = writes `inner6_19_29_97_109_113_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner6_19_29_97_109_113_433`: period 6,048, planes 19@0, 29@0, 97@0, 109@0, 113@52040, 433@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 43,296 and
D = 30,240, 18,144, 38,880. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 0, 1, 0, 0, 0]; measured on the built gadget: [0, 1, 1, 0, 1, 0, 0, 0]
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
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 10.

---

# TOY-3-f01101011: f01101011 gadget

**Gate:** f01101011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'inner5_17_19_97_109_1297', 'inner6_17_19_61_109_181_433', '7core_7'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_17_19_61_109_181_433`, c = writes `7core_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 49,740 and
D = 60,480, 108,864, 129,600. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 0, 1, 0, 1, 1]; measured on the built gadget: [0, 1, 1, 0, 1, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 9.

---

# TOY-3-f01101101: f01101101 gadget

**Gate:** f01101101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['7core_7', 'inner5_17_19_61_97_181', 'inner5_17_19_109_433_1297', 'quad_17_19_97_193'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `7core_7`, b = writes `inner5_17_19_61_97_181`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 129,600, 72,576, 120,960. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 0, 1, 1, 0, 1]; measured on the built gadget: [0, 1, 1, 0, 1, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f01101110: f01101110 gadget

**Gate:** f01101110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'inner5_17_19_97_109_1297', 'inner6_17_19_61_109_181_433', '23shared_7'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_17_19_61_109_181_433`, c = writes `23shared_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 1,995,840; period of the gadget L = 1,995,840. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 23,820 and
D = 1,330,560, 1,197,504, 1,840,320. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 0, 1, 1, 1, 0]; measured on the built gadget: [0, 1, 1, 0, 1, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f01110011: f01110011 gadget

**Gate:** f01110011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_19_29_97_109_113_433', 'inner5_17_19_109_433_1297', 'quad_17_19_97_193', 'inner6_17_19_97_181_433_541'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_97_109_113_433`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner6_17_19_97_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_19_29_97_109_113_433`: period 6,048, planes 19@0, 29@0, 97@0, 109@0, 113@52040, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 22,625 and
D = 129,600, 120,960, 36,288. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 1, 0, 0, 1, 1]; measured on the built gadget: [0, 1, 1, 1, 0, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 1, b: 0, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 9.

---

# TOY-3-f01110101: f01110101 gadget

**Gate:** f01110101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_109_433_1297', 'inner6_19_29_97_109_113_433', 'quad_17_19_97_193', 'inner6_17_19_97_181_433_541'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner6_19_29_97_109_113_433`, c = writes `inner6_17_19_97_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_19_29_97_109_113_433`: period 6,048, planes 19@0, 29@0, 97@0, 109@0, 113@52040, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 22,625 and
D = 120,960, 129,600, 36,288. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 1, 0, 1, 0, 1]; measured on the built gadget: [0, 1, 1, 1, 0, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f01110110: f01110110 gadget

**Gate:** f01110110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_109_181_433_541', 'inner5_17_19_109_433_1297', 'inner6_17_19_97_109_193_433', 'inner6_17_19_29_113_379_433'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_109_181_433_541`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner6_17_19_29_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 58,697 and
D = 108,864, 120,960, 155,520. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 1, 0, 1, 1, 0]; measured on the built gadget: [0, 1, 1, 1, 0, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f01111001: f01111001 gadget

**Gate:** f01111001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_61_97_181', 'inner5_17_19_97_109_1297', 'inner6_19_29_97_109_113_433', 'quad_17_19_97_193'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_61_97_181`, b = writes `inner5_17_19_97_109_1297`, c = writes `inner6_19_29_97_109_113_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_19_29_97_109_113_433`: period 6,048, planes 19@0, 29@0, 97@0, 109@0, 113@52040, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 72,576, 60,480, 129,600. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 1, 1, 0, 0, 1]; measured on the built gadget: [0, 1, 1, 1, 1, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f01111010: f01111010 gadget

**Gate:** f01111010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_109_181_433_541', 'quad_17_19_97_193', 'inner6_19_29_109_113_337_379', 'inner5_17_19_109_433_1297'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_109_181_433_541`, b = writes `inner6_19_29_109_113_337_379`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_19_29_109_113_337_379`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 379@0
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 13,337 and
D = 108,864, 155,520, 120,960. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 1, 1, 0, 1, 0]; measured on the built gadget: [0, 1, 1, 1, 1, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f01111100: f01111100 gadget

**Gate:** f01111100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_109_193_433', 'inner6_19_29_109_337_379_1297', '23shared_7', 'inner5_17_19_61_97_181'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_109_337_379_1297`, b = writes `23shared_7`, c = writes `inner5_17_19_61_97_181`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_19_29_109_337_379_1297`: period 9,072, planes 19@0, 29@0, 109@0, 337@52040, 379@0, 1297@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 1,995,840; period of the gadget L = 1,995,840. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 421,793 and
D = 665,280, 907,200, 798,336. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 1, 1, 1, 0, 0]; measured on the built gadget: [0, 1, 1, 1, 1, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f10000011: f10000011 gadget

**Gate:** f10000011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_19_29_61_109_181_379', 'inner6_17_29_113_193_257_337', 'inner6_19_29_109_337_379_1297', '23shared_7'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_61_109_181_379`, b = writes `inner6_19_29_109_337_379_1297`, c = writes `23shared_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_19_29_61_109_181_379`: period 3,780, planes 19@0, 29@0, 61@0, 109@0, 181@1835, 379@0
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `inner6_19_29_109_337_379_1297`: period 9,072, planes 19@0, 29@0, 109@0, 337@52040, 379@0, 1297@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 7,983,360; period of the gadget L = 7,983,360. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 6,518,177 and
D = 1,596,672, 2,661,120, 2,903,040. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 0, 0, 0, 1, 1]; measured on the built gadget: [1, 0, 0, 0, 0, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 6.

---

# TOY-3-f10000101: f10000101 gadget

**Gate:** f10000101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_61_97_181', 'inner5_17_29_97_193_337', 'inner6_19_29_97_109_113_1297', '23shared_7'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_61_97_181`, b = writes `inner6_19_29_97_109_113_1297`, c = writes `23shared_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040
* `inner6_19_29_97_109_113_1297`: period 18,144, planes 19@0, 29@0, 97@0, 109@0, 113@52040, 1297@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 1,995,840; period of the gadget L = 1,995,840. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 1,618,577 and
D = 798,336, 443,520, 907,200. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 0, 0, 1, 0, 1]; measured on the built gadget: [1, 0, 0, 0, 0, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 8.

---

# TOY-3-f10000110: f10000110 gadget

**Gate:** f10000110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_97_109_1297', 'inner5_17_19_61_97_181', 'inner6_17_19_97_109_193_433', 'inner6_29_97_113_337_379_433'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner5_17_19_61_97_181`, c = writes `inner6_29_97_113_337_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_29_97_113_337_379_433`: period 6,048, planes 29@0, 97@0, 113@52040, 337@52040, 379@0, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 122,417 and
D = 60,480, 72,576, 129,600. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 0, 0, 1, 1, 0]; measured on the built gadget: [1, 0, 0, 0, 0, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 5.

---

# TOY-3-f10001001: f10001001 gadget

**Gate:** f10001001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_109_193_433', '23shared_7', 'inner5_17_19_61_97_181', 'inner6_19_29_113_379_433_1297'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `23shared_7`, b = writes `inner5_17_19_61_97_181`, c = writes `inner6_19_29_113_379_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner6_19_29_113_379_433_1297`: period 9,072, planes 19@0, 29@0, 113@52040, 379@0, 433@52040, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 1,995,840; period of the gadget L = 1,995,840. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 1,199,393 and
D = 907,200, 798,336, 665,280. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 0, 1, 0, 0, 1]; measured on the built gadget: [1, 0, 0, 0, 1, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f10001010: f10001010 gadget

**Gate:** f10001010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['7core', '23shared_7', 'inner6_19_29_109_337_433_1297', 'inner6_17_29_113_193_257_337'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `7core`, b = writes `23shared_7`, c = writes `inner6_19_29_109_337_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `7core`: period 846,720, planes 7@0, 19@0, 109@0, 17@0, 29@0, 61@0, 97@0, 379@0, 3137@0, 7057@0, 1153@0
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_19_29_109_337_433_1297`: period 9,072, planes 19@0, 29@0, 109@0, 337@52040, 433@52040, 1297@52040
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 55,883,520; period of the gadget L = 55,883,520. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 28,472,417 and
D = 35,126,784, 50,803,200, 18,627,840. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 0, 1, 0, 1, 0]; measured on the built gadget: [1, 0, 0, 0, 1, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 1, b: 0, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f10010001: f10010001 gadget

**Gate:** f10010001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner5_17_19_97_109_1297', 'inner6_19_29_109_113_337_379', 'inner5_17_19_61_97_181'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_19_29_109_113_337_379`, c = writes `inner5_17_19_61_97_181`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_19_29_109_113_337_379`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 379@0
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 49,632 and
D = 60,480, 64,800, 72,576. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 1, 0, 0, 0, 1]; measured on the built gadget: [1, 0, 0, 1, 0, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f10010010: f10010010 gadget

**Gate:** f10010010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_109_433_1297', 'triple_17_19_97', 'inner6_19_29_109_113_337_379', 'inner6_17_19_97_181_433_541'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner6_19_29_109_113_337_379`, c = writes `inner6_17_19_97_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner6_19_29_109_113_337_379`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 379@0
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 67,985 and
D = 30,240, 64,800, 36,288. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 1, 0, 0, 1, 0]; measured on the built gadget: [1, 0, 0, 1, 0, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 14.

---

# TOY-3-f10010100: f10010100 gadget

**Gate:** f10010100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner6_17_19_29_113_379_433', 'inner5_17_19_109_433_1297', 'inner6_17_19_97_181_433_541'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_29_113_379_433`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner6_17_19_97_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 67,985 and
D = 64,800, 30,240, 36,288. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 1, 0, 1, 0, 0]; measured on the built gadget: [1, 0, 0, 1, 0, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 11.

---

# TOY-3-f10010111: f10010111 gadget

**Gate:** f10010111 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_109_433_1297', 'inner6_19_29_97_113_379_433', 'inner6_17_19_97_109_193_433', 'inner6_17_19_61_109_181_433'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner6_19_29_97_113_379_433`, c = writes `inner6_17_19_61_109_181_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_19_29_97_113_379_433`: period 6,048, planes 19@0, 29@0, 97@0, 113@52040, 379@0, 433@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 95,201 and
D = 120,960, 129,600, 108,864. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 1, 0, 1, 1, 1]; measured on the built gadget: [1, 0, 0, 1, 0, 1, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 12.

---

# TOY-3-f10011000: f10011000 gadget

**Gate:** f10011000 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner5_17_19_97_109_1297', 'inner6_19_29_109_113_337_433', 'inner6_17_19_109_181_433_541'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_19_29_109_113_337_433`, c = writes `inner6_17_19_109_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_19_29_109_113_337_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 433@52040
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 49,841 and
D = 60,480, 64,800, 18,144. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 1, 1, 0, 0, 0]; measured on the built gadget: [1, 0, 0, 1, 1, 0, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f10011011: f10011011 gadget

**Gate:** f10011011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'inner6_17_19_109_181_433_541', 'inner5_17_19_97_109_1297', '7core_7'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_109_181_433_541`, b = writes `inner5_17_19_97_109_1297`, c = writes `7core_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 158,028 and
D = 108,864, 60,480, 129,600. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 1, 1, 0, 1, 1]; measured on the built gadget: [1, 0, 0, 1, 1, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f10011101: f10011101 gadget

**Gate:** f10011101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_97_109_1297', 'quad_17_19_97_193', 'inner6_17_19_109_181_433_541', 'inner6_19_29_109_113_337_433'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_17_19_109_181_433_541`, c = writes `inner6_19_29_109_113_337_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner6_19_29_109_113_337_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 433@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 140,561 and
D = 60,480, 108,864, 155,520. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 1, 1, 1, 0, 1]; measured on the built gadget: [1, 0, 0, 1, 1, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f10011110: f10011110 gadget

**Gate:** f10011110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner5_17_19_109_433_1297', 'inner6_17_19_97_181_433_541', 'inner6_17_19_29_113_379_433'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner6_17_19_97_181_433_541`, c = writes `inner6_17_19_29_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 76,992 and
D = 30,240, 36,288, 64,800. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 1, 1, 1, 1, 0]; measured on the built gadget: [1, 0, 0, 1, 1, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f10100001: f10100001 gadget

**Gate:** f10100001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_109_181_433_541', 'inner6_19_29_109_113_379_433', 'inner5_17_19_109_433_1297', 'quad_17_19_97_193'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_109_181_433_541`, b = writes `inner6_19_29_109_113_379_433`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner6_19_29_109_113_379_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 379@0, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 141,857 and
D = 108,864, 155,520, 120,960. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 0, 0, 0, 0, 1]; measured on the built gadget: [1, 0, 1, 0, 0, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 1, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f10100010: f10100010 gadget

**Gate:** f10100010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['7core', 'inner6_19_29_113_379_433_1297', '23shared_7', 'inner6_17_29_113_193_257_337'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `7core`, b = writes `inner6_19_29_113_379_433_1297`, c = writes `23shared_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `7core`: period 846,720, planes 7@0, 19@0, 109@0, 17@0, 29@0, 61@0, 97@0, 379@0, 3137@0, 7057@0, 1153@0
* `inner6_19_29_113_379_433_1297`: period 9,072, planes 19@0, 29@0, 113@52040, 379@0, 433@52040, 1297@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 55,883,520; period of the gadget L = 55,883,520. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 28,472,417 and
D = 35,126,784, 18,627,840, 50,803,200. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 0, 0, 0, 1, 0]; measured on the built gadget: [1, 0, 1, 0, 0, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 1, b: 0, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f10100100: f10100100 gadget

**Gate:** f10100100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner5_17_19_97_109_1297', 'inner6_17_19_109_181_433_541', 'inner6_17_19_29_113_379_433'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_17_19_109_181_433_541`, c = writes `inner6_17_19_29_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 49,632 and
D = 60,480, 18,144, 64,800. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 0, 0, 1, 0, 0]; measured on the built gadget: [1, 0, 1, 0, 0, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f10100111: f10100111 gadget

**Gate:** f10100111 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_97_109_1297', 'inner6_17_19_97_109_193_433', 'inner6_17_61_97_181_433_541', '7core_7'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_17_61_97_181_433_541`, c = writes `7core_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 122,417 and
D = 60,480, 36,288, 129,600. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 0, 0, 1, 1, 1]; measured on the built gadget: [1, 0, 1, 0, 0, 1, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f10101011: f10101011 gadget

**Gate:** f10101011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'inner6_17_19_97_109_193_433', 'inner5_17_29_97_193_337', 'inner5_17_19_61_97_181'], 'inner6_17_29_113_193_257_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_97_109_193_433`, b = writes `inner5_17_29_97_193_337`, c = writes `inner5_17_19_61_97_181`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040

Period of the core L_core = 60,480; period of the gadget L = 241,920. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 35,916 and
D = 40,320, 8,640, 12,096. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 0, 1, 0, 1, 1]; measured on the built gadget: [1, 0, 1, 0, 1, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f10101101: f10101101 gadget

**Gate:** f10101101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_29_113_379_433', 'inner6_17_19_61_109_181_433', 'inner5_17_19_109_433_1297', 'inner_7_97_17'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_29_113_379_433`, b = writes `inner6_17_19_61_109_181_433`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 49,841 and
D = 64,800, 18,144, 30,240. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 0, 1, 1, 0, 1]; measured on the built gadget: [1, 0, 1, 0, 1, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f10101110: f10101110 gadget

**Gate:** f10101110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'inner5_17_19_97_109_1297', 'inner6_17_19_97_181_433_541', 'inner6_17_19_29_113_379_433'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_17_19_97_181_433_541`, c = writes `inner6_17_19_29_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 122,316 and
D = 60,480, 36,288, 155,520. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 0, 1, 1, 1, 0]; measured on the built gadget: [1, 0, 1, 0, 1, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f10110101: f10110101 gadget

**Gate:** f10110101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_29_97_113_337_379_433', 'inner6_17_19_97_109_193_433', 'inner6_17_61_97_181_433_541', 'inner5_17_19_97_109_1297'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_29_97_113_337_379_433`, b = writes `inner6_17_61_97_181_433_541`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_29_97_113_337_379_433`: period 6,048, planes 29@0, 97@0, 113@52040, 337@52040, 379@0, 433@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 122,417 and
D = 129,600, 36,288, 60,480. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 1, 0, 1, 0, 1]; measured on the built gadget: [1, 0, 1, 1, 0, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f10110110: f10110110 gadget

**Gate:** f10110110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_109_193_433', 'inner6_17_19_61_109_181_433', 'inner5_17_19_97_109_1297', 'inner6_19_29_97_109_113_433'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_61_109_181_433`, b = writes `inner5_17_19_97_109_1297`, c = writes `inner6_19_29_97_109_113_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_19_29_97_109_113_433`: period 6,048, planes 19@0, 29@0, 97@0, 109@0, 113@52040, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 103,841 and
D = 108,864, 60,480, 129,600. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 1, 0, 1, 1, 0]; measured on the built gadget: [1, 0, 1, 1, 0, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 6.

---

# TOY-3-f10111001: f10111001 gadget

**Gate:** f10111001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_19_29_109_113_337_379', 'inner5_17_19_109_433_1297', 'triple_17_19_97', 'inner6_17_19_109_181_433_541'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_109_113_337_379`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner6_17_19_109_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_19_29_109_113_337_379`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 379@0
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 49,841 and
D = 64,800, 30,240, 18,144. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 1, 1, 0, 0, 1]; measured on the built gadget: [1, 0, 1, 1, 1, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 7.

---

# TOY-3-f10111010: f10111010 gadget

**Gate:** f10111010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'inner5_17_19_109_433_1297', 'inner6_17_19_97_181_433_541', 'inner6_17_19_29_113_379_433'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner6_17_19_97_181_433_541`, c = writes `inner6_17_19_29_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 122,316 and
D = 120,960, 36,288, 155,520. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 1, 1, 0, 1, 0]; measured on the built gadget: [1, 0, 1, 1, 1, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f10111100: f10111100 gadget

**Gate:** f10111100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_109_193_433', 'inner6_17_19_97_181_433_541', 'inner6_19_29_97_109_113_433', 'inner5_17_19_109_433_1297'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_97_181_433_541`, b = writes `inner6_19_29_97_109_113_433`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner6_19_29_97_109_113_433`: period 6,048, planes 19@0, 29@0, 97@0, 109@0, 113@52040, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 152,225 and
D = 36,288, 129,600, 120,960. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 1, 1, 1, 0, 0]; measured on the built gadget: [1, 0, 1, 1, 1, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f10111111: f10111111 gadget

**Gate:** f10111111 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['7core', 'inner6_17_29_113_193_257_337', '23shared_7', 'inner5_19_109_181_541_1621'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `7core`, b = writes `23shared_7`, c = writes `inner5_19_109_181_541_1621`), then V's own bit w (the target). Gate names refer to these write bits.

* `7core`: period 846,720, planes 7@0, 19@0, 109@0, 17@0, 29@0, 61@0, 97@0, 379@0, 3137@0, 7057@0, 1153@0
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner5_19_109_181_541_1621`: period 1,620, planes 19@0, 109@0, 181@1835, 541@52040, 1621@1835
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 55,883,520; period of the gadget L = 55,883,520. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 51,757,217 and
D = 7,983,360, 50,803,200, 37,255,680. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 1, 1, 1, 1, 1]; measured on the built gadget: [1, 0, 1, 1, 1, 1, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f11000010: f11000010 gadget

**Gate:** f11000010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_181_433_541', 'inner5_17_19_109_433_1297', 'inner6_17_19_97_109_193_433', 'inner5_17_29_97_193_337'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_97_181_433_541`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner5_17_29_97_193_337`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 96,497 and
D = 36,288, 120,960, 129,600. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 0, 0, 0, 1, 0]; measured on the built gadget: [1, 1, 0, 0, 0, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f11000100: f11000100 gadget

**Gate:** f11000100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_61_97_181', 'inner6_19_29_109_113_337_379', 'inner6_17_29_113_193_257_337', '23shared_7'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_61_97_181`, b = writes `inner6_19_29_109_113_337_379`, c = writes `23shared_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner6_19_29_109_113_337_379`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 379@0
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 2,661,120; period of the gadget L = 7,983,360. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 2,571,857 and
D = 2,128,896, 887,040, 241,920. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 0, 0, 1, 0, 0]; measured on the built gadget: [1, 1, 0, 0, 0, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f11000111: f11000111 gadget

**Gate:** f11000111 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner6_17_19_61_109_181_433', 'inner6_19_29_97_109_113_433', 'inner5_17_19_97_109_1297'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_61_109_181_433`, b = writes `inner6_19_29_97_109_113_433`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner6_19_29_97_109_113_433`: period 6,048, planes 19@0, 29@0, 97@0, 109@0, 113@52040, 433@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 58,673 and
D = 18,144, 38,880, 60,480. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 0, 0, 1, 1, 1]; measured on the built gadget: [1, 1, 0, 0, 0, 1, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f11001011: f11001011 gadget

**Gate:** f11001011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_61_97_181', 'quad_17_19_97_193', 'inner6_19_29_97_113_379_433', '23shared_7'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_61_97_181`, b = writes `inner6_19_29_97_113_379_433`, c = writes `23shared_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_19_29_97_113_379_433`: period 6,048, planes 19@0, 29@0, 97@0, 113@52040, 379@0, 433@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 665,280; period of the gadget L = 665,280. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 334,097 and
D = 133,056, 443,520, 241,920. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 0, 1, 0, 1, 1]; measured on the built gadget: [1, 1, 0, 0, 1, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f11001101: f11001101 gadget

**Gate:** f11001101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_29_113_193_257_337', '17core', '7core', '23core'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `17core`, b = writes `7core`, c = writes `23core`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `17core`: period 10,886,400, planes 17@0, 113@0, 337@0, 193@0, 2017@0, 257@0, 433@0, 541@0, 1297@0, 487@0, 4051@0
* `7core`: period 846,720, planes 7@0, 19@0, 109@0, 17@0, 29@0, 61@0, 97@0, 379@0, 3137@0, 7057@0, 1153@0
* `23core`: period 1,015,740, planes 23@0, 229@0, 571@0, 181@0, 2971@0, 11287@0, 1621@0, 1783@0, 30781@0, 26731@0, 46171@0
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 15,926,803,200; period of the gadget L = 15,926,803,200. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 13,132,661,921 and
D = 12,741,442,560, 6,825,772,800, 14,326,502,400. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 0, 1, 1, 0, 1]; measured on the built gadget: [1, 1, 0, 0, 1, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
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
| Plane-by-plane CRT recheck of every roster | not run (L > 10^9) |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f11001110: f11001110 gadget

**Gate:** f11001110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_181_433_541', 'inner5_17_19_97_109_1297', 'inner6_17_19_97_109_193_433', 'inner6_19_29_109_113_337_379'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_97_181_433_541`, b = writes `inner5_17_19_97_109_1297`, c = writes `inner6_19_29_109_113_337_379`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_19_29_109_113_337_379`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 379@0
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 122,417 and
D = 36,288, 60,480, 155,520. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 0, 1, 1, 1, 0]; measured on the built gadget: [1, 1, 0, 0, 1, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 5.

---

# TOY-3-f11010011: f11010011 gadget

**Gate:** f11010011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'inner6_17_19_97_181_433_541', 'inner6_29_97_113_337_379_433', 'inner5_17_19_97_109_1297'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_97_181_433_541`, b = writes `inner6_29_97_113_337_379_433`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner6_29_97_113_337_379_433`: period 6,048, planes 29@0, 97@0, 113@52040, 337@52040, 379@0, 433@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 122,316 and
D = 36,288, 129,600, 60,480. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 1, 0, 0, 1, 1]; measured on the built gadget: [1, 1, 0, 1, 0, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f11010110: f11010110 gadget

**Gate:** f11010110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_109_193_433', 'inner5_17_19_97_109_1297', 'inner6_17_19_109_181_433_541', 'inner5_17_29_97_193_337'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_17_19_109_181_433_541`, c = writes `inner5_17_29_97_193_337`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 103,841 and
D = 60,480, 108,864, 129,600. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 1, 0, 1, 1, 0]; measured on the built gadget: [1, 1, 0, 1, 0, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f11011001: f11011001 gadget

**Gate:** f11011001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_109_433_1297', 'inner_7_97_17', 'inner6_19_29_109_113_337_433', 'inner6_17_19_109_181_433_541'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner6_19_29_109_113_337_433`, c = writes `inner6_17_19_109_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_19_29_109_113_337_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 433@52040
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 49,841 and
D = 30,240, 64,800, 18,144. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 1, 1, 0, 0, 1]; measured on the built gadget: [1, 1, 0, 1, 1, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f11011010: f11011010 gadget

**Gate:** f11011010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_109_433_1297', 'inner6_17_19_97_109_193_433', 'inner6_17_19_97_181_433_541', 'inner6_29_97_113_337_379_433'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner6_17_19_97_181_433_541`, c = writes `inner6_29_97_113_337_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner6_29_97_113_337_379_433`: period 6,048, planes 29@0, 97@0, 113@52040, 337@52040, 379@0, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 152,225 and
D = 120,960, 36,288, 129,600. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 1, 1, 0, 1, 0]; measured on the built gadget: [1, 1, 0, 1, 1, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 7.

---

# TOY-3-f11011100: f11011100 gadget

**Gate:** f11011100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_61_97_181_433_541', 'inner5_17_19_109_433_1297', 'inner6_17_19_97_109_193_433', 'inner6_19_29_109_113_379_433'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_61_97_181_433_541`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner6_19_29_109_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_19_29_109_113_379_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 379@0, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 122,417 and
D = 36,288, 120,960, 155,520. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 1, 1, 1, 0, 0]; measured on the built gadget: [1, 1, 0, 1, 1, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f11100011: f11100011 gadget

**Gate:** f11100011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'inner6_19_29_61_109_379_541', 'inner6_29_97_337_379_433_1297', '23shared_7'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_61_109_379_541`, b = writes `inner6_29_97_337_379_433_1297`, c = writes `23shared_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_19_29_61_109_379_541`: period 3,780, planes 19@0, 29@0, 61@0, 109@0, 379@0, 541@52040
* `inner6_29_97_337_379_433_1297`: period 18,144, planes 29@0, 97@0, 337@52040, 379@0, 433@52040, 1297@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 1,995,840; period of the gadget L = 1,995,840. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 1,687,308 and
D = 1,596,672, 1,330,560, 907,200. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 1, 0, 0, 0, 1, 1]; measured on the built gadget: [1, 1, 1, 0, 0, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f11100101: f11100101 gadget

**Gate:** f11100101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_97_109_1297', 'inner6_17_29_113_193_257_337', 'inner6_17_61_97_181_433_541', '23shared_7'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_17_61_97_181_433_541`, c = writes `23shared_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 7,983,360; period of the gadget L = 7,983,360. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 7,716,977 and
D = 5,322,240, 6,386,688, 2,903,040. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 1, 0, 0, 1, 0, 1]; measured on the built gadget: [1, 1, 1, 0, 0, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f11100110: f11100110 gadget

**Gate:** f11100110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', '7core_7', 'inner5_17_19_109_433_1297', 'inner5_17_19_61_97_181'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `7core_7`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner5_17_19_61_97_181`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 49,632 and
D = 38,880, 30,240, 72,576. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 1, 0, 0, 1, 1, 0]; measured on the built gadget: [1, 1, 1, 0, 0, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f11101001: f11101001 gadget

**Gate:** f11101001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner6_19_29_97_109_113_433', 'inner6_17_19_109_181_433_541', 'inner5_17_19_109_433_1297'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_97_109_113_433`, b = writes `inner6_17_19_109_181_433_541`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_19_29_97_109_113_433`: period 6,048, planes 19@0, 29@0, 97@0, 109@0, 113@52040, 433@52040
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 49,841 and
D = 38,880, 18,144, 30,240. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 1, 0, 1, 0, 0, 1]; measured on the built gadget: [1, 1, 1, 0, 1, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 7.

---

# TOY-3-f11101111: f11101111 gadget

**Gate:** f11101111 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['7core', 'inner6_17_19_61_97_109_1621', 'inner6_17_29_113_193_257_337', '23shared_7'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `7core`, b = writes `inner6_17_19_61_97_109_1621`, c = writes `23shared_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `7core`: period 846,720, planes 7@0, 19@0, 109@0, 17@0, 29@0, 61@0, 97@0, 379@0, 3137@0, 7057@0, 1153@0
* `inner6_17_19_61_97_109_1621`: period 12,960, planes 17@0, 19@0, 61@0, 97@0, 109@0, 1621@1835
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 55,883,520; period of the gadget L = 55,883,520. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 33,129,377 and
D = 7,983,360, 18,627,840, 50,803,200. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 1, 0, 1, 1, 1, 1]; measured on the built gadget: [1, 1, 1, 0, 1, 1, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f11110010: f11110010 gadget

**Gate:** f11110010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_61_97_181_433_541', 'inner6_19_29_109_113_337_379', 'inner6_17_19_97_109_193_433', 'inner5_17_19_97_109_1297'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_61_97_181_433_541`, b = writes `inner6_19_29_109_113_337_379`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner6_19_29_109_113_337_379`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 379@0
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 122,417 and
D = 36,288, 155,520, 60,480. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 1, 1, 0, 0, 1, 0]; measured on the built gadget: [1, 1, 1, 1, 0, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f11110100: f11110100 gadget

**Gate:** f11110100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 3. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_19_29_109_113_379_433', 'inner6_17_61_97_181_433_541', 'inner5_17_19_97_109_1297', 'inner6_17_19_97_109_193_433'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_109_113_379_433`, b = writes `inner6_17_61_97_181_433_541`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_19_29_109_113_379_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 379@0, 433@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 122,417 and
D = 155,520, 36,288, 60,480. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 1, 1, 0, 1, 0, 0]; measured on the built gadget: [1, 1, 1, 1, 0, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f00000011: f00000011 gadget

**Gate:** f00000011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['pair_7_19', 'inner6_17_19_109_181_433_541', 'triple_17_19_97', 'inner5_17_19_109_433_1297'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `pair_7_19`, b = writes `inner6_17_19_109_181_433_541`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `pair_7_19`: period 18, planes 7@0, 19@1
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 12,960; period of the gadget L = 12,960. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 365 and
D = 0, 5,184, 4,320. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 0, 0, 0, 1, 1]; measured on the built gadget: [0, 0, 0, 0, 0, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (inner5_19_61_109_181_1621) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 454.

---

# TOY-3-f00000101: f00000101 gadget

**Gate:** f00000101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner5_17_19_61_97_181', 'triple_17_19_97', 'inner5_17_19_97_109_1297'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_61_97_181`, b = writes `triple_17_19_97`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 12,960; period of the gadget L = 25,920. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 5,777 and
D = 7,776, 0, 11,520. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 0, 0, 1, 0, 1]; measured on the built gadget: [0, 0, 0, 0, 0, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 498.

---

# TOY-3-f00001010: f00001010 gadget

**Gate:** f00001010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_61_109_181_433', 'pair_7_19', 'inner_7_97_17', 'inner5_17_19_97_109_1297'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_61_109_181_433`, b = writes `pair_7_19`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `pair_7_19`: period 18, planes 7@0, 19@1
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 12,960; period of the gadget L = 12,960. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 377 and
D = 5,184, 0, 8,640. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 0, 1, 0, 1, 0]; measured on the built gadget: [0, 0, 0, 0, 1, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (inner5_17_19_109_433_1297) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 547.

---

# TOY-3-f00001100: f00001100 gadget

**Gate:** f00001100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'triple_17_19_97', 'inner6_17_19_61_109_181_433', 'inner6_19_29_109_113_337_433'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `triple_17_19_97`, b = writes `inner6_17_19_61_109_181_433`, c = writes `inner6_19_29_109_113_337_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner6_19_29_109_113_337_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 30,240; period of the gadget L = 60,480. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 13,265 and
D = 0, 18,144, 4,320. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 0, 1, 1, 0, 0]; measured on the built gadget: [0, 0, 0, 0, 1, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 588.

---

# TOY-3-f00010001: f00010001 gadget

**Gate:** f00010001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner5_17_19_97_109_1297', 'inner6_17_19_97_181_433_541', 'inner_7_97_17'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_17_19_97_181_433_541`, c = writes `inner_7_97_17`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 12,960; period of the gadget L = 25,920. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 5,568 and
D = 8,640, 10,368, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 1, 0, 0, 0, 1]; measured on the built gadget: [0, 0, 0, 1, 0, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 538.

---

# TOY-3-f00011000: f00011000 gadget

**Gate:** f00011000 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner6_17_19_29_113_379_433', 'inner5_17_19_61_97_181', 'inner5_17_19_109_433_1297'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_29_113_379_433`, b = writes `inner5_17_19_61_97_181`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 64,800, 72,576, 30,240. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 1, 1, 0, 0, 0]; measured on the built gadget: [0, 0, 0, 1, 1, 0, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 5.

---

# TOY-3-f00011110: f00011110 gadget

**Gate:** f00011110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_109_181_433_541', 'inner5_17_19_109_433_1297', 'inner_7_97_17', 'inner6_19_29_97_113_379_433'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_109_181_433_541`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner6_19_29_97_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_19_29_97_113_379_433`: period 6,048, planes 19@0, 29@0, 97@0, 113@52040, 379@0, 433@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 13,337 and
D = 18,144, 30,240, 38,880. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 1, 1, 1, 1, 0]; measured on the built gadget: [0, 0, 0, 1, 1, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 3.

---

# TOY-3-f00100010: f00100010 gadget

**Gate:** f00100010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_61_109_181_433', 'inner_7_97_17', 'inner5_17_19_97_109_1297', 'triple_17_19_97'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_61_109_181_433`, b = writes `inner5_17_19_97_109_1297`, c = writes `triple_17_19_97`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 12,960; period of the gadget L = 25,920. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 377 and
D = 5,184, 8,640, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 0, 0, 0, 1, 0]; measured on the built gadget: [0, 0, 1, 0, 0, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 570.

---

# TOY-3-f00100100: f00100100 gadget

**Gate:** f00100100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner5_17_19_61_97_181', 'inner5_17_19_109_433_1297', 'inner6_17_19_29_113_379_433'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_61_97_181`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner6_17_19_29_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 72,576, 30,240, 64,800. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 0, 0, 1, 0, 0]; measured on the built gadget: [0, 0, 1, 0, 0, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 6.

---

# TOY-3-f00101011: f00101011 gadget

**Gate:** f00101011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_61_109_181_433', 'inner_7_97_17', 'inner6_17_19_29_113_379_433', 'inner5_17_19_97_109_1297'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_61_109_181_433`, b = writes `inner6_17_19_29_113_379_433`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 13,337 and
D = 18,144, 64,800, 60,480. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 0, 1, 0, 1, 1]; measured on the built gadget: [0, 0, 1, 0, 1, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 10.

---

# TOY-3-f00101101: f00101101 gadget

**Gate:** f00101101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_19_29_109_181_379_541', 'quad_17_19_97_193', '17core_7', '23shared_7'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_109_181_379_541`, b = writes `17core_7`, c = writes `23shared_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_19_29_109_181_379_541`: period 3,780, planes 19@0, 29@0, 109@0, 181@1835, 379@0, 541@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `17core_7`: period 36,288, planes 17@0, 113@0, 337@0, 193@0, 2017@0, 433@0, 1297@0
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 1,995,840; period of the gadget L = 1,995,840. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 685,637 and
D = 1,596,672, 665,280, 907,200. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 0, 1, 1, 0, 1]; measured on the built gadget: [0, 0, 1, 0, 1, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 7.

---

# TOY-3-f00110000: f00110000 gadget

**Gate:** f00110000 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['pair_7_19', 'triple_17_19_97', 'inner5_17_19_109_433_1297', '7core_7'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `pair_7_19`, b = writes `inner5_17_19_109_433_1297`, c = writes `7core_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `pair_7_19`: period 18, planes 7@0, 19@1
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 18,144; period of the gadget L = 18,144. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 4,415 and
D = 0, 12,096, 2,592. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 1, 0, 0, 0, 0]; measured on the built gadget: [0, 0, 1, 1, 0, 0, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (inner5_19_61_109_181_1621) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 553.

---

# TOY-3-f00110110: f00110110 gadget

**Gate:** f00110110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_61_109_181_433', 'triple_17_19_97', '7core_7', 'inner5_17_19_109_433_1297'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_61_109_181_433`, b = writes `7core_7`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 13,337 and
D = 18,144, 38,880, 30,240. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 1, 0, 1, 1, 0]; measured on the built gadget: [0, 0, 1, 1, 0, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f00111001: f00111001 gadget

**Gate:** f00111001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_29_97_193_337', 'inner6_19_29_61_109_181_379', '23shared_7', 'inner6_19_29_109_113_433_1297'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_61_109_181_379`, b = writes `23shared_7`, c = writes `inner6_19_29_109_113_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040
* `inner6_19_29_61_109_181_379`: period 3,780, planes 19@0, 29@0, 61@0, 109@0, 181@1835, 379@0
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_19_29_109_113_433_1297`: period 9,072, planes 19@0, 29@0, 109@0, 113@52040, 433@52040, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 1,995,840; period of the gadget L = 1,995,840. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 621,377 and
D = 1,596,672, 907,200, 665,280. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 1, 1, 0, 0, 1]; measured on the built gadget: [0, 0, 1, 1, 1, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f00111111: f00111111 gadget

**Gate:** f00111111 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner5_17_19_97_109_1297', 'quad_17_19_97_193', 'inner6_17_19_109_181_433_541'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner_7_97_17`, b = writes `inner5_17_19_97_109_1297`, c = writes `inner6_17_19_109_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 25,920; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 10,961 and
D = 0, 8,640, 5,184. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 1, 1, 1, 1, 1]; measured on the built gadget: [0, 0, 1, 1, 1, 1, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 344.

---

# TOY-3-f01000010: f01000010 gadget

**Gate:** f01000010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner6_17_61_97_181_433_541', 'inner5_17_19_97_109_1297', 'inner6_19_29_109_113_379_433'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_61_97_181_433_541`, b = writes `inner5_17_19_97_109_1297`, c = writes `inner6_19_29_109_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_19_29_109_113_379_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 379@0, 433@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 36,288, 60,480, 64,800. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 0, 0, 0, 1, 0]; measured on the built gadget: [0, 1, 0, 0, 0, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 6.

---

# TOY-3-f01000100: f01000100 gadget

**Gate:** f01000100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_109_433_1297', 'inner_7_97_17', 'inner5_17_19_61_97_181', 'triple_17_19_97'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner5_17_19_61_97_181`, c = writes `triple_17_19_97`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 12,960; period of the gadget L = 25,920. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 5,777 and
D = 5,760, 7,776, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 0, 0, 1, 0, 0]; measured on the built gadget: [0, 1, 0, 0, 0, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 519.

---

# TOY-3-f01001011: f01001011 gadget

**Gate:** f01001011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_109_433_1297', 'inner_7_97_17', 'inner5_17_19_61_97_181', '7core_7'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner5_17_19_61_97_181`, c = writes `7core_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,697 and
D = 30,240, 72,576, 38,880. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 0, 1, 0, 1, 1]; measured on the built gadget: [0, 1, 0, 0, 1, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 12.

---

# TOY-3-f01001101: f01001101 gadget

**Gate:** f01001101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_19_29_109_113_337_379', 'inner6_17_19_109_181_433_541', 'triple_17_19_97', 'inner5_17_19_97_109_1297'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_109_113_337_379`, b = writes `inner6_17_19_109_181_433_541`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_19_29_109_113_337_379`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 379@0
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 19,601 and
D = 64,800, 18,144, 60,480. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 0, 1, 1, 0, 1]; measured on the built gadget: [0, 1, 0, 0, 1, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 10.

---

# TOY-3-f01010000: f01010000 gadget

**Gate:** f01010000 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'inner6_17_19_29_113_379_433', 'inner_7_97_17', 'inner5_17_19_97_109_1297'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_29_113_379_433`, b = writes `inner_7_97_17`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 36,288; period of the gadget L = 36,288. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 13,452 and
D = 10,368, 0, 24,192. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 1, 0, 0, 0, 0]; measured on the built gadget: [0, 1, 0, 1, 0, 0, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 551.

---

# TOY-3-f01011001: f01011001 gadget

**Gate:** f01011001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', '7core_7', 'inner5_17_19_61_97_181', 'inner5_17_19_109_433_1297'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `7core_7`, b = writes `inner5_17_19_61_97_181`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 31,488 and
D = 38,880, 72,576, 30,240. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 1, 1, 0, 0, 1]; measured on the built gadget: [0, 1, 0, 1, 1, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f01011111: f01011111 gadget

**Gate:** f01011111 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_97_109_1297', 'pair_7_19', 'quad_17_19_97_193', 'inner6_17_19_109_181_433_541'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `pair_7_19`, c = writes `inner6_17_19_109_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `pair_7_19`: period 18, planes 7@0, 19@1
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 25,920; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 10,961 and
D = 8,640, 0, 5,184. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 1, 1, 1, 1, 1]; measured on the built gadget: [0, 1, 0, 1, 1, 1, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (inner_7_97_17) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 309.

---

# TOY-3-f01100011: f01100011 gadget

**Gate:** f01100011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_29_97_193_337', 'inner5_17_19_109_433_1297', '23shared_7', 'inner6_19_29_109_181_379_541'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `23shared_7`, c = writes `inner6_19_29_109_181_379_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_19_29_109_181_379_541`: period 3,780, planes 19@0, 29@0, 109@0, 181@1835, 379@0, 541@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 1,995,840; period of the gadget L = 1,995,840. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 621,377 and
D = 665,280, 907,200, 1,596,672. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 0, 0, 0, 1, 1]; measured on the built gadget: [0, 1, 1, 0, 0, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f01100101: f01100101 gadget

**Gate:** f01100101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_109_181_433_541', 'inner6_19_29_109_113_337_433', 'inner5_17_19_97_109_1297', 'quad_17_19_97_193'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_109_181_433_541`, b = writes `inner6_19_29_109_113_337_433`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner6_19_29_109_113_337_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 433@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 5,777 and
D = 108,864, 155,520, 60,480. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 0, 0, 1, 0, 1]; measured on the built gadget: [0, 1, 1, 0, 0, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 1, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f01101010: f01101010 gadget

**Gate:** f01101010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_109_193_433', '23shared_7', 'inner6_19_29_113_379_433_1297', 'inner6_17_19_97_181_433_541'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `23shared_7`, b = writes `inner6_19_29_113_379_433_1297`, c = writes `inner6_17_19_97_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_19_29_113_379_433_1297`: period 9,072, planes 19@0, 29@0, 113@52040, 379@0, 433@52040, 1297@52040
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 1,995,840; period of the gadget L = 1,995,840. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 800,225 and
D = 907,200, 665,280, 399,168. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 0, 1, 0, 1, 0]; measured on the built gadget: [0, 1, 1, 0, 1, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f01101100: f01101100 gadget

**Gate:** f01101100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_109_433_1297', 'inner6_17_19_61_109_181_433', 'inner6_19_29_109_113_337_379', 'quad_17_19_97_193'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner6_17_19_61_109_181_433`, c = writes `inner6_19_29_109_113_337_379`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner6_19_29_109_113_337_379`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 379@0
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 1,241 and
D = 120,960, 108,864, 155,520. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 0, 1, 1, 0, 0]; measured on the built gadget: [0, 1, 1, 0, 1, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 1, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 6.

---

# TOY-3-f01110001: f01110001 gadget

**Gate:** f01110001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['23shared_7', 'inner6_19_29_109_337_379_1297', 'inner6_17_61_97_181_433_541', 'inner6_17_29_113_193_257_337'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `23shared_7`, b = writes `inner6_19_29_109_337_379_1297`, c = writes `inner6_17_61_97_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_19_29_109_337_379_1297`: period 9,072, planes 19@0, 29@0, 109@0, 337@52040, 379@0, 1297@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 7,983,360; period of the gadget L = 7,983,360. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 2,108,809 and
D = 2,903,040, 2,661,120, 6,386,688. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 1, 0, 0, 0, 1]; measured on the built gadget: [0, 1, 1, 1, 0, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 1, b: 0, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f01110111: f01110111 gadget

**Gate:** f01110111 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_97_109_1297', 'quad_17_19_97_193', 'inner6_17_19_97_181_433_541', 'triple_17_19_97'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_17_19_97_181_433_541`, c = writes `triple_17_19_97`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 25,920; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 5,777 and
D = 8,640, 10,368, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 1, 0, 1, 1, 1]; measured on the built gadget: [0, 1, 1, 1, 0, 1, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 343.

---

# TOY-3-f01111000: f01111000 gadget

**Gate:** f01111000 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_109_193_433', 'inner6_19_29_109_337_379_1297', 'inner6_17_61_97_181_433_541', '23shared_7'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_109_337_379_1297`, b = writes `inner6_17_61_97_181_433_541`, c = writes `23shared_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_19_29_109_337_379_1297`: period 9,072, planes 19@0, 29@0, 109@0, 337@52040, 379@0, 1297@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 1,995,840; period of the gadget L = 1,995,840. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 929,825 and
D = 665,280, 399,168, 907,200. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 1, 1, 0, 0, 0]; measured on the built gadget: [0, 1, 1, 1, 1, 0, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f01111110: f01111110 gadget

**Gate:** f01111110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_109_193_433', '7core_7', 'inner5_17_19_109_433_1297', 'inner6_17_19_109_181_433_541'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `7core_7`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner6_17_19_109_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 43,361 and
D = 129,600, 120,960, 108,864. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 1, 1, 1, 1, 0]; measured on the built gadget: [0, 1, 1, 1, 1, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 16.

---

# TOY-3-f10000001: f10000001 gadget

**Gate:** f10000001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['23shared_7', 'inner6_17_29_113_193_257_337', 'inner6_19_29_109_337_433_1297', 'inner6_17_19_61_109_181_433'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `23shared_7`, b = writes `inner6_19_29_109_337_433_1297`, c = writes `inner6_17_19_61_109_181_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `inner6_19_29_109_337_433_1297`: period 9,072, planes 19@0, 29@0, 109@0, 337@52040, 433@52040, 1297@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 7,983,360; period of the gadget L = 7,983,360. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 5,501,737 and
D = 2,903,040, 2,661,120, 3,193,344. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 0, 0, 0, 0, 1]; measured on the built gadget: [1, 0, 0, 0, 0, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f10000111: f10000111 gadget

**Gate:** f10000111 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner5_17_19_97_109_1297', 'inner6_17_19_29_113_379_433', 'inner6_17_61_97_181_433_541'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_17_19_29_113_379_433`, c = writes `inner6_17_61_97_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 67,985 and
D = 60,480, 64,800, 36,288. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 0, 0, 1, 1, 1]; measured on the built gadget: [1, 0, 0, 0, 0, 1, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 10.

---

# TOY-3-f10001000: f10001000 gadget

**Gate:** f10001000 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_181_433_541', 'inner5_17_19_97_109_1297', 'inner6_17_19_97_109_193_433', 'triple_17_19_97'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_97_181_433_541`, b = writes `inner5_17_19_97_109_1297`, c = writes `triple_17_19_97`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 25,920; period of the gadget L = 25,920. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 18,737 and
D = 10,368, 8,640, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 0, 1, 0, 0, 0]; measured on the built gadget: [1, 0, 0, 0, 1, 0, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 492.

---

# TOY-3-f10001110: f10001110 gadget

**Gate:** f10001110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'inner5_17_19_109_433_1297', 'inner6_19_29_97_113_379_433', 'inner6_17_61_97_181_433_541'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner6_19_29_97_113_379_433`, c = writes `inner6_17_61_97_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_19_29_97_113_379_433`: period 6,048, planes 19@0, 29@0, 97@0, 113@52040, 379@0, 433@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 122,316 and
D = 120,960, 129,600, 36,288. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 0, 1, 1, 1, 0]; measured on the built gadget: [1, 0, 0, 0, 1, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f10010011: f10010011 gadget

**Gate:** f10010011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_109_433_1297', 'inner_7_97_17', '7core_7', 'inner6_17_61_97_181_433_541'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `7core_7`, c = writes `inner6_17_61_97_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 67,985 and
D = 30,240, 38,880, 36,288. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 1, 0, 0, 1, 1]; measured on the built gadget: [1, 0, 0, 1, 0, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 5.

---

# TOY-3-f10010101: f10010101 gadget

**Gate:** f10010101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner6_19_29_97_109_113_433', 'inner5_17_19_109_433_1297', 'inner6_17_19_97_181_433_541'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_97_109_113_433`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner6_17_19_97_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_19_29_97_109_113_433`: period 6,048, planes 19@0, 29@0, 97@0, 109@0, 113@52040, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 67,985 and
D = 38,880, 30,240, 36,288. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 1, 0, 1, 0, 1]; measured on the built gadget: [1, 0, 0, 1, 0, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 2.

---

# TOY-3-f10011010: f10011010 gadget

**Gate:** f10011010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_61_109_181_433', 'inner6_17_19_29_113_379_433', 'inner5_17_19_97_109_1297', 'inner6_17_19_97_109_193_433'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_61_109_181_433`, b = writes `inner6_17_19_29_113_379_433`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 96,497 and
D = 108,864, 155,520, 60,480. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 1, 1, 0, 1, 0]; measured on the built gadget: [1, 0, 0, 1, 1, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 1, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f10011100: f10011100 gadget

**Gate:** f10011100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_19_29_109_113_379_433', 'inner6_17_19_61_109_181_433', 'inner5_17_19_97_109_1297', 'quad_17_19_97_193'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_109_113_379_433`, b = writes `inner6_17_19_61_109_181_433`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_19_29_109_113_379_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 379@0, 433@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 95,201 and
D = 155,520, 108,864, 60,480. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 1, 1, 1, 0, 0]; measured on the built gadget: [1, 0, 0, 1, 1, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 8.

---

# TOY-3-f10100000: f10100000 gadget

**Gate:** f10100000 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'inner5_17_19_97_109_1297', 'inner6_17_19_97_109_193_433', 'inner6_17_19_109_181_433_541'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_17_19_97_109_193_433`, c = writes `inner6_17_19_109_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 25,920; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 23,820 and
D = 8,640, 0, 5,184. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 0, 0, 0, 0, 0]; measured on the built gadget: [1, 0, 1, 0, 0, 0, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 412.

---

# TOY-3-f10100110: f10100110 gadget

**Gate:** f10100110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_97_109_193_433', '23shared_7', 'inner6_19_29_113_379_433_1297', 'inner6_19_29_61_109_181_379'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `23shared_7`, b = writes `inner6_19_29_113_379_433_1297`, c = writes `inner6_19_29_61_109_181_379`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_19_29_113_379_433_1297`: period 9,072, planes 19@0, 29@0, 113@52040, 379@0, 433@52040, 1297@52040
* `inner6_19_29_61_109_181_379`: period 3,780, planes 19@0, 29@0, 61@0, 109@0, 181@1835, 379@0
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 1,995,840; period of the gadget L = 1,995,840. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 1,199,393 and
D = 907,200, 665,280, 1,596,672. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 0, 0, 1, 1, 0]; measured on the built gadget: [1, 0, 1, 0, 0, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f10101111: f10101111 gadget

**Gate:** f10101111 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner5_17_19_109_433_1297', 'inner_7_97_17', 'inner5_17_19_61_97_181'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner_7_97_17`, c = writes `inner5_17_19_61_97_181`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 12,960; period of the gadget L = 25,920. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 12,192 and
D = 5,760, 0, 7,776. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 0, 1, 1, 1, 1]; measured on the built gadget: [1, 0, 1, 0, 1, 1, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 446.

---

# TOY-3-f10110010: f10110010 gadget

**Gate:** f10110010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner5_17_19_61_97_181', 'inner5_17_19_109_433_1297', 'inner6_19_29_109_113_337_433'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_61_97_181`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner6_19_29_109_113_337_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_19_29_109_113_337_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 433@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 58,848 and
D = 72,576, 30,240, 64,800. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 1, 0, 0, 1, 0]; measured on the built gadget: [1, 0, 1, 1, 0, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 5.

---

# TOY-3-f10110100: f10110100 gadget

**Gate:** f10110100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner5_17_19_61_97_181', 'inner5_17_19_109_433_1297', '7core_7'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_61_97_181`, b = writes `inner5_17_19_109_433_1297`, c = writes `7core_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 58,848 and
D = 72,576, 30,240, 38,880. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 1, 0, 1, 0, 0]; measured on the built gadget: [1, 0, 1, 1, 0, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 13.

---

# TOY-3-f10111011: f10111011 gadget

**Gate:** f10111011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'inner5_17_19_97_109_1297', 'inner5_17_19_61_97_181', 'inner_7_97_17'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner5_17_19_61_97_181`, c = writes `inner_7_97_17`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 25,920; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 18,636 and
D = 11,520, 20,736, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 1, 1, 0, 1, 1]; measured on the built gadget: [1, 0, 1, 1, 1, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 448.

---

# TOY-3-f11000000: f11000000 gadget

**Gate:** f11000000 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'pair_7_19', 'inner6_17_61_97_181_433_541', 'inner5_17_19_97_109_1297'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `pair_7_19`, b = writes `inner6_17_61_97_181_433_541`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `pair_7_19`: period 18, planes 7@0, 19@1
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 25,920; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 18,636 and
D = 0, 10,368, 8,640. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 0, 0, 0, 0, 0]; measured on the built gadget: [1, 1, 0, 0, 0, 0, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (inner_7_97_17) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 421.

---

# TOY-3-f11000110: f11000110 gadget

**Gate:** f11000110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_97_109_1297', 'inner6_17_19_109_181_433_541', 'inner6_17_19_29_113_379_433', 'quad_17_19_97_193'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `inner6_17_19_109_181_433_541`, c = writes `inner6_17_19_29_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner6_17_19_29_113_379_433`: period 3,024, planes 17@0, 19@0, 29@0, 113@52040, 379@0, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 95,201 and
D = 60,480, 108,864, 155,520. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 0, 0, 1, 1, 0]; measured on the built gadget: [1, 1, 0, 0, 0, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 1, b: 0, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 7.

---

# TOY-3-f11001001: f11001001 gadget

**Gate:** f11001001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner6_17_19_109_181_433_541', '7core_7', 'inner5_17_19_109_433_1297'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_109_181_433_541`, b = writes `7core_7`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 58,673 and
D = 18,144, 38,880, 30,240. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 0, 1, 0, 0, 1]; measured on the built gadget: [1, 1, 0, 0, 1, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 4.

---

# TOY-3-f11001111: f11001111 gadget

**Gate:** f11001111 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner6_17_19_97_109_193_433', 'inner5_17_19_61_97_181', 'inner5_17_19_97_109_1297'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner_7_97_17`, b = writes `inner5_17_19_61_97_181`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 25,920; period of the gadget L = 25,920. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 15,665 and
D = 0, 20,736, 8,640. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 0, 1, 1, 1, 1]; measured on the built gadget: [1, 1, 0, 0, 1, 1, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 513.

---

# TOY-3-f11010010: f11010010 gadget

**Gate:** f11010010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_97_109_1297', '7core_7', 'inner6_17_19_61_109_181_433', 'inner6_17_19_97_109_193_433'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `7core_7`, c = writes `inner6_17_19_61_109_181_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 181,440; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 95,201 and
D = 60,480, 129,600, 108,864. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 1, 0, 0, 1, 0]; measured on the built gadget: [1, 1, 0, 1, 0, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 1, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 6.

---

# TOY-3-f11010100: f11010100 gadget

**Gate:** f11010100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner6_17_19_61_109_181_433', 'inner5_17_19_97_109_1297', 'inner6_19_29_109_113_379_433'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_61_109_181_433`, b = writes `inner5_17_19_97_109_1297`, c = writes `inner6_19_29_109_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner6_19_29_109_113_379_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 379@0, 433@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 58,673 and
D = 18,144, 60,480, 64,800. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 1, 0, 1, 0, 0]; measured on the built gadget: [1, 1, 0, 1, 0, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 8.

---

# TOY-3-f11011011: f11011011 gadget

**Gate:** f11011011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_19_29_61_109_379_1621', 'inner6_17_29_113_193_257_337', '7core', '23shared_7'], 'inner6_17_19_109_193_257_1297']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_61_109_379_1621`, b = writes `7core`, c = writes `23shared_7`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_19_29_61_109_379_1621`: period 11,340, planes 19@0, 29@0, 61@0, 109@0, 379@0, 1621@1835
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040
* `7core`: period 846,720, planes 7@0, 19@0, 109@0, 17@0, 29@0, 61@0, 97@0, 379@0, 3137@0, 7057@0, 1153@0
* `23shared_7`: period 44,352, planes 23@0, 17@0, 113@0, 337@0, 193@0, 2017@0, 2113@0
* `inner6_17_19_109_193_257_1297`: period 20,736, planes 17@0, 19@0, 109@0, 193@52040, 257@52040, 1297@52040

Period of the core L_core = 55,883,520; period of the gadget L = 55,883,520. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 48,300,407 and
D = 37,255,680, 7,983,360, 50,803,200. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 1, 1, 0, 1, 1]; measured on the built gadget: [1, 1, 0, 1, 1, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f11011101: f11011101 gadget

**Gate:** f11011101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', '7core_7', 'inner5_17_19_109_433_1297', 'pair_7_19'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `7core_7`, b = writes `inner5_17_19_109_433_1297`, c = writes `pair_7_19`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `7core_7`: period 6,048, planes 7@0, 19@0, 109@0, 17@0, 29@0, 97@0, 379@0
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `pair_7_19`: period 18, planes 7@0, 19@1
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 18,144; period of the gadget L = 18,144. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 13,344 and
D = 2,592, 12,096, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 1, 1, 1, 0, 1]; measured on the built gadget: [1, 1, 0, 1, 1, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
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
| Under a host with a smaller power of 2 (inner5_19_61_109_181_1621) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 529.

---

# TOY-3-f11100001: f11100001 gadget

**Gate:** f11100001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner6_17_19_61_109_181_433', 'inner5_17_19_109_433_1297', 'inner6_19_29_97_113_379_433'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_61_109_181_433`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner6_19_29_97_113_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_19_29_97_113_379_433`: period 6,048, planes 19@0, 29@0, 97@0, 113@52040, 379@0, 433@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 58,673 and
D = 18,144, 30,240, 38,880. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 1, 0, 0, 0, 0, 1]; measured on the built gadget: [1, 1, 1, 0, 0, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1.

---

# TOY-3-f11101110: f11101110 gadget

**Gate:** f11101110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner6_17_19_61_109_181_433', 'inner5_17_19_109_433_1297', 'pair_7_19'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_61_109_181_433`, b = writes `inner5_17_19_109_433_1297`, c = writes `pair_7_19`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `pair_7_19`: period 18, planes 7@0, 19@1
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 12,960; period of the gadget L = 12,960. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 6,720 and
D = 5,184, 4,320, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 1, 0, 1, 1, 1, 0]; measured on the built gadget: [1, 1, 1, 0, 1, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (inner5_19_61_109_181_1621) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 527.

---

# TOY-3-f11110011: f11110011 gadget

**Gate:** f11110011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'quad_17_19_97_193', 'inner5_17_29_97_193_337', 'inner6_17_19_97_109_193_433'], 'inner6_17_29_113_193_257_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner_7_97_17`, b = writes `inner5_17_29_97_193_337`, c = writes `inner6_17_19_97_109_193_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner6_17_29_113_193_257_337`: period 5,376, planes 17@0, 29@0, 113@52040, 193@52040, 257@52040, 337@52040

Period of the core L_core = 12,096; period of the gadget L = 48,384. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 11,057 and
D = 0, 8,640, 4,032. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 1, 1, 0, 0, 1, 1]; measured on the built gadget: [1, 1, 1, 1, 0, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 468.

---

# TOY-3-f11110101: f11110101 gadget

**Gate:** f11110101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'inner5_17_19_97_109_1297', 'triple_17_19_97', 'inner6_17_19_109_181_433_541'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_97_109_1297`, b = writes `triple_17_19_97`, c = writes `inner6_17_19_109_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 12,960; period of the gadget L = 25,920. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 10,961 and
D = 8,640, 0, 5,184. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 1, 1, 0, 1, 0, 1]; measured on the built gadget: [1, 1, 1, 1, 0, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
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
| Under a host with a smaller power of 2 (pair_7_19) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 382.

---

# TOY-3-f11111010: f11111010 gadget

**Gate:** f11111010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_109_181_433_541', 'quad_17_19_97_193', 'pair_7_19', 'inner5_17_19_97_109_1297'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_109_181_433_541`, b = writes `pair_7_19`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `pair_7_19`: period 18, planes 7@0, 19@1
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 25,920; period of the gadget L = 181,440. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 13,337 and
D = 5,184, 0, 8,640. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 1, 1, 1, 0, 1, 0]; measured on the built gadget: [1, 1, 1, 1, 1, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (inner_7_97_17) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 551.

---

# TOY-3-f11111100: f11111100 gadget

**Gate:** f11111100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 2. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['pair_7_19', 'triple_17_19_97', 'inner6_17_19_109_181_433_541', 'inner5_17_19_109_433_1297'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `pair_7_19`, b = writes `inner6_17_19_109_181_433_541`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `pair_7_19`: period 18, planes 7@0, 19@1
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 12,960; period of the gadget L = 12,960. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 6,719 and
D = 0, 5,184, 4,320. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 1, 1, 1, 1, 0, 0]; measured on the built gadget: [1, 1, 1, 1, 1, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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
| Under a host with a smaller power of 2 (inner5_19_61_109_181_1621) | gate absorbed |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 509.

---

# TOY-3-f00001111: f00001111 gadget

**Gate:** f00001111 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 1. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner_7_97_17', 'quad_17_19_97_193', 'inner5_17_19_61_97_181'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `triple_17_19_97`, b = writes `inner_7_97_17`, c = writes `inner5_17_19_61_97_181`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 2,880; period of the gadget L = 20,160. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 1,248 and
D = 0, 0, 576. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 0, 1, 1, 1, 1]; measured on the built gadget: [0, 0, 0, 0, 1, 1, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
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

Cores in the search with this same function: 15,402.

---

# TOY-3-f00110011: f00110011 gadget

**Gate:** f00110011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 1. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['pair_7_19', 'inner6_17_19_61_109_181_433', 'inner_7_97_17', 'triple_17_19_97'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `pair_7_19`, b = writes `inner6_17_19_61_109_181_433`, c = writes `triple_17_19_97`), then V's own bit w (the target). Gate names refer to these write bits.

* `pair_7_19`: period 18, planes 7@0, 19@1
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 4,320; period of the gadget L = 8,640. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 365 and
D = 0, 3,168, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 1, 0, 0, 1, 1]; measured on the built gadget: [0, 0, 1, 1, 0, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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

Cores in the search with this same function: 15,169.

---

# TOY-3-f00111100: f00111100 gadget

**Gate:** f00111100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 1. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'triple_17_19_97', 'inner6_17_19_97_109_193_433', 'inner5_17_19_61_97_181'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `triple_17_19_97`, b = writes `inner6_17_19_97_109_193_433`, c = writes `inner5_17_19_61_97_181`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner6_17_19_97_109_193_433`: period 1,728, planes 17@0, 19@0, 97@0, 109@0, 193@52040, 433@52040
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 8,640; period of the gadget L = 60,480. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 1,356 and
D = 0, 5,760, 3,456. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 1, 1, 1, 1, 0, 0]; measured on the built gadget: [0, 0, 1, 1, 1, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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

Cores in the search with this same function: 1,200.

---

# TOY-3-f01010101: f01010101 gadget

**Gate:** f01010101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 1. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner6_17_19_97_181_433_541', 'pair_7_19', 'inner_7_97_17'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_97_181_433_541`, b = writes `pair_7_19`, c = writes `inner_7_97_17`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner6_17_19_97_181_433_541`: period 4,320, planes 17@0, 19@0, 97@0, 181@1835, 433@52040, 541@52040
* `pair_7_19`: period 18, planes 7@0, 19@1
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 4,320; period of the gadget L = 8,640. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 1,248 and
D = 2,016, 0, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 1, 0, 1, 0, 1]; measured on the built gadget: [0, 1, 0, 1, 0, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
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

Cores in the search with this same function: 15,052.

---

# TOY-3-f01011010: f01011010 gadget

**Gate:** f01011010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 1. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner6_19_29_109_113_337_433', 'inner_7_97_17', 'inner5_17_19_109_433_1297'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_109_113_337_433`, b = writes `inner_7_97_17`, c = writes `inner5_17_19_109_433_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner6_19_29_109_113_337_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 433@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 18,144; period of the gadget L = 36,288. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 4,416 and
D = 10,368, 0, 12,096. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 0, 1, 1, 0, 1, 0]; measured on the built gadget: [0, 1, 0, 1, 1, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1, c: 0 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (none exists) | n/a |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 1,337.

---

# TOY-3-f01100110: f01100110 gadget

**Gate:** f01100110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 1. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner6_19_29_109_113_337_433', 'inner5_17_19_109_433_1297', 'inner_7_97_17'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_19_29_109_113_337_433`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner_7_97_17`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner6_19_29_109_113_337_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 337@52040, 433@52040
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 18,144; period of the gadget L = 36,288. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 4,416 and
D = 10,368, 12,096, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 1, 1, 0, 0, 1, 1, 0]; measured on the built gadget: [0, 1, 1, 0, 0, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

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

Cores in the search with this same function: 1,325.

---

# TOY-3-f10010110: f10010110 gadget

**Gate:** f10010110 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 1. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'inner5_17_19_109_433_1297', 'inner6_17_61_97_181_433_541', 'inner6_29_97_113_337_379_433'], 'inner_7_97_17']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner6_17_61_97_181_433_541`, c = writes `inner6_29_97_113_337_379_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_17_61_97_181_433_541`: period 4,320, planes 17@0, 61@0, 97@0, 181@1835, 433@52040, 541@52040
* `inner6_29_97_113_337_379_433`: period 6,048, planes 29@0, 97@0, 113@52040, 337@52040, 379@0, 433@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040

Period of the core L_core = 90,720; period of the gadget L = 90,720. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 76,992 and
D = 30,240, 36,288, 38,880. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 1, 0, 1, 1, 0]; measured on the built gadget: [1, 0, 0, 1, 0, 1, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 1, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (none exists) | n/a |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 7.

---

# TOY-3-f10011001: f10011001 gadget

**Gate:** f10011001 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 1. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_109_433_1297', 'inner6_19_29_109_113_379_433', 'inner_7_97_17', 'triple_17_19_97'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `inner6_19_29_109_113_379_433`, c = writes `triple_17_19_97`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner6_19_29_109_113_379_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 379@0, 433@52040
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 18,144; period of the gadget L = 36,288. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 13,553 and
D = 12,096, 10,368, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 0, 1, 1, 0, 0, 1]; measured on the built gadget: [1, 0, 0, 1, 1, 0, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (none exists) | n/a |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 860.

---

# TOY-3-f10100101: f10100101 gadget

**Gate:** f10100101 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 1. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner5_17_19_109_433_1297', 'pair_7_19', 'inner_7_97_17', 'inner6_17_19_109_181_433_541'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner5_17_19_109_433_1297`, b = writes `pair_7_19`, c = writes `inner6_17_19_109_181_433_541`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `pair_7_19`: period 18, planes 7@0, 19@1
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_17_19_109_181_433_541`: period 2,160, planes 17@0, 19@0, 109@0, 181@1835, 433@52040, 541@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 12,960; period of the gadget L = 12,960. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 10,961 and
D = 4,320, 0, 5,184. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 0, 0, 1, 0, 1]; measured on the built gadget: [1, 0, 1, 0, 0, 1, 0, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 |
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

Cores in the search with this same function: 888.

---

# TOY-3-f10101010: f10101010 gadget

**Gate:** f10101010 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 1. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner6_17_19_61_109_181_433', 'inner5_17_19_61_97_181', 'pair_7_19', 'inner_7_97_17'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner6_17_19_61_109_181_433`, b = writes `pair_7_19`, c = writes `inner_7_97_17`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `pair_7_19`: period 18, planes 7@0, 19@1
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 4,320; period of the gadget L = 4,320. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 2,537 and
D = 2,880, 0, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 0, 1, 0, 1, 0, 1, 0]; measured on the built gadget: [1, 0, 1, 0, 1, 0, 1, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (none exists) | n/a |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 14,293.

---

# TOY-3-f11000011: f11000011 gadget

**Gate:** f11000011 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 1. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'triple_17_19_97', 'inner6_19_29_109_113_379_433', 'inner5_17_19_97_109_1297'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `triple_17_19_97`, b = writes `inner6_19_29_109_113_379_433`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner6_19_29_109_113_379_433`: period 3,024, planes 19@0, 29@0, 109@0, 113@52040, 379@0, 433@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 18,144; period of the gadget L = 36,288. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 13,553 and
D = 0, 10,368, 6,048. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 0, 0, 0, 1, 1]; measured on the built gadget: [1, 1, 0, 0, 0, 0, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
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

Cores in the search with this same function: 825.

---

# TOY-3-f11001100: f11001100 gadget

**Gate:** f11001100 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 1. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'pair_7_19', 'inner5_17_19_61_97_181', 'triple_17_19_97'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `pair_7_19`, b = writes `inner5_17_19_61_97_181`, c = writes `triple_17_19_97`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `pair_7_19`: period 18, planes 7@0, 19@1
* `inner5_17_19_61_97_181`: period 1,440, planes 17@0, 19@0, 61@0, 97@0, 181@1835
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 1,440; period of the gadget L = 2,880. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 1,265 and
D = 0, 576, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 0, 0, 1, 1, 0, 0]; measured on the built gadget: [1, 1, 0, 0, 1, 1, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (none exists) | n/a |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 13,282.

---

# TOY-3-f11110000: f11110000 gadget

**Gate:** f11110000 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 1. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['triple_17_19_97', 'pair_7_19', 'inner_7_97_17', 'inner6_17_19_61_109_181_433'], 'quad_17_19_97_193']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `pair_7_19`, b = writes `inner_7_97_17`, c = writes `inner6_17_19_61_109_181_433`), then V's own bit w (the target). Gate names refer to these write bits.

* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `pair_7_19`: period 18, planes 7@0, 19@1
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `inner6_17_19_61_109_181_433`: period 2,160, planes 17@0, 19@0, 61@0, 109@0, 181@1835, 433@52040
* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0

Period of the core L_core = 4,320; period of the gadget L = 8,640. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 2,400 and
D = 0, 0, 3,168. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 1, 1, 0, 0, 0, 0]; measured on the built gadget: [1, 1, 1, 1, 0, 0, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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

Cores in the search with this same function: 12,779.

---

# TOY-3-f00000000: f00000000 gadget

**Gate:** f00000000 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 0. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['quad_17_19_97_193', 'inner_7_97_17', 'pair_7_19', 'triple_17_19_97'], 'inner5_17_29_97_193_337']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `inner_7_97_17`, b = writes `pair_7_19`, c = writes `triple_17_19_97`), then V's own bit w (the target). Gate names refer to these write bits.

* `quad_17_19_97_193`: period 576, planes 17@0, 19@0, 97@0, 193@0
* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `pair_7_19`: period 18, planes 7@0, 19@1
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12
* `inner5_17_29_97_193_337`: period 1,344, planes 17@0, 29@0, 97@0, 193@52040, 337@52040

Period of the core L_core = 576; period of the gadget L = 4,032. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 204 and
D = 0, 0, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [0, 0, 0, 0, 0, 0, 0, 0]; measured on the built gadget: [0, 0, 0, 0, 0, 0, 0, 0]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 |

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

Cores in the search with this same function: 132,540.

---

# TOY-3-f11111111: f11111111 gadget

**Gate:** f11111111 on 3 control bits, in reversible form:
target = w XOR f(controls). ANF degree 0. **Verified:** yes (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[['inner_7_97_17', 'pair_7_19', 'inner5_17_19_109_433_1297', 'inner5_17_19_97_109_1297'], 'triple_17_19_97']` (a gate core U over the first
4 parts, coupled with the host part). Bit order: U's 3 own bits (the controls, in
`CSE.written` order: a = writes `pair_7_19`, b = writes `inner5_17_19_109_433_1297`, c = writes `inner5_17_19_97_109_1297`), then V's own bit w (the target). Gate names refer to these write bits.

* `inner_7_97_17`: period 96, planes 7@0, 97@0, 17@52040
* `pair_7_19`: period 18, planes 7@0, 19@1
* `inner5_17_19_109_433_1297`: period 1,296, planes 17@0, 19@0, 109@0, 433@52040, 1297@52040
* `inner5_17_19_97_109_1297`: period 2,592, planes 17@0, 19@0, 97@0, 109@0, 1297@52040
* `triple_17_19_97`: period 288, planes 17@0, 19@0, 97@12

Period of the core L_core = 2,592; period of the gadget L = 2,592. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = 1,841 and
D = 0, 0, 0. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: [1, 1, 1, 1, 1, 1, 1, 1]; measured on the built gadget: [1, 1, 1, 1, 1, 1, 1, 1]
(identical).

| a | b | c | f (target flips) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | True |
| Control read-back offset (1 = the relative state reads inverted) | a: 0, b: 0, c: 1 |
| Target = w XOR f(controls), up to a constant | True |
| Matches the data-sheet prediction | True |
| No other non-linear row | True |
| Reversible; configurations one to one | True; True |
| Plane-by-plane CRT recheck of every roster | True |
| Under a host with a smaller power of 2 (none exists) | n/a |
| Inside bigger trees (composition) | not tested (3-control gadgets) |

Cores in the search with this same function: 62,999.
