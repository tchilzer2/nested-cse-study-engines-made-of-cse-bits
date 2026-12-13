"""Reproduce Step 3: the development check, both scored runs, the exploratory follow-up, the data sheets, the charts,
the tests and the number check, then write results/run_log_step3.txt (environment, timings, SHA-256 of results).

Usage (from the repository root): python experiments/run_step3.py
"""
import hashlib
import platform
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STEPS = ["experiments/s3_dev.py", "experiments/s3_tests.py", "experiments/s3_x_gamma.py", "experiments/s3_toybox.py", "experiments/s3_x_and3.py",
         "experiments/s3_datasheets.py", "experiments/charts_step3.py", "tests/test_carry.py", "tests/test_gates.py",
         "experiments/verify_step3.py"]
FILES = ["S3_dev.json", "S3_results.json", "S3_trees.jsonl", "S3_toybox.json", "S3_x_and3.json", "S3_x_gamma.json"]

log = []
for s in STEPS:
    t0 = time.time()
    p = subprocess.run([sys.executable, s], cwd=ROOT,
                       capture_output=True, text=True)
    log.append(f"{s}: exit {p.returncode}, {time.time() - t0:.1f} s")
    print(log[-1], flush=True)
    if p.returncode:
        print(p.stdout[-3000:], p.stderr[-3000:])
        sys.exit(p.returncode)

import numpy  # noqa: E402
env = [f"python {platform.python_version()}", f"numpy {numpy.__version__}", f"platform {platform.platform()}"]
sha = [f"{n}: {hashlib.sha256((ROOT / 'results' / n).read_bytes()).hexdigest()}" for n in FILES]
(ROOT / "results" / "run_log_step3.txt").write_text("\n".join(env + [""] + log + [""] + sha) + "\n", encoding="utf-8")
print("\n".join(sha))
