# Step 3 design: the AND, the gate toybox, and the system-building set

**Date:** 2026-12-13 · **Direction:** Thomas Michael Chilzer Jr. (approved 2026-12-13: "All is a go") ·
**Design:** Claude (Anthropic), AI contributor

## Intent

Turn the Nested CSE study into a **system-building set for effective state-engine structures**: a documented kit of
engine pieces (parts, little CSEs, gate gadgets) with tested rules for putting them together. Step 3 first pins down
where the AND terms of Report 1 come from, then fills a "toybox" with gadgets that put an AND (and other gates) on
bits we choose, then asks in depth what the engine can build at all. The kit is later aimed at quantum network
protocols; that bridge is a separate, private piece of work and is not part of this repository.

## Goals

1. **Stage 1, the carry law.** State an exact formula for the nested engine's configuration map: the XOR-linear part
   plus "wrap" (carry) bits that switch on when a little CSE's tick passes its half-period. Develop the formula on
   Report 1's 300 trees (development set, declared as such); commit predictions; test on new trees never used before.
2. **Stage 2, the gate toybox.** Design gadgets (small nested trees) that put a chosen gate on chosen bits, in
   reversible form: target bit flips when f(control bits) = 1. Gates: AND, OR, NAND, NOR, majority, threshold, and
   any others the carry law makes reachable. Each gadget gets a data sheet and an independent plane-by-plane check.
   More parts in the box: the 51 certified parts, plus flattened CQClocks/CQBlocks and the gadgets themselves.
3. **Stage 3, the in-depth pass.** Thomas has a specific direction for this; **stop and ask him before starting it.**
4. Publish Stages 1-2 (and 3 when done) as v0.3.0 of the Nested CSE study: GitHub tag + release, Zenodo version with
   loose files, README table, credits, his predictions included if he gives any.

## Non-goals / anti-goals

* No claims beyond what is proved or measured; proved and measured are kept apart in every write-up.
* No minimizing language; new vs borrowed stated plainly.
* Pre-registration files are never edited after commit; corrections go in an errata file.
* Nothing from the private MDH work in this repository.

## Constraints

* Existing code: `ncse/nested.py` (engine), `ncse/lab/` (vendored CSE toolkit), `experiments/common.py` (ANF, tree
  sampling). Python at `C:\Python314\python.exe`. Licences PolyForm NC + CC BY-NC 4.0 + Stewardship clause.
* Every quoted number is checked by a verifier script against `results/`.
* Quota is limited: native execution, no large agent fan-outs.

## Approaches considered

* **A. Empirical search only:** sample many trees, collect the ones that happen to have ANDs. Cheap, but gives no
  rule for placing a gate, so no building set.
* **B. Law first, then design (chosen):** derive the carry law from the Step 2 proofs, confirm it held-out, then use
  it to construct gadgets on purpose and verify each one exhaustively. Slower to start, but every gadget comes with
  a reason, and failures teach something.
* **C. Pure theory:** prove the gate family completely before building anything. Too slow, and risks proving things
  about a model that differs from the code.

B was chosen (Claude's recommendation, approved with the design).

## Left to the builder

Exact tree sizes and seeds, gadget search method, file names, chart choices.
