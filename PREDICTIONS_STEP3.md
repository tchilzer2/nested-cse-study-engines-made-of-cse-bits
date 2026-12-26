# Step 3: predictions (written before any scored Step 3 run)

**Study:** Nested CSE study: engines made of CSE bits · **Step 3:** pin down the AND, then build a toybox of gate
gadgets · **Written:** 2026-12-13, committed and pushed to GitHub before the scored runs (`experiments/s3_tests.py`,
`experiments/s3_toybox.py`) · **Idea and direction:** Thomas Michael Chilzer Jr. · **Law, code and predictions:**
Claude (Anthropic), AI contributor, directed by the author

Step 3 is the first part of a larger build: a **system-building set** for state engines, a kit of pieces (parts,
little CSEs, gate gadgets) with tested rules for putting them together. This file covers Stage 1 (the AND law) and
Stage 2 (the gate toybox). Stage 3 (an in-depth pass on what the engine can build) follows with its own predictions,
in the direction Thomas sets.

## What was done before this file (declared)

* **Development set.** The law below was worked out from the Step 2 proofs and checked on Report 1's 300 trees
  (`experiments/s3_dev.py`, `results/S3_dev.json`, commit 3bb1356). Result there:
  0 mismatches in 101,296 write patterns; the trees with an AND are exactly the 33 with a non-linear wrap flip; the
  half-circle law held in 6,032 of 6,032 checks. No correction to the law was needed. Those trees are **not** used
  for scoring.
* **Unit tests** (`tests/test_carry.py`, `tests/test_gates.py`) use a hand tree, a few Report 1 trees, 40 random
  little CSEs (seeds 5 and 6) and the first catalog triples that give an AND and a constant wrap.
* **A timing sample** of the gate search: the wrap functions of the first 3,000 ordered triples of catalog parts
  (in `itertools.permutations` order). Seen there, as truth tables (a, b) = 00, 10, 01, 11: 0000 (1,688), 1010
  (353), 1111 (308), 1100 (288), 0101 (256), 0011 (41), 0110 (17), 1000 (17), 1001 (9), 1011 (7), 1101 (6),
  1110 (5), 0010 (3), 0100 (1), 0001 (1). Not seen: 0111 (OR). Predictions B1 to B3 are about the full search and
  were written knowing this sample.

## The law (Stage 1)

