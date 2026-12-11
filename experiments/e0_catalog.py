"""E0: the 51 certified parts used as leaves, with their data sheets (planes, dials, periods, ticks, class words).
Writes results/E0_parts_catalog.json."""
import json

from common import RESULTS, parts

sheets = [p.sheet() for p in parts()]
(RESULTS / "E0_parts_catalog.json").write_text(json.dumps(sheets, indent=1), encoding="utf-8")
print(len(sheets), "parts; all two-state:", all(s["N"] == 2 for s in sheets))
