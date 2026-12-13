# Step 3 (Stages 1-2): carry law and gate toybox — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans (native, Thomas's standing choice).
> Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Pin down the source of the nested engine's AND terms as an exact law (Stage 1), then build a verified
toybox of gate gadgets on chosen bits (Stage 2), pre-registered, verified, ready for publication as v0.3.0.

**Architecture:** A second, independent "canonical" engine (every choice made by an anchor leaf, never by "the
smaller tick") is expected to be exactly XOR-linear. The real engine = canonical engine ⊕ wrap flips, where each
wrap bit says whether a "smaller tick" choice disagreed with the anchor choice. Wrap bits are half-circle tests on
ticks that move by fixed steps D_i, which is where AND/OR/majority come from. Gadgets are little CSEs chosen so the
wrap bit equals a wanted gate, then embedded so the wrap lands on a written relation (target ⊕= f(controls)).

**Tech Stack:** Python 3.14 (`C:\Python314\python.exe`), numpy, existing `ncse` package. Tests run as scripts
(`python tests/test_x.py`), as in the repo today.

**Spec:** `docs/superpowers/specs/2026-12-13-step3-system-building-design.md`

## Global Constraints

* Pre-registration: `PREDICTIONS_STEP3.md` committed AND pushed before any held-out run; never edited after; any
  correction goes in `ERRATA.md`.
* Development set = Report 1's 300 trees (`results/E1_trees.jsonl`), declared as such. Scored sets = new seeds only.
* Every number quoted in RESULTS_STEP3.md is checked by `experiments/verify_step3.py` against `results/`.
* Name "Thomas Michael Chilzer Jr."; Claude credited as AI contributor; licences unchanged; nothing from other private work;
  no mention of any private bit.
* On Windows write text with `encoding="utf-8"`.
* Never run anything that overwrites Report 1 / Step 2 result files.

## Review Focus

* Repeated parts in one tree (same catalog part twice): anchor choice must still be well defined → held-out seed
  with repeats.
* A child whose period carries the top power of 2 of its parent (wrap absorbed by the free bit) → law must predict
  "no effect" there; covered by the flip-condition test.
* Ticks exactly at L/2 boundary (half-circle test with ≥ vs >) → the D-law test compares bit-exactly on all patterns.
* Gadget periods too large for plane-by-plane brute force → independent CRT recheck (`exact_ticks`) instead.
* Gate truth tables reported in the wrong bit order → data sheets list controls by name and are re-derived by the
  verifier from a fresh build.

---

### Task 1: Canonical engine and wrap decomposition (`ncse/carry.py`)

**Files:** Create `ncse/carry.py`, `tests/test_carry.py`.

**Interfaces — Produces:**
* `anchor(leaves: list[Part], idx: list[int], L: int) -> int` — first index in `idx` whose leaf period has
  v2 = v2(L).
* `canonical_build(tree: Tree, bits) -> (Part, list[int])` — same contract as `Tree.build`, but every reference tick
  (child label, partial-construct tick) is the tick at which that unit's anchor leaf is in state 0. Written from
  scratch (own recursion + `_crt_two`), not by patching `nested.py`.
* `wraps(tree: Tree, bits) -> list[dict]` — for every internal node and every unit k ≥ 1 of it: `beta` (child's
  used tick ≠ its anchor tick), `gamma` (partial's used tick ≠ its anchor tick), `flip` = beta·[v2(L_k) ≤ v2(L_<k)]
  ⊕ gamma·[v2(L_<k) ≤ v2(L_k)], and the leaf indices of unit k.
* `predicted_config(tree, bits) -> tuple[int]` — canonical leaf states ⊕ (for every flip = 1, the carrier leaves of
  that unit), up to the root free bit (`canon`).

- [ ] Step 1: tests — `test_canonical_two_state` (every pattern of 5 small trees has 2 ticks, CRT recheck);
  `test_canonical_affine` (ANF degree ≤ 1 on those trees); `test_decomposition` (`predicted_config` == engine config
  up to c for every pattern); `test_flat_no_wraps` (depth-1 tree: all flips 0).
- [ ] Step 2: run, see them fail (module missing).
- [ ] Step 3: implement.
- [ ] Step 4: run, all pass.
- [ ] Step 5: commit.

### Task 2: The D-law (half-circle law) from data sheets (`ncse/carry.py`)

**Interfaces — Produces:** `tick_law(units: list[Part]) -> dict(L, tau0, D: list[int])` for a little CSE over fixed
units: anchor tick τ(w) = τ0 + Σ w_i D_i (mod L), with D_i = CRT(T_i/2 − h_i mod T_i; 0 mod T_j, j ≠ i) — from data
sheets only. `wrap_fn(law, which_bits) -> list[int]` truth table of [τ(w) mod L ≥ L/2].

- [ ] Steps: test `test_tick_law_matches_build` (τ from law == anchor tick from `canonical_build` for every own-bit
  pattern, 20 random 3–4-unit CSEs); fail; implement; pass; commit.

### Task 3: Development check on Report 1 trees (declared dev set)

**Files:** Create `experiments/s3_dev.py` → `results/S3_dev.json`.
- [ ] Run decomposition, canonical-affine, flip-condition and D-law checks on all 300 Report 1 trees; record
  counts and every failure. Fix the law (not the data) until it is exact, recording each change in the results file.

### Task 4: Pre-registration (`PREDICTIONS_STEP3.md`), commit + push before any scored run

Predictions (exact thresholds written in the file): canonical map affine 100%; decomposition exact 100%; every
non-affine ANF row explained by wrap bits; flat CSE never wraps non-trivially; D-law exact; prediction of which
trees have an AND from data sheets alone; gadget predictions for Stage 2 (existence of AND, OR, NAND, NOR,
inhibit, majority-3 gadgets; exhaustive verification of every gadget; gadget behaviour unchanged when used as a part
inside larger trees). Held-out sample: seeds 23 (no repeats) and 29 (repeats), 200 trees each, depth 2–5, 2–4
children, ≤ 12 parts.

### Task 5: Held-out run (`experiments/s3_tests.py` → `results/S3_results.json`) and scoring

### Task 6: Gate toybox (`ncse/gates.py`, `experiments/s3_toybox.py` → `results/S3_toybox.json`, `toybox/`)

**Interfaces — Produces:** `Gadget(name, spec, controls, target, gate)`; `verify_gadget(g) -> dict` (exhaustive
over all patterns: nonlinear residual of the target row equals the gate's ANF monomials, every other row affine;
roster ticks rechecked by `exact_ticks` where L ≤ 10^7). Enumeration of every 3-unit little CSE (ordered, from the
51 parts) with 2 time bits: tabulate wrap functions; select gadgets per gate; embed and verify. Data sheet per
gadget in `toybox/<NAME>.md` + `toybox/TOYBOX.json`.

### Task 7: Composition check — gadgets as parts inside bigger trees (pre-registered in Task 4)

### Task 8: `RESULTS_STEP3.md`, charts, `verify_step3.py`, README table, CONTRIBUTIONS update, run_all hook

### Task 9: Self-audit (rerun everything from clean, check every number), then stop and report to Thomas before the
in-depth pass. Publication of v0.3.0 follows his direction at that point.
