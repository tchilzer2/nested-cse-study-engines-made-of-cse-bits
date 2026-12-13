# Contributions and credit

Everyone who helps this work is credited by name. This file is where that credit lives.

## Report 1: initial testing (v0.1.0)

| Who | What |
|---|---|
| **Thomas Michael Chilzer Jr.** (author) | The idea of this study: an engine that builds many CSE bits, each of them a little CSE of its own. The Chilzer State Engine, its planes, parts, CQClocks and CQBlocks, the Hit rule, Theorem 2 and the Auxiliary Control (earlier work). The decision to make this a thorough, pre-registered investigation in its own open repository; every decision on what to test, publish and license; review of the report |
| **Claude** (Anthropic, Claude Opus 5.5), AI contributor | The nested engine's definition (writable nesting, bottom-up build, bit order, labelling rule), all code (`ncse/nested.py`, experiments, tests, report checker), the experiments E0 to E4, the analysis (locality, GF(2) algebra, time bits, shapers, labelling and coupling-order controls), the charts and this report, directed and reviewed by the author |

## Step 2: proofs of bit conservation and the locality law (v0.2.0)

| Who | What |
|---|---|
| **Thomas Michael Chilzer Jr.** (author) | Theorem 2, on which every proof rests (earlier work). The choice of Step 2 and the rule that its predictions are committed before any test; the go-ahead and review |
| **Claude** (Anthropic, Claude Opus 5.5), AI contributor | The theorems and their proofs (PROOFS_STEP2.md), the predictions B1 to B8, the test script and checker, the run and RESULTS_STEP2.md, directed and reviewed by the author |

## Step 3: where the AND comes from, and the gate toybox (v0.3.0)

| Who | What |
|---|---|
| **Thomas Michael Chilzer Jr.** (author) | The direction: grow the study into a system-building set for state engines, with more parts and pieces and more AND gates in a toybox; ask whether the engine builds other gates. The go-ahead, the rule that predictions come first, and review |
| **Claude** (Anthropic, Claude Opus 5.5), AI contributor | The wrap bits and the composition law, the canonical (anchor) engine, the half-circle law and the step-structure lemma (`ncse/carry.py`); the gate-gadget construction and the toybox (`ncse/gates.py`, `toybox/`); the predictions A1 to A8 and B1 to B11, all code, runs, charts, checker and RESULTS_STEP3.md, directed and reviewed by the author |

The work this builds on is cited in the report (Section 7): the node research, the Rotational Relationship Lab parts
1 to 3, CQBlocks and CSE Applied, all by the author.

## Outside contributors

None yet. You can be the first.

**How credit works**

* **Reports, reproductions and results that disagree with ours**: credited here and in the release notes of the next
  version, by your name or handle, with a link to your report.
* **Corrections and bug reports**: credited the same way.
* **Your own original ideas, methods or proofs** stay yours. They are credited to you here and linked from our work, and
  you publish them under your own name (and your own DOI, if you want one). Our records never present your original
  work as ours.
* **Prefer not to be named?** Say so and you will be listed as "anonymous contributor", or not at all.

**Code.** The project does not accept code contributions. If you have an improvement in mind, describe it in an
issue; if it is adopted, it will be implemented in the project and you will be credited by name for the idea.
Contributions of any kind create no claim to payment; the author may, at his sole discretion, offer compensation for a
contribution, but does not promise it.

Contact: https://github.com/tchilzer2 · tchilzer2@gmail.com · Discord: lightsoldier1779 (community server:
https://discord.gg/TWa6tRzSux)

| Who | What | Where | Version |
|---|---|---|---|
| | | | |
