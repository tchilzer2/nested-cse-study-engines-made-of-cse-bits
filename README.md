# Nested CSE study: engines made of CSE bits

*An investigation by Thomas Michael Chilzer Jr. (Chilzer Quantum Labs). The Chilzer State Engine (CSE) gains a write
bit for every part after the first. What happens when every one of those bits is itself a little CSE?*

**DOI** [10.5281/zenodo.25096176](https://doi.org/10.5281/zenodo.25096176) (all versions; v0.3.2: [10.5281/zenodo.25668812](https://doi.org/10.5281/zenodo.25668812); v0.3.1: [10.5281/zenodo.25668602](https://doi.org/10.5281/zenodo.25668602); v0.3.0: [10.5281/zenodo.25167019](https://doi.org/10.5281/zenodo.25167019); v0.2.0: [10.5281/zenodo.25096690](https://doi.org/10.5281/zenodo.25096690); v0.1.0: [10.5281/zenodo.25096177](https://doi.org/10.5281/zenodo.25096177))
· **Code** [github.com/tchilzer2/nested-cse-study-engines-made-of-cse-bits](https://github.com/tchilzer2/nested-cse-study-engines-made-of-cse-bits)
· **Cite** [CITATION.cff](CITATION.cff) · **Who did what** [CONTRIBUTIONS.md](CONTRIBUTIONS.md)

**v0.3.1 and v0.3.2 (2026-12-26):** the results proved in Step 2 are called by name in every file: the Two-State Theorem,
the Locality Theorem, the Bit Conservation Theorem, the Pairwise Rule, the Write Lemma and the Decomposition
Lemma, with the generalized CRT under its own name, Ore's theorem. Only names changed, in every file including the
pre-registered predictions; the predictions exactly as first committed are at commits 9176c99 (Step 2) and
9cf90cc (Step 3). The edited files now use LF line endings.

### Start here

| Step | What it is | Predictions (written first) | Results | Status |
|---|---|---|---|---|
| Report 1 | Initial testing: does a CSE of little CSEs work, and what changes? 300 random trees, every write pattern, against the flat CSE | none (exploratory) | [REPORT_INITIAL_TESTING.md](REPORT_INITIAL_TESTING.md) | done |
| Step 2 | Prove bit conservation and the locality law | [PREDICTIONS_STEP2.md](PREDICTIONS_STEP2.md) (committed before any test) | [PROOFS_STEP2.md](PROOFS_STEP2.md), [RESULTS_STEP2.md](RESULTS_STEP2.md) | done (v0.2.0): proved; 8 of 8 predictions passed |
| Step 3 | Pin down the AND (an exact law), then a toybox of gate gadgets on chosen bits | [PREDICTIONS_STEP3.md](PREDICTIONS_STEP3.md) (pushed before any scored run) | [RESULTS_STEP3.md](RESULTS_STEP3.md), [toybox/TOYBOX.md](toybox/TOYBOX.md) | done (v0.3.0): law exact on 231,892 patterns; all 16 two-input gates built; 16 of 19 predictions passed |
| Step 3, in depth | Continues in **part 2**: linked engines (little engines from different hosts) and the extra paired bit | [part 2 repository](https://github.com/tchilzer2/nested-cse-study-part-2-linked-engines) | - | part 2 started 2026-12-13; this record is full |

## In plain words

A **part** is a set of prime "planes" that line up in exactly two ways: a two-state unit, one bit. The **CSE**
couples parts so the whole still has exactly two states, and every part after the first can be flipped on purpose:
n parts give n − 1 write bits, plus one free bit chosen by the read phase.

This study builds a **nested CSE**. Small CSEs are written with their own bits, each one is folded into a single
two-state part, and a bigger CSE couples those. It can go as many levels deep as wanted.

**What the first tests found** (300 random trees, 2 to 4 levels, 101,296 builds; details in the
[report](REPORT_INITIAL_TESTING.md)):

* **It works.** Every write pattern stays two-state; independent CRT rechecks agree.
* **Bits are conserved.** n parts always give n − 1 bits and the same 2^(n−1) states as a flat CSE. Nesting is a new
  way of addressing them.
* **Private memory.** A bit outside a little CSE never changes the relations inside it.
* **More timing.** 3.4 times as many bits move the output tick (548 against 163), by a law that holds in 1,928 of
  1,928 bits.
* **Ordered shapers.** 9 plain-binary 3-bit shapers (8 inputs to 8 rising outputs) in 6 trees; the flat CSE has none.
* **AND as well as XOR.** The flat CSE only ever XORs bits. The nested engine adds AND terms in 11% of trees, more
  often deeper.

**Step 3: where the AND comes from, and a toybox of gates** ([results](RESULTS_STEP3.md)):

* **The nested engine is an XOR engine plus carry bits.** Every AND term comes from a *wrap*: a tick passing the
  half-way point of its circle, like a carry in addition. Given the wrap bits (read from the engine), an exact
  formula built from the write bits and the wrap bits alone matched the engine in 231,892 of 231,892 write patterns
  on 400 new trees.
* **The half-circle law.** Each write moves a little CSE's tick by a fixed step read off the parts' data sheets; the
  wrap bit is 1 when the tick lands in the upper half. Two steps that only cross the half-way point together make an
  AND.
* **A toybox of gates.** A gate core placed under a host part computes target = w XOR f(controls), the reversible
  (Toffoli) form. All 16 two-input gates (AND, OR, NAND, NOR, XOR, ...) and 161 three-input gates, majority among
  them, were built and verified exhaustively, and every two-input gadget keeps its gate inside bigger engines
  (tested in 20 trees each).
* **Not found:** AND3, OR3 and MUX on a single little CSE. The reason is structural: each step is a fraction whose
  denominator is the odd part of its period that no other part shares. Building them from two levels is the next
  question.

![The half-circle law on the AND gadget](charts/C4_half_circle_AND.png)

![Share of write bits that move the output tick](charts/C1_time_bits_by_depth.png)

## Reproduce

```
pip install -r requirements.txt
python experiments/run_all.py
```

Step 2 and Step 3 have their own scripts: `python experiments/s2_tests.py` and `python experiments/run_step3.py`
(about 8 minutes).

`run_all.py` reruns every Report 1 experiment, the charts and the tests, checks every number in the report against `results/`, and
writes `results/run_log.txt` (environment, timings, SHA-256 of every result). Python 3.10 or later.

## Files

| Path | What it is |
|---|---|
| [`REPORT_INITIAL_TESTING.md`](REPORT_INITIAL_TESTING.md) | Report 1: definitions, methods, all results, limits, next steps |
| [`ncse/nested.py`](ncse/nested.py) | The nested engine |
| [`ncse/carry.py`](ncse/carry.py) | Step 3: wrap bits, the composition law, the canonical engine, the half-circle law |
| [`ncse/gates.py`](ncse/gates.py) | Step 3: gate gadgets and their exhaustive check |
| [`toybox/`](toybox/) | Step 3: the toybox, one data sheet per gadget ([index](toybox/TOYBOX.md)) |
| [`ncse/lab/`](ncse/lab/) | The CSE toolkit (vendored from CQBlocks v1.0.0) |
| [`experiments/`](experiments/) | E0 to E4, charts, report checker, `run_all.py` |
| [`tests/`](tests/) | Tests, including a brute-force enumeration (`python tests/test_nested.py`) |
| [`results/`](results/) | Every result file, including every write pattern of every tree |
| [`charts/`](charts/) | The report's charts |

## Credit, license

Idea and direction: Thomas Michael Chilzer Jr. Engine, code, experiments and report: Claude (Anthropic), AI
contributor, directed and reviewed by the author ([CONTRIBUTIONS.md](CONTRIBUTIONS.md)).

Code: PolyForm Noncommercial 1.0.0 ([LICENSE.md](LICENSE.md)). Documents, results, data and charts: CC BY-NC 4.0
([LICENSE-DOCS.md](LICENSE-DOCS.md)). Both carry the [Stewardship & Peace Clause](STEWARDSHIP.md). Names:
[TRADEMARKS.md](TRADEMARKS.md). Free for research; commercial use needs a written agreement with the author.

Contact: https://github.com/tchilzer2 · tchilzer2@gmail.com · Discord: lightsoldier1779 (community server:
https://discord.gg/TWa6tRzSux)
