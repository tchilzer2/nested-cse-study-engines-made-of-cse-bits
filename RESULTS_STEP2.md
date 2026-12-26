# Step 2 results: bit conservation and the locality law are proved, and every test passes

**Study:** Nested CSE study: engines made of CSE bits · **Step 2** · **Date:** 2026-12-10 · **Idea:** Thomas Michael
Chilzer Jr. · **Proofs, tests and write-up:** Claude (Anthropic), AI contributor, directed and reviewed by the author

**Score: 8 of 8 predictions passed.** The theorems, the proof plan and the predictions were committed before the test
script existed (PREDICTIONS_STEP2.md, commit 9176c99). The full proofs are in PROOFS_STEP2.md.

## What is now proved

* **The Two-State Theorem.** Any configuration of two-state parts has 0 or 2 joint ticks, half a period apart. Exactly
  2^(n−1) · L offset vectors are two-state, and up to translation the two-state configurations match the state pairs
  {s, s ⊕ c} one to one: 2^(n−1) of them.
* **The Write Lemma.** In any CSE, a write flips exactly the written part's state relative to the first carrier (the identity
  write matrix Phase 5 measured).
* **The Decomposition Lemma.** Inside a nested build, the parts of a little CSE U always read S_U or S_U ⊕ c_U.
* **The Locality Theorem.** The configuration inside a little CSE depends only on its own subtree's bits.
* **The Bit Conservation Theorem.** n parts give n − 1 bits under any nesting, and the write patterns reach every one
  of the 2^(n−1) two-state configurations exactly once, the same set as the flat CSE.

The proofs hold for any depth, any number of children, repeated parts and either labelling rule.

## Scores

| # | Test | Predicted | Result | Pass |
|---|---|---|---|---|
| B1 | The Pairwise Rule on 20,000 random offset vectors over 2 to 6 parts (10,000 uniform, 10,000 one offset away from a two-state configuration): the pairwise rule against the exact joint ticks by the generalized CRT | agree in 100%; 0 or 2 joint ticks always | agree in 20,000 of 20,000; 0 or 2 joint ticks in 20,000 of 20,000 (6,750 two-state) | yes |
| B2 | The Two-State Theorem by full enumeration of every offset vector of 6 part sets, joint ticks counted by brute force over every t | exactly 2^(n−1) · L two-state, all others 0 | exact in 6 of 6 (table below) | yes |
| B3 | The Write Lemma in every little CSE of the new sample, from the all-zero and a random base write, with zero and random inner bits, checked with the engine's own coupling (Construct, direct mode) | each write flips exactly the written child's relative state: 100% | 12,820 of 12,820 writes two-state and flipping exactly one relative state | yes |
| B4 | The Decomposition Lemma at every build and every little CSE of the new sample, both labelling rules | 100% | 0 mismatches in 1,347,576 checks per rule | yes |
| B5 | The Locality Theorem on the new sample, both rules | 100% of trees | 400 of 400 trees under each rule | yes |
| B6 | The Bit Conservation Theorem on the new sample, both rules | 100% of trees | 400 of 400 trees under each rule | yes |
| B7 | Corollary (one free bit) on the new sample | 100% of trees | 400 of 400 trees under each rule | yes |
| B8 | B3 to B7 on trees with repeated parts | 100% | 99 of 99 trees with a repeated part pass every test, under both rules | yes |

**B2 in detail** (`results/S2_results.json`)

| Parts | L | Offset vectors | Two-state (predicted 2^(n−1) · L) | With 0 joint ticks |
|---|---|---|---|---|
| pair_7_19, inner_7_97_17 | 288 | 1,728 | 576 (576) | 1,152 |
| pair_7_19, triple_17_19_97 | 288 | 5,184 | 576 (576) | 4,608 |
| inner_7_97_17, triple_17_19_97 | 288 | 27,648 | 576 (576) | 27,072 |
| triple_17_19_97, quad_17_19_97_193 | 576 | 165,888 | 1,152 (1,152) | 164,736 |
| pair_7_19, inner_7_97_17, triple_17_19_97 | 288 | 497,664 | 1,152 (1,152) | 496,512 |
| pair_7_19, inner_7_97_17, triple_17_19_97, quad_17_19_97_193 | 576 | 286,654,464 | 4,608 (4,608) | 286,649,856 |

No vector in any set had a number of joint ticks other than 0 or 2.

## The new sample

`experiments/s2_tests.py`: 400 trees not used in Report 1. Seed 17: 200 trees without repeated parts. Seed 19: 200
trees in which a part may appear more than once; 99 of them contain a repeat. Depth 2, 3, 4 and 5, 100 trees each;
2 to 4 children per node; at most 12 parts. Every tree was built for every write pattern under both labelling rules.
B1 and B3 use random draws from `random.Random(20261210)` and per-tree seeds; everything is in the script.

## Run record

* The predictions were committed and pushed (9176c99) before `s2_tests.py` was written.
* One smoke run on seed 1 (8 trees, B1 with 500 vectors, B2 on the two smallest sets) checked that the script runs. It
  is not scored and is kept as `results/S2_smoke_results.json`. All its checks passed. The only change to the script
  after it was the removal of one unused placeholder line.
* The scored run took 247 seconds. Results: `results/S2_results.json` (all scores) and `results/S2_trees.jsonl` (every
  tree's structure and its per-test results). `experiments/verify_step2.py` checks every number in this file against
  them.

## What this means

Report 1 found five laws in 300 trees. Two of them, bit conservation and locality, together with the free bit, are now
theorems. The fourth, the local time law, is the Phase 5 law for silent bits applied inside each little CSE, so it
holds by the same argument. The fifth observation, the AND terms, is now located: the proof of the Bit Conservation Theorem shows the
only places where a product of bits can enter, namely each little CSE's choice of state-0 tick and its parent's
coupling offsets. Step 3 tests that with predictions written first.

## Credit: new and borrowed

New here: the proofs listed in PROOFS_STEP2.md ("Credit" section) and these tests. Borrowed: Theorem 2 (Thomas's), the
Phase 4 coupling law, the Phase 5 measurement of the identity write matrix, and the generalized CRT.
