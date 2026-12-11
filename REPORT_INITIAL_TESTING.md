# Nested CSE study: engines made of CSE bits

## Report 1: initial testing

**Idea:** Thomas Michael Chilzer Jr. · **Engine, experiments and report:** Claude (Anthropic, Claude Opus 5.5), AI
contributor, directed and reviewed by the author · **Date:** 2026-12-10 · **Version:** v0.1.0 · **DOI:** [10.5281/zenodo.25096177](https://doi.org/10.5281/zenodo.25096177) (all versions: [10.5281/zenodo.25096176](https://doi.org/10.5281/zenodo.25096176))

**Status: exploratory.** No predictions were written down before these runs. This report is a first look, meant to
find out whether the idea works and what is worth testing properly. From the next step on, every test is
pre-registered: predictions are committed to git before the run.

---

## 1. Summary

The Chilzer State Engine (CSE) gains one write bit for every part after the first. Thomas asked whether an engine
could be built whose bits are themselves little CSEs. It can. In this study each little CSE is written with its own
bits, flattened into one two-state part, and coupled by the CSE above it. The nesting can go as deep as wanted.

The engine was run on 300 random nesting trees of the 51 certified parts, 2 to 4 levels deep, every write pattern
(101,296 builds in all), against a flat CSE over the same parts.

| | Result |
|---|---|
| Validity | Every write pattern of every tree is two-state. 30 trees were rechecked plane by plane with the generalized CRT: 30 of 30 agree. |
| Bits | A tree with n parts holds n − 1 write bits, the same as the flat CSE (300 of 300). Nesting adds no bits. |
| Configurations | The nested engine reaches exactly the same 2^(n−1) configurations as the flat CSE, each from a different write (300 of 300). |
| Locality | A bit outside a little CSE never changes the relations inside it (300 of 300 trees). |
| Time | 548 bits move the output tick, against 163 in the flat CSE: 3.4 times as many. Distinct output ticks: 1,670 against 488. |
| Local time law | A bit moves its little CSE's tick exactly when the written child's period does not divide the lcm of its siblings' periods (1,928 of 1,928 bits). |
| Shapers | 6 trees hold 3-bit ordered shapers (9 shapers in all, all 9 rechecked by the CRT). The flat CSE has none on the same parts. |
| Algebra | The flat CSE combines bits only by XOR (300 of 300 trees). The nested engine adds AND terms in 33 trees (11%), more often deeper: 3%, 16%, 21% at depths 2, 3, 4. |

## 2. Background: how the CSE gains a bit

The definitions are those of the Rotational Relationship Lab, parts 1 to 3, and CQBlocks.

* A **plane** is a full-reptend prime p in base 10 with a dial d. At tick t its remainder is r = 10^(t + d) mod p, and
  it has period m = p − 1. It *Hits* when 3 divides p + r.
* A **part** is a roster of planes with exactly two admissible ticks (ticks at which every plane Hits) in its period
  T = lcm of the plane periods. By Theorem 2 (Thomas's) the two ticks are a and a + T/2. A part is a two-state unit:
  state 0 at a, state 1 at a + T/2. The catalog holds 51 certified parts, with T from 18 to 696,729,600
  (`results/E0_parts_catalog.json`).
* A **CSE** couples parts by the coupling law: part i sits at an offset o_i, chosen so the construct keeps exactly two
  admissible ticks, X and X + L/2, with L = lcm of the part periods.
* **Writing.** The first carrier (the first part whose period has the top power of 2 of L) is fixed. Every other
  part i can be written: its offset moves by h_i = gcd(T_i, lcm of the other periods)/2. The construct stays
  two-state and part i's state flips relative to the rest. So n parts give **n − 1 write bits**. The read phase (X or
  X + L/2) is one more, free bit, chosen by the Auxiliary Control.
* **Outputs.** The *pattern* (the state of every part at X) and the *tick* X. Writing bit i moves X by Δ_i (mod L/2).
  Δ_i = 0 exactly when T_i divides the lcm of the other periods, and the bit is then a *silent store* (Phase 5).

## 3. The nested engine

**Definition.** A *nesting tree* has catalog parts at its leaves. Every internal node is a CSE over its children (a
*little CSE*); the root is the *big CSE*. A node with k children owns k − 1 write bits.

**Build order (bottom-up).** Each child is built first and flattened into one roster: the planes of all its parts,
each dial raised by that part's offset. The flattened child has period L_child and two ticks, so it is a two-state
part. The node then forms its own CSE over these rosters. The coupling-law base offsets are computed from the
children's ticks *as they stand after their own writes*. The node is written in direct mode with its own bits and is
flattened in turn. Code: `ncse/nested.py`.

**Bit order.** The bits of a tree are listed depth-first: every child's bits first, then the node's own bits, in the
CSE's `written` order.

**Labelling rule.** When a node couples a child, it needs to know which of the child's two ticks counts as the
child's state 0. The default rule is the CSE toolkit's own: the smaller tick. A second rule, *first-unit*, takes the
tick at which the child's first part is in state 0. Section 6.4 compares the two.

### Worked example (seed 11, tree 86)

| Part | Catalog name | T |
|---|---|---|
| A | inner6_19_29_109_337_379_1297 | 9,072 |
| B | inner6_19_29_109_181_379_541 | 3,780 |
| C | inner6_19_29_61_109_379_1621 | 11,340 |
| D | inner6_17_61_97_181_433_541 | 4,320 |
| E | quad_17_19_97_193 | 576 |

Tree: big CSE over [little CSE (AB)C, little CSE DE], where (AB)C is a little CSE over [little CSE AB, part C].

| Bit | Owner | Writes | Period of owner | Moves the root tick? |
|---|---|---|---|---|
| 0 | little CSE AB | B (A is the carrier) | 45,360 | yes, by 9,072 |
| 1 | little CSE (AB)C | C | 45,360 | no: 11,340 divides 45,360 (silent store) |
| 2 | little CSE DE | D (E is the carrier) | 8,640 | yes, by 45,360 |
| 3 | big CSE | (AB)C (DE is the carrier) | 181,440 | yes, by 21,600 |

Driven as a 3-bit number (bit 0 lowest, then bit 3, then bit 2), the three time bits put 8 input levels at ticks
9,017, 18,089, 30,617, 39,689, 54,377, 63,449, 75,977 and 85,049 of the half-period 90,720. That is 0.10 to 0.94 of
the half-period, always rising. This is the widest of the nine shapers found (Section 6.3).

## 4. Methods

### 4.1 Sample

`experiments/common.py: sample_trees()`. 300 trees: 100 for each seed 7, 11, 13 (Python `random.Random(seed)`).
Tree k of a seed has depth (2, 2, 3, 4)[k mod 4], so 150 trees at depth 2, 75 at depth 3 and 75 at depth 4. Every
internal node has 2 or 3 children (uniform); a child of a node above depth 1 is a part, not a subtree, with
probability 0.2. Parts are drawn without repeats within a tree. When k mod 5 = 0 the parts come from the small pool
(the 42 parts with T ≤ 20,000), otherwise from all 51. Trees have at most 11 parts (12 at depth 4). All 51 parts
appear somewhere in the sample. Trees have 3 to 12 parts, up to 11 bits, and periods L from 12,960 to about
1.02 × 10^12. The exact structure of every tree is stored in `results/E1_trees.jsonl` (field `spec`), so no result
depends on re-running the random generator.

### 4.2 What is computed for each tree (E1)

Every write pattern b ∈ {0,1}^nb is built with the nested engine and, separately, with a flat CSE over the same parts
in the same order (all n − 1 flat bits enumerated). For each build: the root tick X (mod L/2), the period L, and the
state of every part at X. All of it is stored, nested and flat, in `results/E1_tables.jsonl.gz`.

* **Validity (S1).** The engine computes ticks from data sheets (CRT of two-tick units). For the 30 depth-2
  small-pool trees, every build's root roster was recomputed plane by plane with the generalized CRT
  (`common.exact_ticks`), independently of the data-sheet math. The test suite also enumerates every tick of a
  4-part tree's period (L = 5,184) by brute force.
* **Configuration (S2).** The vector of part states at X, taken up to the free bit: s and s XOR c count as the same
  configuration, where c (the *carrier vector*) marks the parts that flip between X and X + L/2.
* **Locality (S3).** For every little CSE u and every bit i outside u's subtree: does flipping i ever change u's
  internal configuration (the states of u's parts, up to u's own carrier vector)?
* **Algebra (S4).** The configuration relative to the first carrier (carriers flipped so that the first carrier reads
  0) as a map from bits to {0,1}^n. Its algebraic normal form over GF(2) is computed exactly by the Möbius
  transform. Degree 1 means XOR-linear. Every monomial of degree ≥ 2 (an *AND term*) is recorded, with the little
  CSEs that own its bits.
* **Time (S5).** A bit is a *root time bit* if writing it alone (other bits 0) moves the root tick X. It is a *local
  time bit* if writing it alone moves the tick of the little CSE that owns it.
* **Shapers (S6).** Three bits and an order are an *ordered shaper* when the 8 levels 0 to 7, written in plain binary
  (bit = 1 means written), give 8 strictly increasing root ticks with every other bit 0. Every 3-bit subset and every
  order were checked (at most 165 subsets, so the search is complete).

### 4.3 Follow-up experiments

* **E2** rechecks every shaper found in E1, plane by plane with the generalized CRT, and records its steps, whether
  it is additive, its span and its smallest gap.
* **E3** tests the local time law inside every little CSE of the 300 trees.
* **E4a** rebuilds all 300 trees under the first-unit labelling rule. **E4b** is a control: the node above couples
  its children at the offsets of the all-zero inner write and does not re-couple after inner writes.

## 5. Results by test

| Test | Result | File |
|---|---|---|
| S1 validity | 300 of 300 trees two-state at every write; CRT recheck 30 of 30 | E1_summary.json |
| S2 bits | n − 1 = flat bits in 300 of 300; same L in 300 of 300 | E1_summary.json |
| S2 configurations | 2^(n−1) distinct configurations, the same set as the flat CSE, in 300 of 300 | E1_summary.json |
| S2 free bit | The carrier vector is the same at every write and marks exactly the parts with the top power of 2: 300 of 300 | E1_summary.json |
| S3 locality | 0 leaks in 300 trees | E1_trees.jsonl |
| S4 flat CSE | XOR-linear in 300 of 300 trees | E1_summary.json |
| S4 nested | 267 linear, 32 of degree 2, 1 of degree 3; 36 AND terms in 33 trees | E1_summary.json |
| S5 time | 548 root time bits nested against 163 flat (of 1,928 bits); more in 220 trees, fewer in 0; 1,670 distinct ticks against 488 | E1_summary.json |
| S5 local time | 784 local time bits | E1_summary.json |
| S6 shapers | 6 trees nested, 0 flat | E1_summary.json |
| E2 | 9 shapers in 6 trees; 9 of 9 pass the CRT recheck; 7 additive, 2 not | E2_shapers.json |
| E3 | 1,928 of 1,928 bits obey the local time law; 784 move | E3_local_time_law.json |
| E4a | AND terms in 24 trees under the first-unit rule (33 under the default; 16 under both); validity, configuration set and locality hold in 300 of 300 | E4_rules.json |
| E4b | Frozen coupling keeps every write two-state in 50 of 300 trees; 17,276 of 101,296 writes (17%) stay two-state | E4_rules.json |

**By depth**

| Depth | Trees | Bits | Root time bits, nested | Root time bits, flat | Trees with an AND | Trees with a shaper |
|---|---|---|---|---|---|---|
| 2 | 150 | 697 | 218 (31%) | 85 (12%) | 5 (3%) | 1 |
| 3 | 75 | 564 | 166 (29%) | 39 (7%) | 12 (16%) | 5 |
| 4 | 75 | 667 | 164 (25%) | 39 (6%) | 16 (21%) | 0 |

**By seed (consistency)**

| Seed | Bits | Root time bits, nested | Root time bits, flat | Trees with an AND | Trees with a shaper | Locality clean |
|---|---|---|---|---|---|---|
| 7 | 599 | 174 | 55 | 10 | 3 | 100 of 100 |
| 11 | 684 | 197 | 58 | 12 | 3 | 100 of 100 |
| 13 | 645 | 177 | 50 | 11 | 0 | 100 of 100 |

![Share of write bits that move the output tick](charts/C1_time_bits_by_depth.png)

## 6. Relationships between levels

### 6.1 Laws that held in every tree

These were observed in all 300 trees. They are not yet proved.

1. **Conservation.** Bits = parts − 1 at any depth. The nested engine and the flat CSE reach the same 2^(n−1)
   configurations. Nesting is a new way of addressing the same states.
2. **Same period.** L = lcm of all the part periods, as in the flat CSE.
3. **One free bit.** At every write, reading at X + L/2 flips exactly the parts whose period carries the top power of
   2 of L.
4. **Locality.** The relations inside a little CSE depend only on its own subtree's bits. Bits further up move the
   little CSE as a whole and never reach inside it.
5. **Local time law.** Bit i of a little CSE moves that little CSE's tick exactly when the written child's period does
   not divide the lcm of its siblings' periods. This is the Phase 5 law applied inside each little CSE, counting only
   its siblings. A little CSE has fewer neighbours than the flat CSE, so fewer of its bits are silent. That is the
   source of the gain in time bits.

### 6.2 AND terms

The flat CSE is XOR-linear in every tree. The nested engine has AND terms in 33 trees. Their 36 terms sit as follows:
9 join two bits of the same little CSE, 17 join a little CSE and one of its descendants, 9 join two siblings, and 1
(in seed 11, tree 58) joins three bits: two siblings and their parent. No term joins two little CSEs that are neither
siblings nor in one line of descent. Every one of the 36 terms contains a local time bit.

![AND terms by depth under the two labelling rules](charts/C2_and_terms_by_depth.png)

### 6.3 Shapers

| Seed, tree | Depth | Bits | L | Order (owners) | Steps (ticks) | Additive | Span of L/2 | Smallest gap of L/2 |
|---|---|---|---|---|---|---|---|---|
| 11, 86 | 3 | 4 | 181,440 | 0, 3, 2 (AB, big, DE) | 9,072; 21,600; 45,360 | yes | 0.838 | 0.100 |
| 7, 30 | 3 | 6 | 181,440 | 2, 3, 4 | 8,736; 18,144; 36,288 | yes | 0.696 | 0.096 |
| 7, 30 | 3 | 6 | 181,440 | 0, 3, 4 | 4,032; 18,144; 36,288 | yes | 0.644 | 0.044 |
| 7, 30 | 3 | 6 | 181,440 | 0, 2, 4 | (not additive) | no | 0.548 | 0.044 |
| 7, 30 | 3 | 6 | 181,440 | 0, 2, 3 | (not additive) | no | 0.348 | 0.044 |
| 7, 58 | 3 | 10 | 455,051,520 | 4, 1, 5 | 9,646,560; 22,351,140; 113,762,880 | yes | 0.641 | 0.042 |
| 11, 42 | 3 | 10 | 6,370,721,280 | 9, 4, 0 | 55,883,520; 223,461,504; 893,852,064 | yes | 0.368 | 0.018 |
| 7, 34 | 3 | 9 | 113,762,880 | 0, 1, 8 | 8,640; 18,720; 7,983,360 | yes | 0.141 | 0.0002 |
| 11, 33 | 2 | 5 | 111,767,040 | 0, 1, 2 | 4,320; 18,144; 18,627,840 | yes | 0.334 | 0.0001 |

Two of the nine shapers are not additive: their 8 ticks cannot be written as X0 plus a sum of three fixed steps. In
an additive engine such as the flat CSE (X = X0 + Σ b_i Δ_i mod L/2) this cannot happen. These two exist because
nesting bends the time map.

![The nine verified shapers](charts/C3_shapers.png)

### 6.4 The labelling rule and the coupling order

* Under the first-unit rule, AND terms appear in 24 trees instead of 33; 16 trees have them under both rules.
  Validity, the configuration set and locality hold under both rules in all 300 trees. The rule decides which trees
  have ANDs; it does not remove them.
* With frozen coupling, every write stays two-state in only 50 of 300 trees, and 83% of all writes fail. The node
  above must couple again after its children are written. The bottom-up build order is part of the engine's
  definition.

## 7. What is new and what is borrowed

The idea of an engine whose bits are little CSEs is Thomas's. Claude built the engine and ran the tests.

**Borrowed from earlier work:**

* The planes, the Hit rule, the parts and their certificates come from the node research, which rests on Theorem 2
  (Thomas's; DOI 10.5281/zenodo.24639104).
* Nodes of nodes stay two-state: the Phase 4 coupling and nesting laws (Rotational Relationship Lab part 1, DOI
  10.5281/zenodo.24737534).
* The CSE: direct addressing, the affine tick law, silent bits (Δ_i = 0 iff T_i divides the lcm of the others) and
  the Auxiliary Control (part 2, DOI 10.5281/zenodo.24791734).
* A coupled construct flattens into one part, "parts of parts are parts" (CQBlocks, DOI 10.5281/zenodo.24908937).
* The finding that the flat catalog has no plain-binary 3-bit ordered shaper (Phase 6, E41), confirmed for flat
  engines of a host and two blocks in CSE Applied Part 1b (DOI 10.5281/zenodo.25067203, corrected in v0.2.1), which
  found 165 shapers that need one or two inputs coded in reverse.

**New in this study:**

1. Writable nesting: each little CSE keeps its own write bits. CQBlocks built its clocks only at the all-zero write.
2. Bit conservation and configuration identity between nested and flat engines.
3. The locality law.
4. The local time law, and through it the 3.4-fold gain in time bits.
5. Plain-binary 3-bit ordered shapers, including two non-additive ones.
6. AND terms in the configuration map, with their placement in the tree and their growth with depth.
7. The labelling-rule and coupling-order results (E4).

These were not found in the literature yet; a search is still needed.

## 8. Limits and threats to validity

* **Exploratory.** Nothing here was pre-registered. The numbers are first measurements, to be confirmed by
  pre-registered tests.
* **Simulation from data sheets.** Large trees rely on the CSE data-sheet math, which Phase 5 and CQBlocks checked
  against built constructs. Independent plane-by-plane CRT checks cover 30 trees and the 9 shapers. Brute-force
  enumeration covers one 4-part tree (test suite).
* **Not proved.** Bit conservation, locality and the local time law are observed in 300 trees, not proved.
* **Where the AND comes from is open.** Every AND term contains a local time bit, which points to a carry: a little
  CSE's tick wrapping past L/2 changes how the node above sees it. This is a lead, not a tested explanation.
* **Sample.** Random trees with 2 or 3 children per node, at most 12 parts, no repeated part, depths 2 to 4. Trees with
  repeated parts, wider nodes, deeper nesting or the 200 CQBlocks as children are untested.
* **Correction during the analysis.** In the first exploratory pass, the code that removes the free bit flipped every
  part instead of only the carriers. That overstated the AND count (20 of 60 trees instead of 8 of 60 in that pass).
  It was found and fixed before any number in this report was produced. Every number here comes from the corrected
  code in this repository.
* **No hardware, no qubit savings.** A nested tree uses the same planes as its flat CSE. A quantum version is no
  smaller (CQBlocks E5: at least 29 qubits for exact simulation of a block).

## 9. Next steps

The author decided (2026-12-10) to take this on as a thorough investigation, with every test pre-registered. The next
two steps are:

1. **Prove bit conservation and the locality law** from the coupling law and the CRT, and test any lemma the proof
   needs.
2. **Pin down the AND:** test the carry explanation with predictions written first, then try to place an AND on two
   chosen bits.

Later steps: a targeted search for nested shapers, including 4-bit ones; the 200 CQBlocks as little CSEs.

## 10. Reproduce

```
pip install numpy matplotlib
python experiments/run_all.py
```

`run_all.py` runs E0 to E4, draws the charts, runs the tests and checks every number in this report against the
result files (`experiments/verify_report.py`). It then writes `results/run_log.txt` with the environment, the time
of each step and a SHA-256 of every result file. A full run takes about 3 minutes on a desktop PC.

## 11. Files

| Path | What it is |
|---|---|
| `ncse/nested.py` | The nested engine: Tree, build order, flattening, labelling rule |
| `ncse/lab/` | The CSE toolkit, vendored unchanged apart from path roots (from CQBlocks v1.0.0, itself from Rotational Relationship Lab part 2 @ 1e1d011) |
| `data/` | Node certificates and the part 1 E30 inner nodes, read by the parts catalog |
| `experiments/common.py` | Tree sampling, per-write tables, GF(2) algebra, shaper search |
| `experiments/e0_catalog.py` | E0: the 51 part data sheets |
| `experiments/e1_study.py` | E1: tests S1 to S6 on 300 trees |
| `experiments/e2_shapers.py` | E2: CRT recheck of every shaper |
| `experiments/e3_local_time_law.py` | E3: the local time law |
| `experiments/e4_rules.py` | E4: labelling rule and frozen coupling |
| `experiments/charts.py` | The three charts |
| `experiments/verify_report.py` | Checks the numbers in this report against `results/` |
| `experiments/run_all.py` | Runs everything and writes the run log |
| `tests/test_nested.py` | 8 tests, including a brute-force enumeration |
| `results/E0_parts_catalog.json` | Part data sheets |
| `results/E1_trees.jsonl` | One record per tree: structure, every measure, AND terms, time bits, shaper examples |
| `results/E1_tables.jsonl.gz` | Every write pattern of every tree, nested and flat: bits, tick, part states |
| `results/E1_summary.json` | Totals, by depth and by seed |
| `results/E2_shapers.json`, `E3_local_time_law.json`, `E4_rules.json` | Follow-up results |
| `results/run_log.txt` | Environment, timings, SHA-256 of every result |
| `charts/` | C1 to C3 |

## 12. Credit, license, citation

Idea and direction: Thomas Michael Chilzer Jr. Engine, code, experiments and this report: Claude (Anthropic), AI
contributor, directed and reviewed by the author. See CONTRIBUTIONS.md.

Code: PolyForm Noncommercial 1.0.0. Documents, results, data and charts: CC BY-NC 4.0. Both carry the Stewardship &
Peace Clause (LICENSE.md, LICENSE-DOCS.md, STEWARDSHIP.md). Cite with CITATION.cff.

Contact: https://github.com/tchilzer2 · tchilzer2@gmail.com · Discord: lightsoldier1779 (community server:
https://discord.gg/TWa6tRzSux)
