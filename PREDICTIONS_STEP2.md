# Step 2: predictions and proof plan (written before any Step 2 test)

**Study:** Nested CSE study: engines made of CSE bits · **Step 2:** prove bit conservation and the locality law ·
**Written:** 2026-12-10, committed to git before the test script is run on the scored sample · **Idea:** Thomas
Michael Chilzer Jr. · **Theorems, proofs and tests:** Claude (Anthropic), AI contributor, directed by the author

Report 1 observed five laws in all 300 trees but proved none of them. This step states them as theorems, gives the
proof plan below, and tests every lemma the proofs use on a **new** sample that is wider, deeper and less tidy than
Report 1's (repeated parts allowed, up to 4 children per node, depth up to 5). A theorem that is right must pass
every test at 100%; one failure anywhere refutes the lemma it tests, and that will be reported.

## Setting and notation

* Every part P_i has an even period T_i and exactly two admissible ticks, a_i and a_i + T_i/2 (Theorem 2, Thomas's).
  At construct tick t a part placed at offset o_i is in state s_i = 0 when t + o_i ≡ a_i, and s_i = 1 when
  t + o_i ≡ a_i + T_i/2 (mod T_i).
* A *configuration* is an offset vector (o_1, ..., o_n), o_i mod T_i. Its joint ticks are the t mod L = lcm(T_i) at
  which every part is admissible. Two configurations that differ by a common time shift t (o_i → o_i − t for all i)
  are the *same up to translation*.
* v2(x) is the exponent of 2 in x. The *top* parts are those with v2(T_i) = v2(L); c is the 0/1 vector marking them
  (the carrier vector). g_ij = gcd(T_i, T_j).

## Theorems to prove

**The Pairwise Rule.** For two parts i, j: T_i/2 ≡ g_ij/2 (mod g_ij) when v2(T_i) ≤ v2(T_j), and T_i/2 ≡ 0
(mod g_ij) when v2(T_i) > v2(T_j). Let d_ij = (a_i − o_i) − (a_j − o_j) mod g_ij. A state vector s has a joint tick
exactly when, for every pair, d_ij ≡ (s_j[T_j/2] − s_i[T_i/2]) (mod g_ij), where [T/2] is T/2 reduced mod g_ij.
So each pair either rules the configuration out (d_ij ∉ {0, g_ij/2}) or gives one GF(2) equation:
s_i ⊕ s_j fixed when v2(T_i) = v2(T_j); s_i fixed when v2(T_i) < v2(T_j). Each solvable s gives exactly one joint tick
mod L (generalized CRT: pairwise consistency is necessary and sufficient).

**The Two-State Theorem (two states or none; the count).** Every configuration of two-state parts has 0 or 2 joint ticks. When it
has 2, they are t and t + L/2, and the states at t + L/2 are those at t flipped on exactly the top parts. The
configurations with 2 joint ticks, up to translation, correspond one-to-one to state vectors s up to s ⊕ c: there are
exactly 2^(n−1) of them. Counting offset vectors directly: exactly 2^(n−1) · L of the T_1 · ... · T_n offset vectors
are two-state, and all the others have no joint tick.

*Plan:* by the Pairwise Rule, every non-top part i has a pair with a top part j where v2(T_i) < v2(T_j), which fixes s_i; every
two top parts fix s_i ⊕ s_j. So a consistent system has exactly the solutions {s, s ⊕ c}. Conversely every s is
realised: put o_i = a_i + s_i T_i/2, which makes t = 0 a joint tick. (s, t) and (s', t') give the same offset vector
exactly when t' − t ≡ 0 (mod L/2) and s' = s or s ⊕ c accordingly, which gives the count 2^n · L / 2.

**The Write Lemma (a write flips one relative state).** In a CSE (flat, or one little CSE over its children), writing part i
moves its offset by h_i = G_i/2, G_i = gcd(T_i, lcm of the others). The configuration stays two-state, and the state
of part i relative to the first carrier flips while every other relative state stays the same.

*Plan:* h_i ≡ g_ij/2 (mod g_ij) exactly when v2(g_ij) = v2(G_i), and ≡ 0 otherwise. Going through the cases of
the Pairwise Rule for a non-top i and for a top i shows that the shift flips exactly the equations that contain s_i, and in
the same direction.

**The Decomposition Lemma.** In a nested build, take a little CSE U with internal state vector S_U (the states of its
parts at the tick U counts as its state 0, which depends only on U's own subtree bits and the labelling rule) and
carrier vector c_U. At any root tick, the states of the parts inside U equal S_U ⊕ σ_U · c_U, where σ_U is U's state
as one unit in the CSE directly above it.

*Plan:* U's other tick is its state-0 tick + L_U/2, which flips exactly c_U (the Two-State Theorem inside U).

**The Locality Theorem.** The configuration inside a little CSE U, up to its own free bit (S_U up to c_U), depends only
on the bits of U's subtree. Bits outside U's subtree never change it.

*Plan:* by the Decomposition Lemma an outer bit can only change σ_U, or σ of a CSE further up. The root's (or any ancestor A's) carrier
vector restricted to U is either c_U (when v2(L_U) = v2(L_A)) or all zero, so every outer change flips U's parts by
c_U or not at all.

**The Bit Conservation Theorem.** A nesting tree over n parts holds n − 1 bits, every write pattern is two-state, and
the map from write patterns to configurations up to translation is one-to-one onto all 2^(n−1) two-state
configurations of those parts, the same set the flat CSE reaches.

*Plan:* induction on the tree. Bits: a node with k children adds k − 1 to its children's bits, and the parts' counts
add up to n − 1. Validity: the coupling law makes each pair of children consistent (the Pairwise Rule, the Two-State Theorem), and writes
keep it so (the Write Lemma). One-to-one: the root's configuration up to c gives each child's S_U up to c_U (the Decomposition Lemma), hence
the child's bits (induction), hence S_U itself, hence every σ_U, hence the node's own bits (the Write Lemma). Onto: a
one-to-one map from 2^(n−1) write patterns into a set of 2^(n−1) configurations (the Two-State Theorem) is onto.

**Corollary (one free bit).** At every write, reading at X + L/2 flips exactly the top parts (the Two-State Theorem).

## Tests and predictions

New sample (`experiments/s2_tests.py`), not used in Report 1: seeds 17 and 19, 200 trees each, depth 2 to 5, 2 to 4
children per node, at most 12 parts. Seed 17 draws parts without repeats; seed 19 allows the same part to appear
more than once in a tree. Each tree is built for every write pattern under both labelling rules.

| # | Tests | Prediction |
|---|---|---|
| B1 | The Pairwise Rule on random configurations: 20,000 offset vectors over random sets of 2 to 6 parts, half uniform, half one offset away from a two-state configuration. The rule's verdict (solvable state classes) against the exact joint ticks by the generalized CRT | agree in 100%; every vector has 0 or 2 joint ticks |
| B2 | The Two-State Theorem by full enumeration: every offset vector of 6 small part sets (2 to 4 parts) | exactly 2^(n−1) · L two-state, all others with 0 joint ticks, in all 6 |
| B3 | The Write Lemma in every little CSE of the new sample | every single write flips exactly the written child's relative state: 100% |
| B4 | The Decomposition Lemma at every build of the new sample, for every little CSE and both labelling rules | parts inside U = S_U ⊕ σ_U c_U: 100% |
| B5 | The Locality Theorem on the new sample, both rules | no outer bit changes S_U up to c_U: 100% of trees |
| B6 | The Bit Conservation Theorem on the new sample, both rules | n − 1 bits, all two-state, 2^(n−1) distinct configurations, the same set as the flat CSE: 100% of trees |
| B7 | Corollary on the new sample | carrier vector fixed and equal to the top parts: 100% of trees |
| B8 | Repeated parts (seed 19) | B3 to B7 hold with repeats as without: 100% |

The proofs will be written out in full in PROOFS_STEP2.md, and the scores in RESULTS_STEP2.md. A prediction that
fails stays in this file as written.
