# Step 2: proofs of bit conservation and the locality law

**Study:** Nested CSE study: engines made of CSE bits · **Step 2** · **Date:** 2026-12-10 · **Idea:** Thomas Michael
Chilzer Jr. · **Proofs:** Claude (Anthropic), AI contributor, directed and reviewed by the author

The statements and the proof plan were committed before any test, in PREDICTIONS_STEP2.md (commit 9176c99). This file
writes the proofs out in full. The tests of every lemma are scored in RESULTS_STEP2.md.

## Setting

* Part i has an even period T_i and exactly two admissible ticks, a_i and a_i + T_i/2 mod T_i (Theorem 2, Thomas's,
  DOI 10.5281/zenodo.24639104). Every plane period p − 1 is even, so every part period is even.
* A configuration places part i at offset o_i (mod T_i). At construct tick t, part i is admissible when
  t + o_i ≡ a_i + s_i T_i/2 (mod T_i) for s_i ∈ {0, 1}, and s_i is then its state. A *joint tick* is a t mod
  L = lcm(T_1, ..., T_n) at which every part is admissible.
* v2(x) is the exponent of 2 in x; τ = v2(L). Part i is *top* when v2(T_i) = τ; at least one part is top. c is the
  0/1 vector of the top parts. g_ij = gcd(T_i, T_j), which is even.
* ⊕ is XOR, applied position by position to 0/1 vectors.

