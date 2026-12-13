# Step 3: where the AND comes from, and a toybox of gates

**Study:** Nested CSE study: engines made of CSE bits · **Step 3, Stages 1 and 2** · **Date:** 2026-12-13 ·
**Idea and direction:** Thomas Michael Chilzer Jr. · **Law, code, runs and report:** Claude (Anthropic, Claude Opus
5.5), AI contributor, directed and reviewed by the author · **Version:** v0.3.0 · **DOI:**
[10.5281/zenodo.25167019](https://doi.org/10.5281/zenodo.25167019) (all versions: [10.5281/zenodo.25096176](https://doi.org/10.5281/zenodo.25096176))

The predictions were committed and pushed to GitHub before any scored run: [PREDICTIONS_STEP3.md](PREDICTIONS_STEP3.md)
(commit 9cf90cc). That file also declares everything that was looked at first (the development set, the unit tests
and a 3,000-triple timing sample).

**Score: 7 of 8 (Stage 1) and 9 of 11 (Stage 2).** Every law held exactly; the three failures are a share estimate
(A6) and two gates that were not found (B7, B9). All three are reported in full below.

## In plain words

**Where the AND comes from.** The nested engine has to pick, again and again, which of two ticks counts as "first":
a little CSE calls its tick in the first half of its period its state 0, and the coupling law lines each new unit up
against the earlier ones' first tick. When write bits move a tick past the half-way point, the choice switches, the
way a carry appears when a sum passes 10. Step 3 names that switch a **wrap bit** and shows it is the *only* source of
non-linearity: replace every "first half" choice by a fixed anchor and the engine becomes pure XOR; put the wrap bits
back and you get the real engine, exactly. In that check the wrap bits are read from the engine's own tick choices:
it tests what every wrap does to the configuration. Which wraps happen is predicted from the parts' data sheets for
label wraps (the half-circle law below); for one kind of wrap no such law is known yet (see "Scope").

**The half-circle law.** Each write moves a little CSE's tick around its circle by a fixed step D, read straight off
the parts' data sheets. The wrap bit is 1 when the tick lands in the upper half of the circle. So a gate is a choice of
steps: two steps that each stay in the lower half but together cross into the upper half make an **AND**.

**The toybox.** A gate core (a little CSE whose own bits are the controls) placed under a host part turns its wrap bit
into a gate on a written bit: target = w XOR f(controls). That is the reversible (Toffoli) form of the gate. All 16
two-input gates were found and built, plus 161 three-input gates.

![The half-circle law on the AND gadget](charts/C4_half_circle_AND.png)

## Stage 1: the AND law

**The law.** The nested engine makes two reference choices by "the smaller of two ticks": a little CSE's state 0 is
its tick in [0, L/2), and the coupling law places unit k against the smaller joint tick of units 0 to k − 1. An
**anchor** choice does not depend on tick sizes: the tick at which the unit's first leaf with the top power of 2 is in
state 0. A **wrap bit** records where the two choices disagree: β_k for unit k's label, γ_k for the partial
construct's tick (`ncse/carry.py`).

* **Composition law.** The configuration (every leaf's state, up to the root's free bit) is a pure GF(2) function of
  the tree shape, the write bits and the wrap bits. Inside every little CSE: start from each child's vector; a written
  child with bit 1 has its carrier leaves flipped (Lemma 2); at unit k, if v2(L_k) ≤ v2(L_<k), unit k's carrier leaves
  flip by β_k ⊕ γ_k·[equal powers], otherwise the partial construct's carrier leaves flip by γ_k; then the node is
  normalised so its anchor leaf reads 0. No ticks and no CRT are used in this step.
* **Canonical engine.** With every wrap bit 0 this map is affine (pure XOR). A second engine with its own build loop
  (it shares the toolkit's write shifts and CRT step), which makes every choice by the anchor, realises it physically.
* **Half-circle law.** In a little CSE over fixed units the anchor tick is τ(w) = τ0 + Σ w_i D_i (mod L), with
  D_i = CRT(T_i/2 − h_i mod T_i; 0 mod T_j, j ≠ i) from data sheets only, and its label wrap is [τ(w) ≥ L/2].

**Why it holds (sketch).** Aligning two units by their anchors puts both anchor leaves in state 0 at the joint tick
(Lemma 0), so the anchored configuration is the children's vectors side by side, and writes flip carrier sets
(Lemma 2): XOR only. Using the smaller tick instead moves a unit by half its period (β) or lines it up against the
other joint tick of the partial construct (γ). Lemma 1(a) says when half a period is half the gcd, the case in which
the relation between the two sides flips; otherwise the move is absorbed by the free bit. For the half-circle law:
writing unit i keeps the anchor unit and every other unit in their states and flips unit i (Lemma 2), and the tick
that does that is t + D_i.

**Development.** The law was worked out on Report 1's 300 trees: 0 mismatches in 101,296 write patterns, no
correction needed (`results/S3_dev.json`, declared in the predictions).

**Scored run** on 400 new trees (seeds 23 and 29; seed 29 lets the same part appear twice), depth 2 to 5, up to 4
children per node, every write pattern (`experiments/s3_tests.py`, `results/S3_results.json`, 413 s):

| ID | Prediction | Result | |
|---|---|---|---|
| A1 | Composition law exact | 0 mismatches in 231,892 write patterns | pass |
| A2 | Canonical engine = law with wraps 0; affine | 0 mismatches; 400 of 400 trees affine | pass |
| A3 | AND term ⇔ a non-linear wrap flip | 400 of 400 | pass |
| A4 | Half-circle law in every non-root little CSE | 0 mismatches in 10,796 checks | pass |
| A5 | ANDs more common at depth 5 than at depth 2 | depth 2: 8%, depth 5: 14% | pass |
| A6 | Share of trees with an AND between 15% and 40% | 43 of 400 trees (11%) | **fail** |
| A7 | At least one tree of degree 3, none above 4 | 6 trees of degree 3, none higher | pass |
| A8 | Flat CSE sanity check: wraps constant, map affine | 400 of 400 | pass |

By depth the share of trees with an AND rises steadily: depth 2: 8%, depth 3: 9%, depth 4: 12%, depth 5: 14%.
**A6 failed** because the estimate was too high: allowing 4 children per node did not raise the share above
Report 1's level. The law itself (A1 to A4, A8) held without a single exception.

![Share of trees with an AND, by depth](charts/C6_and_share_by_depth.png)

**Scope.** A1 tests the bookkeeping: given the wrap bits, read from the engine's own tick choices, the composition law
gives the configuration exactly. A3 follows in part from A1 (if every flip were affine, the map would be affine).
A8 is a sanity check: in a flat CSE the wraps are constant by construction. The data-sheet part is A4: every label
wrap (β, and γ at unit 1, where the partial construct is the first child alone) follows the half-circle law. The
other wrap, γ at unit 2 or later (the tick of two or more units already coupled), also marks a tick crossing the
half-way point, but no step law for it has been established. An exploratory count, not pre-registered and prompted
by the final review (`experiments/s3_x_gamma.py`, `results/S3_x_gamma.json`): that wrap is non-linear in 46 of the
400 trees and feeds a non-linear flip 11 times; in 7 of the 43 trees with an AND it is the only source of the AND.

**What this settles.** Step 2's proofs located the AND in the labelling and coupling choices. Step 3 turns that into
an exact formula and shows, on new trees, that it accounts for every AND: **the nested engine is an XOR engine plus
carry bits.** Every AND term comes from a wrap, a tick crossing the half-way point of its circle. For label wraps the
tick moves by fixed steps from the data sheets, so an AND is two steps that only cross the half-way point together;
a step law for the remaining wraps is open.

## Stage 2: the gate toybox

**How a gadget works.** V = [U, host]. U is the gate core: a little CSE over catalog parts; its own bits are the
controls. V's own bit w writes the relation between U and the host: the target. When the host's period carries at
least U's power of 2, U's label wrap flips that same relation (Stage 1's composition law), so the target becomes
w XOR f(controls), with f = U's half-circle function. When the host has a smaller power of 2, the wrap is absorbed by
the free bit and there is no gate. The gadget's coordinates are Lemma 2's relative states, which the free bit cannot
change (`ncse/gates.py`).

**Search.** S2a: all 124,950 ordered triples of distinct catalog parts (2 controls). S2b: 300,000 random ordered
quadruples (seed 3, 3 controls). Each core's function comes from its data sheets alone (half-circle law). For each
function found, the core with the smallest period among those with an available host was built as a gadget and
checked exhaustively (every function found had a core with a host).

| ID | Prediction | Result | |
|---|---|---|---|
| B1 | OR exists | 471 cores | pass |
| B2 | All 16 two-input functions exist | 16 of 16 | pass |
| B3 | AND-class share between 0.5% and 5% | 6,119 of 124,950 = 4.90% | pass |
| B4 | Every selected gadget verifies exhaustively | 177 of 177 | pass |
| B5 | A lower-power host absorbs every non-linear gate | 153 of 153 | pass |
| B6 | Plane-by-plane CRT recheck of every roster (L ≤ 10^9) | 176 of 176 gadgets (1 has L = 15,926,803,200) | pass |
| B7 | AND3, OR3 and MAJ3 each exist among 3-control cores | MAJ3: 10 cores; **AND3: 0; OR3: 0** | **fail** |
| B8 | A degree-3 three-input function exists | 324 cores, 85 functions | pass |
| B9 | MUX exists (a guess) | **0** | **fail** |
| B10 | Each 2-control gadget keeps its gate inside 20 bigger trees | 16 of 16 gadgets, 320 of 320 trees | pass |
| B11 | Every gadget's configurations stay one to one (two-state at every pattern) | 177 of 177 | pass |

![How many cores give each two-input gate](charts/C5_two_input_functions.png)

**All 16 two-input gates.** Every gadget computes exactly the function its data sheets predict; in all 177 the measured
table equals the prediction (no complement was needed). f and NOT f differ only by the target's constant, which the
parts' ticks fix; they are listed as separate gates because they are separate gadgets. Gate names refer to the
**write bits**. In 54 of 177 gadgets a control's relative state reads back inverted (a fixed offset of 1, shown on
each data sheet); to feed the read-back state of one gadget into another, apply that offset first. The smallest periods: ZERO 576; NOT_A and NOT_B 1,440;
A, B and ONE 2,592; AND, NAND, NOR, XNOR, A_AND_NOT_B and NOT_A_OR_B 12,960; A_OR_NOT_B 48,384; XOR and NOT_A_AND_B
60,480; OR 181,440. The full list, with build recipes, is in [toybox/TOYBOX.md](toybox/TOYBOX.md).

**Gadgets keep their gate inside bigger engines.** Placed as one child among others, one or two levels below the root,
in 20 random trees each (the other children drawn from the parts with period at most 10^7; the bigger trees were
redrawn until 20 had at most 9 bits, so every pattern could be checked),
every gadget's controls and target behaved exactly as when it stands alone, at every write pattern. This is Theorem 2
(locality) at work: a gadget is a sealed, reusable piece.

**What failed, and what that shows.** No sampled 4-part core gives AND3, OR3 or MUX. An exploratory follow-up, **not
pre-registered** (`experiments/s3_x_and3.py`, `results/S3_x_and3.json`), asked a stronger question: for each of the
300,000 cores, would *any* starting tick give these functions with the core's real steps? For AND3, OR3 and MUX the
answer is never (0 cores); for MAJ3 it is 102 cores. So the obstacle is the steps themselves, and their structure is consistent with it:

* **Step structure (proved here; checked on 59,897 steps, 0 exceptions).** A write of unit i moves the tick by
  D_i = CRT(T_i/2 − h_i mod T_i; 0 mod T_j for j ≠ i). Since D_i is a multiple of every other period, D_i/L is a
  fraction k/q_i whose denominator divides q_i = L / lcm(other periods): the part of T_i that no other unit shares.
  q_i is odd (the first carrier holds the top power of 2) and the q_i of different units have no common factor.
  78% of the sampled steps are 0 (silent stores).
* AND3 needs three steps whose pairwise sums stay inside one half of the circle while all three together cross it
  (for example three steps near 1/6 of a turn). The lemma alone does not rule that out: steps of 1/5, 1/7 and 2/11 of a turn, with a start near 0, would give AND3. The catalog's steps come in a few odd denominators
  (most often 5, 3, 7, 627, 15, 11), with numerators fixed by the parts, and no sampled core has such a triple.
* So a single little CSE over catalog parts did not give AND3 in this search. Whether two levels of nesting build it
  (an AND whose input is another gadget's AND) is the natural next question, for the in-depth pass.

## What is new here and what is borrowed

* **Borrowed:** the nested engine and the proofs of Step 2 (Lemma 2, Lemma 3, Theorems 1 to 3); the CSE toolkit and
  the affine tick law of Phase 5 (Rotational Relationship Lab part 2); Theorem 2 (Thomas's: two admissible ticks half
  a period apart), on which all of it rests; the catalog of 51 certified parts.
* **Checked by:** a fresh-context reviewer (Claude, Anthropic) read the whole branch before release; its wording
  and disclosure fixes are applied in this file.
* **New here:** the wrap bits and the composition law that makes the nested engine's configuration a pure GF(2)
  function of the write bits and wrap bits; the canonical (anchor) engine, which is exactly affine; the half-circle
  law for label wraps; the step-structure lemma (steps are fractions with odd, pairwise coprime private denominators);
  the gate-gadget construction (core + host, target = w XOR f), its absorption rule, and the toybox of 177 verified
  gadgets covering all 16 two-input gates and 161 three-input gates, including majority.

## Reproduce

```
python experiments/s3_dev.py        # development check on Report 1's trees
python experiments/s3_tests.py      # Stage 1 scored run
python experiments/s3_toybox.py     # Stage 2 scored run
python experiments/s3_x_and3.py     # exploratory follow-up (not pre-registered)
python experiments/s3_x_gamma.py    # exploratory count of wraps without a data-sheet law
python experiments/s3_datasheets.py # toybox data sheets
python experiments/charts_step3.py  # charts C4 to C6
python experiments/verify_step3.py  # checks every number in this file against results/
```

Or all of them: `python experiments/run_step3.py`.
