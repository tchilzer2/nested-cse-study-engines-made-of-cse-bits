"""Step 3 exploratory (NOT pre-registered; prompted by the final review): which wrap bits carry the ANDs in the
scored trees. For every tree of results/S3_trees.jsonl and every wrap (node, unit k): is the wrap, as a function of
the tree's bits, non-linear (ANF degree >= 2), and does it feed a flip? Label wraps have a data-sheet law (half-circle
law, A4): every beta, and gamma at k = 1 (the partial construct is then the first child alone, so its wrap is that
child's label wrap). gamma at k >= 2 (the tick of two or more units coupled) has no data-sheet law yet. Writes results/S3_x_gamma.json."""
import json
from collections import Counter

from common import RESULTS, all_bits, anf, degree, parts, tree_from_spec
from ncse import nested
from ncse.carry import wraps

nested.LABEL = "smaller"
byname = {p.name: p for p in parts()}
C = Counter()
for line in (RESULTS / "S3_trees.jsonl").read_text(encoding="utf-8").splitlines():
    r = json.loads(line)
    tree = tree_from_spec(r["spec"], byname)
    nb = tree.n_bits()
    tab = {}
    for b in all_bits(nb):
        for w in wraps(tree, b):
            t = tab.setdefault((w["node"], w["k"]), dict(beta=[], gamma=[], flip=[]))
            for key in ("beta", "gamma", "flip"):
                t[key].append(w[key])
    nl_label = nl_part = nl_part_flip = nl_label_flip = 0
    for (node, k), t in tab.items():
        db, dg, df = (degree(anf(t[x], nb)) for x in ("beta", "gamma", "flip"))
        label_nl = db >= 2 or (k == 1 and dg >= 2)
        part_nl = k >= 2 and dg >= 2
        nl_label += label_nl
        nl_part += part_nl
        nl_label_flip += label_nl and df >= 2
        nl_part_flip += part_nl and df >= 2
    C["trees"] += 1
    C["trees_nonlinear_label_wrap"] += nl_label > 0
    C["trees_nonlinear_partial_wrap_k2"] += nl_part > 0
    C["nonlinear_label_wraps_feeding_nonlinear_flip"] += nl_label_flip
    C["nonlinear_partial_wraps_k2_feeding_nonlinear_flip"] += nl_part_flip
    C["trees_with_and"] += r["eng_degree"] >= 2
    C["trees_with_and_with_a_k2_partial_wrap_flip"] += r["eng_degree"] >= 2 and nl_part_flip > 0
    C["trees_with_and_only_via_k2_partial_wraps"] += r["eng_degree"] >= 2 and nl_part_flip > 0 and nl_label_flip == 0
res = dict(note="exploratory, not pre-registered (prompted by the final review)", summary=dict(C))
(RESULTS / "S3_x_gamma.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps(res, indent=1))
