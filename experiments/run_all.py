"""Reproduce everything: E0-E4, the charts, the tests and the report check, then write results/run_log.txt with the
environment, the time each step took and a SHA-256 of every result file.

Usage (from the repository root): python experiments/run_all.py
"""
import hashlib
import platform
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STEPS = ["experiments/e0_catalog.py", "experiments/e1_study.py", "experiments/e2_shapers.py",
         "experiments/e3_local_time_law.py", "experiments/e4_rules.py", "experiments/charts.py",
         "tests/test_nested.py", "experiments/verify_report.py"]

log = []
for s in STEPS:
    t0 = time.time()
    p = subprocess.run([sys.executable, s], cwd=ROOT, capture_output=True, text=True)
    dt = time.time() - t0
    log.append(f"{s}: exit {p.returncode}, {dt:.1f} s")
    print(log[-1], flush=True)
    if p.returncode:
        print(p.stdout[-3000:], p.stderr[-3000:])
        sys.exit(p.returncode)

import numpy  # noqa: E402

env = [f"python {platform.python_version()} ({platform.system()} {platform.release()}, {platform.machine()})",
       f"numpy {numpy.__version__}"]
try:
    import matplotlib
    env.append(f"matplotlib {matplotlib.__version__}")
except ImportError:
    pass
hashes = []
for f in sorted((ROOT / "results").glob("*")):
    if f.name != "run_log.txt":
        hashes.append(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  results/{f.name}")
for f in sorted((ROOT / "charts").glob("*.png")):
    hashes.append(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  charts/{f.name}  (PNG bytes may differ across matplotlib versions)")
(ROOT / "results" / "run_log.txt").write_text(
    "Nested CSE study, initial testing: full run\n" + time.strftime("%Y-%m-%d %H:%M:%S %z") + "\n\n" +
    "\n".join(env) + "\n\n" + "\n".join(log) + "\n\nSHA-256\n" + "\n".join(hashes) + "\n", encoding="utf-8")
print("all steps passed; results/run_log.txt written")