The nested engine makes two reference choices by "the smaller of two ticks": a little CSE's state 0 is its tick in
[0, L/2), and the coupling law places unit k against the smaller joint tick of units 0..k-1. Replace both by an
**anchor** choice (the tick at which the unit's first leaf with the top power of 2 is in state 0) and call the
difference a **wrap bit**: β_k for unit k's label, γ_k for the partial construct's tick.

* **Composition law.** The configuration (leaf states up to the root's free bit) is computed in pure GF(2) from the
  tree shape, the write bits and the wrap bits: inside every little CSE, a written child with bit 1 has its carrier
  leaves flipped (the Write Lemma); at unit k, if v2(L_k) ≤ v2(L_<k) unit k's carrier leaves flip by β_k ⊕ γ_k·[equal],
  otherwise the partial construct's carrier leaves flip by γ_k; then the node is normalised so its anchor leaf reads
  0 (`ncse.carry.predicted_config`).
* **Canonical map.** With every wrap bit 0 the map is affine (XOR-linear); a second, independent engine that makes
  every choice by the anchor (`ncse.carry.canonical_build`) realises it.
* **So every AND term comes from a wrap bit.** A wrap bit switches when a tick crosses the half-period, like a carry.
* **Half-circle law.** For a little CSE over fixed units, the anchor tick is τ(w) = τ0 + Σ w_i D_i (mod L) with
  D_i = CRT(T_i/2 − h_i mod T_i; 0 mod T_j, j ≠ i), from data sheets only; its label wrap is [τ(w) ≥ L/2].

## Stage 1 predictions (held-out trees)

Sample: seeds **23** (parts not repeated) and **29** (parts may repeat), 200 trees each, depth (2, 3, 4, 5)[k mod 4],
2 to 4 children per node, at most 12 parts: the Step 2 sampler (`random_tree2`) with new seeds. Every write pattern
of every tree.

| ID | Prediction | Pass if |
|---|---|---|
| A1 | Composition law exact | 0 mismatches over every pattern of all 400 trees |
| A2 | Canonical engine = composition law with wraps 0, and affine | 0 mismatches; ANF degree ≤ 1 in 400 of 400 trees |
| A3 | A tree has an AND term exactly when some wrap flip, as a function of the bits, is non-linear | 400 of 400 |
| A4 | Half-circle law for every non-root little CSE (bits below at 0, and at one random setting) | 0 mismatches |
| A5 | ANDs are more common deeper | share of trees with an AND at depth 5 > share at depth 2 |
| A6 | Overall share of trees with an AND | between 15% and 40% (Report 1: 11% at depths 2 to 4, 3 children max) |
| A7 | Highest ANF degree | at least one tree of degree 3, and no tree above degree 4 |
| A8 | Flat CSE control (each tree's leaves as one depth-1 CSE) | every wrap flip constant; ANF degree ≤ 1 in 400 of 400 |

## Stage 2: the gate toybox

**Gadget.** A gate core U (a little CSE over catalog parts; its own bits are the controls) under a host part in
V = [U, host]; V's own bit w writes the relation between U and the host (the target). If v2(host period) ≥ v2(L_U)
the core's label wrap flips that relation, so the target becomes **w ⊕ f(controls)**, with f = the core's wrap
function: the reversible (Toffoli) form of gate f. Coordinates are the Write Lemma's relative states, which the free bit
cannot change (`ncse/gates.py`).

**Search.** S2a: all 124,950 ordered triples of distinct catalog parts as cores (2 controls). S2b: a random sample
of 300,000 ordered quadruples of distinct parts (seed 3) as cores (3 controls). For each, the wrap function from data
sheets (half-circle law). **Selection:** for each function found, the core with the smallest L (ties: search order),
and the host = the smallest-period catalog part outside the core with v2(host period) ≥ v2(L_core) (ties: catalog
order). Selected gadgets are built and checked exhaustively.

| ID | Prediction | Pass if |
|---|---|---|
| B1 | OR exists as a core's wrap function | ≥ 1 triple in S2a |
| B2 | All 16 two-input functions exist | 16 of 16 in S2a |
| B3 | Share of triples whose wrap is AND-class (non-linear: odd number of 1s) | between 0.5% and 5% |
| B4 | Every selected gadget passes `verify_gadget`: controls identity, target = w ⊕ f up to a constant, f = the data-sheet prediction, no other non-linear row, reversible, configurations one to one | 100% |
| B5 | Absorption: each selected non-linear core under a host with v2(host) < v2(L_core) (smallest such, if any) shows no gate | 100% |
| B6 | Plane-by-plane check: every selected gadget's root roster, at every pattern, has exactly the 2 ticks the engine reports, by an independent CRT recomputation (`exact_ticks`), for gadgets with L ≤ 10^9 | 100% of those checked |
| B7 | Three-input gates in S2b: AND3, OR3, MAJ3 (majority) each exist | each ≥ 1 |
| B8 | A degree-3 three-input wrap function exists in S2b | ≥ 1 |
| B9 | MUX (a ? c : b) exists in S2b (a guess) | ≥ 1 |
| B10 | Composition: every selected 2-control gadget, used as a child inside 20 random bigger trees (depth 2 or 3, other children catalog parts or random little CSEs, seed 41), keeps its gate in its own coordinates for every write pattern (the Locality Theorem) | 100% |
| B11 | Every flattened gadget is a valid two-state part at every pattern | 100% |

A prediction that fails is reported as failed, with what was found. This file is not edited after it is committed;
corrections, if any, go in ERRATA.md.