**Ore's theorem (the generalized Chinese remainder theorem).** The system t ≡ r_i (mod T_i), i = 1..n, has a solution exactly
when r_i ≡ r_j (mod g_ij) for every pair, and then the solution is unique mod L. (Standard; see O. Ore, "The general
Chinese remainder theorem", Amer. Math. Monthly 59 (1952) 365–370.)

## The Pairwise Rule

**(a)** T_i/2 ≡ g_ij/2 (mod g_ij) when v2(T_i) ≤ v2(T_j), and T_i/2 ≡ 0 (mod g_ij) when v2(T_i) > v2(T_j).

*Proof.* Write T_i = g_ij · m with m an integer. Then T_i/2 = (g_ij/2) · m. If m is odd, T_i/2 − g_ij/2 =
(g_ij/2)(m − 1) is a multiple of g_ij. If m is even, T_i/2 is a multiple of g_ij. And m is odd exactly when
v2(T_i) = v2(g_ij) = min(v2(T_i), v2(T_j)), that is, when v2(T_i) ≤ v2(T_j). ∎

**(b)** Let d_ij = (a_i − o_i) − (a_j − o_j) mod g_ij. A state vector s ∈ {0,1}^n belongs to a joint tick exactly
when, for every pair i < j:

* v2(T_i) = v2(T_j): d_ij ∈ {0, g_ij/2} and s_i ⊕ s_j = [d_ij = g_ij/2];
* v2(T_i) < v2(T_j): d_ij ∈ {0, g_ij/2} and s_i = [d_ij = g_ij/2] (symmetrically when v2(T_i) > v2(T_j), for s_j).

Each such s belongs to exactly one joint tick mod L.

*Proof.* By Ore's theorem, s belongs to a joint tick exactly when the residues r_i = a_i + s_i T_i/2 − o_i agree pairwise mod
g_ij, that is, d_ij ≡ s_j T_j/2 − s_i T_i/2 (mod g_ij), and the tick is then unique mod L. By (a), the right-hand
side is (s_j − s_i) g_ij/2 ≡ (s_i ⊕ s_j) g_ij/2 when the two powers of 2 are equal, and −s_i g_ij/2 ≡ s_i g_ij/2
when v2(T_i) < v2(T_j). Either way it is 0 or g_ij/2 mod g_ij. ∎

So a configuration is a system of GF(2) equations, one per pair, or it is ruled out by a single pair.

## The Two-State Theorem (two states or none, and the count)

**(a)** Every configuration has 0 or 2 joint ticks. With 2, they are t and t + L/2, and the states at t + L/2 are
those at t with exactly the top parts flipped.

*Proof.* Suppose s is a solution of the system in the Pairwise Rule, part (b). Take any non-top part i and a top part j. Then
v2(T_i) < v2(T_j), so the pair fixes s_i. Any two top parts fix s_i ⊕ s_j. So any second solution s' agrees with s
on the non-top parts and differs from it by one constant on all top parts: s' = s or s ⊕ c. And s ⊕ c is a solution:
an equation that fixes a single s_i names a non-top part, which c leaves alone; an XOR equation joins two parts with
the same power of 2, both top or both non-top, and c flips both or neither. So there are exactly 2 solutions, hence
(the Pairwise Rule) exactly 2 joint ticks. If t is one, consider t + L/2. For a top part, L/T_i is odd, so L/2 ≡ T_i/2
(mod T_i) and its state flips. For a non-top part, T_i divides L/2, so its state stays. So t + L/2 is the other
joint tick, with states s ⊕ c. ∎

**(b)** Exactly 2^(n−1) · L of the T_1 · T_2 · ... · T_n offset vectors are two-state, and all the others have no
joint tick. Up to translation (o_i → o_i − t for every i), the two-state configurations correspond one to one to the
pairs {s, s ⊕ c}: there are exactly 2^(n−1) of them.

*Proof.* Send (s, t) ∈ {0,1}^n × Z_L to the offsets o_i = a_i + s_i T_i/2 − t (mod T_i). This configuration has t as
a joint tick with states s, and every two-state configuration arises this way (from any of its joint ticks). Two
pairs (s, t) and (s', t') give the same offsets when t' − t ≡ (s'_i − s_i) T_i/2 (mod T_i) for every i. Then
t' − t is a multiple of every T_i/2, hence of lcm(T_i/2) = L/2, so t' = t (and then s' = s) or t' = t + L/2 (and then
s'_i ≠ s_i exactly for the top parts, s' = s ⊕ c). Each configuration therefore comes from exactly 2 pairs, and there
are 2^n · L / 2 = 2^(n−1) · L of them. Translation by t ≢ 0 (mod L) changes some offset, so each class up to
translation holds L configurations, and there are 2^(n−1) classes, one for each pair {s, s ⊕ c}. ∎

## The coupling law, the CSE and the writes

**The coupling law gives a two-state construct.** The CSE places its first unit at offset 0 and unit k at
o_k = (a_k − X_<k) mod G_k, where X_<k is a joint tick of the first k − 1 units and G_k = gcd(T_k, L_<k). Then
t ≡ X_<k (mod L_<k) and t + o_k ≡ a_k (mod T_k) agree mod G_k, so by Ore's theorem the k units have a joint tick, and by
the Two-State Theorem exactly two. (This is the Phase 4 coupling law, proved there for two nodes and shown to repeat at every
level.)

**The Write Lemma (a write flips exactly one relative state).** In a two-state configuration, move unit i (not the first
carrier c0) by h_i = G_i/2, G_i = gcd(T_i, M_i), M_i = lcm of the other periods. The configuration stays two-state.
Write r_j = s_j ⊕ (s_c0 · c_j) for the state of unit j relative to the first carrier. Then r_i flips and every other
r_j stays.

*Proof.* Only the d_ij with j ≠ i change, each by −h_i. Since g_ij divides G_i, the argument of the Pairwise Rule, part (a) gives
h_i ≡ g_ij/2 (mod g_ij) when v2(g_ij) = v2(G_i), and h_i ≡ 0 otherwise. Note v2(G_i) = min(v2(T_i), max over j ≠ i of
v2(T_j)).

* *Unit i is not top.* Some other unit is top, so v2(G_i) = v2(T_i). The pair (i, j) changes exactly when
  min(v2(T_i), v2(T_j)) = v2(T_i), that is, when v2(T_j) ≥ v2(T_i). These are exactly the equations of the Pairwise Rule, part (b)
  that contain s_i (an XOR with an equal power, or "s_i fixed" against a higher power). Each flips its right-hand
  side. The pairs with v2(T_j) < v2(T_i) do not change; their equations fix s_j only.
* *Unit i is top.* The first carrier is another top unit, so v2(G_i) = τ. The pairs with top j change; their equations
  are s_i ⊕ s_j. The pairs with non-top j do not change; their equations fix s_j only.

In both cases every changed equation contains s_i once, and no unchanged one contains it, so flipping s_i turns the
old solutions into the new ones. Each d_ij stays in {0, g_ij/2}, so the configuration stays two-state (the Two-State Theorem).
Relative to the first carrier, which is not moved, r_i flips and nothing else does. ∎

Because h_i depends only on the periods, several writes act one after another and in any order: writing the set W
flips exactly the relative states in W. This is the identity write matrix that Phase 5 measured in 2,000 of 2,000
constructs (E32f); here it is proved.

## The nested engine

A nesting tree is built bottom-up. A little CSE U is built from its children (each already flattened into one roster
with two ticks), coupled by the coupling law, written with U's own bits, and flattened: its roster is the planes of
its leaves with every dial raised by the leaf's offset inside U. The flattened roster is admissible exactly at U's two
joint ticks, τ_U and τ_U + L_U/2. The labelling rule picks which one is τ_U, U's state-0 tick. U's build uses
exactly the bits of U's subtree, so τ_U and everything inside U are functions of those bits only.

**Validity.** By induction every child is a two-state unit, so every little CSE is two-state (coupling law, then
the Write Lemma for its writes). So every write pattern of every tree gives a two-state root. ∎

**The Decomposition Lemma.** Let S_U be the states of U's leaves at τ_U, inside U, and c_U the leaves of U whose
period has the top power of 2 of L_U. If U sits at offset O_U from the root, then at any root joint tick X the
states of U's leaves are S_U ⊕ σ c_U, with σ = 0 when X + O_U ≡ τ_U and σ = 1 when X + O_U ≡ τ_U + L_U/2 (mod L_U).

*Proof.* X is a joint tick of the root, so every plane of U's roster is admissible there, so X + O_U is one of U's two
joint ticks. U's leaves are a configuration on their own, and the Two-State Theorem, part (a) applied to it says that the step from τ_U
to τ_U + L_U/2 flips exactly c_U. ∎

**The Locality Theorem.** The configuration inside a little CSE U, up to its own free bit (S_U up to c_U), depends only
on the bits of U's subtree.

*Proof.* By the Decomposition Lemma the states of U's leaves at any root tick are S_U or S_U ⊕ c_U, so their class up to c_U is the
class of S_U, and S_U is a function of U's subtree bits. ∎

**The Bit Conservation Theorem.** A nesting tree over n parts has n − 1 bits. The map from write patterns to
configurations up to translation is one to one onto all 2^(n−1) two-state configurations of those parts. This is the
same set that the flat CSE over the same parts reaches.

*Proof.* *Count.* A node with k children owns k − 1 bits. Summed over the internal nodes this is (number of edges) −
(number of internal nodes) = (number of nodes − 1) − (number of internal nodes) = number of leaves − 1 = n − 1.

*One to one.* By induction on the tree, for every little CSE V: V's subtree bits are determined by the class of S_V
up to c_V. A leaf owns no bits. Let V have children U_1, ..., U_k, carrier vector C over its children, and own bits w.
At τ_V, the Decomposition Lemma inside V gives the leaves of U_j the states S_{U_j} ⊕ σ_j c_{U_j}, where σ is the children's state
vector in V's configuration. Restricted to U_j, c_V is either c_{U_j} (when U_j is a top child of V) or zero. So
knowing S_V up to c_V gives, for each j, S_{U_j} up to c_{U_j}. By induction this gives U_j's bits, hence S_{U_j}
exactly, hence σ_j (c_{U_j} is never zero), all up to one common flip of the top children, that is, σ up to C.
That is the relative state vector r of V's children. The configuration of V before its own writes depends only on
its children's rosters, so its relative states r(0) are known, and by the Write Lemma r = r(0) ⊕ w on the written children.
So w is determined, and with the children's bits, all of V's subtree bits.

*Onto.* At the root, the map from 2^(n−1) write patterns to the 2^(n−1) classes of the Two-State Theorem, part (b) is one to one, so it
is onto. A flat CSE is the tree of depth 1, so it reaches the same set. ∎

**Corollary (one free bit).** At every write, reading at X + L/2 flips exactly the top parts (the Two-State Theorem, part (a)).

## What the proofs cover, and what they say about the AND

* The proofs use only that every part has two admissible ticks half a period apart, and that the periods are even.
  They hold for any number of children, any depth, repeated parts, and any labelling rule that picks one of a little
  CSE's two ticks as its state 0.
* The labelling rule never changes *which* configurations are reached, only *which write pattern* reaches each one.
* This is where the AND terms of Report 1 come from, and it is the target of Step 3. In the proof of the Bit Conservation Theorem, S_V is
  built from S_{U_j} ⊕ σ_j c_{U_j}. Both τ_{U_j} (chosen by the labelling rule) and V's base configuration (chosen
  by the coupling law from the children's ticks) depend on the children's bits. When such a dependence is not
  XOR-linear in those bits, for example a tick that wraps past L/2 like a carry in addition, a product of bits appears
  in the configuration map. Step 3 will state this as a testable formula, with predictions written first.

## Credit: what is new here and what is borrowed

* **Borrowed:** Theorem 2 (Thomas's: two admissible ticks half a period apart). The Phase 4 coupling law: two two-state
  nodes give 0 or 2 states, at two working offsets, repeating at every level (proved in Rotational Relationship Lab
  part 1). The measured identity write matrix of Phase 5 (part 2, E32f). The generalized CRT (Ore's theorem).
* **New here:** the n-part GF(2) form of the Pairwise Rule (its part (b)), and the direct proof from it that any number
  of parts gives 0 or 2 states. The exact count 2^(n−1) · L and the one-to-one match of two-state configurations with
  state pairs {s, s ⊕ c} (the Two-State Theorem, part (b)). The proof of the identity write matrix (the Write Lemma).
  The Decomposition Lemma for nested builds. The Locality Theorem, and the Bit Conservation Theorem with configuration
  identity. The
  pointer from the proof to the source of the AND terms.
