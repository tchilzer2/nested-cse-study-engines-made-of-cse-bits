"""Write the toybox data sheets from results/S3_toybox.json: toybox/TOYBOX.md (index), toybox/TOYBOX.json and one
toybox/<ID>.md per selected gadget. Nothing here is computed afresh except the plane lists of the parts."""
import json

from common import RESULTS, ROOT, parts
from ncse.lab.cse import CSE

TB = ROOT / "toybox"
TB.mkdir(exist_ok=True)
P = {p.name: p for p in parts()}
R = json.loads((RESULTS / "S3_toybox.json").read_text(encoding="utf-8"))


def gid(g):
    return f"TOY-{g['controls']}-{g['function']}"


def table_rows(g):
    n = g["controls"]
    names = "abc"[:n]
    out = [f"| {' | '.join(names)} | f (target flips) |", "|" + "---|" * (n + 1)]
    for k, v in enumerate(g["table"]):
        out.append("| " + " | ".join(str(k >> i & 1) for i in range(n)) + f" | {v} |")
    return "\n".join(out)


index, sheets, combined = [], [], []
for g in sorted(R["gadgets"], key=lambda g: (g["controls"], -g["degree"], g["function"])):
    i = gid(g)
    index.append(dict(id=i, **{k: g[k] for k in ("function", "table", "controls", "degree", "core", "host", "L",
                                                  "L_core", "tau0", "D", "ok", "complement",
                                                  "cores_with_this_function")}))
    parts_txt = "\n".join(f"* `{n}`: period {P[n].T:,}, planes " + ", ".join(f"{p}@{d}" for p, d in P[n].planes)
                          for n in g["core"] + [g["host"]])
    b10 = g.get("b10")
    written = [g["core"][i] for i in CSE([P[n] for n in g["core"]]).written]
    ctrl_txt = ", ".join(f"{'abc'[j]} = writes `{n}`" for j, n in enumerate(written))
    off_txt = ", ".join(f"{'abc'[j]}: {o}" for j, o in enumerate(g["ctrl_offset"]))
    sheet = f"""# {i}: {g['function']} gadget

**Gate:** {g['function']} on {g['controls']} control bit{'s' if g['controls'] > 1 else ''}, in reversible form:
target = w XOR f(controls). ANF degree {g['degree']}. **Verified:** {'yes' if g['ok'] else 'NO'} (exhaustive, every
write pattern; `ncse.gates.verify_gadget`).

## How to build it

Tree spec: `[[{', '.join(repr(n) for n in g['core'])}], {g['host']!r}]` (a gate core U over the first
{len(g['core'])} parts, coupled with the host part). Bit order: U's {g['controls']} own bits (the controls, in
`CSE.written` order: {ctrl_txt}), then V's own bit w (the target). Gate names refer to these write bits.

{parts_txt}

Period of the core L_core = {g['L_core']:,}; period of the gadget L = {g['L']:,}. Host rule: the host's period has
at least the core's power of 2, so the core's label wrap reaches the target.

## Why it is this gate (half-circle law)

The core's anchor tick is tau(w) = tau0 + sum w_i D_i (mod L_core), with tau0 = {g['tau0']:,} and
D = {', '.join(f'{d:,}' for d in g['D'])}. The target flips exactly when tau lands in the upper half
[L_core/2, L_core). Predicted from data sheets: {g['predicted']}; measured on the built gadget: {g['measured']}
{'(the measured table is the complement: a NOT on the target, which is a relabelling)' if g['complement'] else '(identical)'}.

{table_rows(g)}

## Checks

| Check | Result |
|---|---|
| Controls read back as written, up to a fixed offset | {g['controls_identity']} |
| Control read-back offset (1 = the relative state reads inverted) | {off_txt} |
| Target = w XOR f(controls), up to a constant | {g['target_ok']} |
| Matches the data-sheet prediction | {g['matches_prediction']} |
| No other non-linear row | {g['other_rows_affine']} |
| Reversible; configurations one to one | {g['reversible']}; {g['configs_one_to_one']} |
| Plane-by-plane CRT recheck of every roster | {g['b6'] if g['b6'] is not None else 'not run (L > 10^9)'} |
| Under a host with a smaller power of 2 ({g['low_host'] or 'none exists'}) | {('gate absorbed' if g['absorbed'] else 'NOT absorbed') if g['absorbed'] is not None else 'n/a'} |
| Inside bigger trees (composition) | {f"{b10['ok']} of {b10['trees']} trees keep the gate" if b10 else 'not tested (3-control gadgets)'} |

Cores in the search with this same function: {g['cores_with_this_function']:,}.
"""
    if g["controls"] == 2 or not g["function"].startswith("f"):
        (TB / f"{i}.md").write_text(sheet, encoding="utf-8")
        index[-1]["sheet"] = f"{i}.md"
    else:
        combined.append(sheet.replace("\n# ", "\n## ").replace("\n## ", "\n### ", 0))
        index[-1]["sheet"] = "TOYBOX_3_CONTROLS_ALL.md#" + i.lower()
    sheets.append(i)

(TB / "TOYBOX_3_CONTROLS_ALL.md").write_text(
    "# Three-control gadgets without a common name (all in one file)\n\nEach section is one gadget's data sheet; "
    "functions are named f + truth table (index k = a + 2b + 4c).\n\n" + "\n---\n\n".join(combined), encoding="utf-8")
(TB / "TOYBOX.json").write_text(json.dumps(index, indent=1), encoding="utf-8")
rows = "\n".join(f"| [{x['id']}]({x['sheet']}) | {x['function']} | {x['controls']} | {x['degree']} | "
                 f"{x['L']:,} | {'yes' if x['ok'] else 'NO'} | {x['cores_with_this_function']:,} |" for x in index)
(TB / "TOYBOX.md").write_text(f"""# The toybox: gate gadgets for the nested CSE

Every gadget is a gate core (a little CSE whose own bits are the controls) under a host part. The core's label wrap
(the half-circle law) flips the target relation exactly when the gate's function is 1, so each gadget computes
target = w XOR f(controls). Built and verified by `experiments/s3_toybox.py`; data from `results/S3_toybox.json`.
One gadget per function found: the one with the smallest period.

| Gadget | Function | Controls | ANF degree | Period L | Verified | Cores with this function |
|---|---|---|---|---|---|---|
{rows}
""", encoding="utf-8")
print(len(sheets), "data sheets")
