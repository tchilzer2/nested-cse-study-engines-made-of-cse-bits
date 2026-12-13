"""Step 3 exploratory (NOT pre-registered): why no AND3/OR3/MUX in S2b. For every sampled 4-part core, ask whether ANY
starting tick tau0 (not only the real one) would make the half-circle function AND3, OR3, MAJ3 or MUX with its real
steps D. Same 300,000 quadruples as S2b (seed 3). Writes results/S3_x_and3.json."""
import json
import random
from fractions import Fraction

from common import RESULTS, parts
from ncse.carry import tick_law
from ncse.gates import GATES3

P = parts()


def possible(D, L, table):
    """Is there a tau0 with [ (tau0 + subset sum) mod L >= L/2 ] == table for all 8 subsets?"""
    sums = [sum(D[i] for i in range(3) if k >> i & 1) % L for k in range(8)]
    # the function only changes when tau0 crosses L/2 - s or L - s for some sum s: test one tau0 in each gap
    cuts = sorted({(L // 2 - s) % L for s in sums} | {(L - s) % L for s in sums})
    for c in cuts:
        f = tuple(int((c + s) % L >= L // 2) for s in sums)
        if f == table:
            return True
    return False


rng = random.Random(3)
quads = [rng.sample(P, 4) for _ in range(300_000)]
want = {k: GATES3[k] for k in ("AND3", "OR3", "MAJ3", "MUX")}
found = {k: 0 for k in want}
real = {k: 0 for k in want}
for q in quads:
    law = tick_law(q)
    for k, t in want.items():
        if possible(law["D"], law["L"], t):
            found[k] += 1
# step structure: D_i / L = k / q_i with q_i = L / lcm(other periods), the private part of T_i (odd)
import math
from collections import Counter
from ncse.lab.cse import CSE
srng, n_steps, bad, odd_bad, zero, dens = random.Random(9), 0, 0, 0, 0, Counter()
for _ in range(20000):
    q = srng.sample(P, srng.choice([3, 4, 5]))
    law, c = tick_law(q), CSE(q)
    L = law["L"]
    for i, D in zip(c.written, law["D"]):
        qi = L // math.lcm(*[p.T for j, p in enumerate(q) if j != i])
        n_steps += 1
        bad += (D * qi) % L != 0
        odd_bad += qi % 2 == 0
        zero += D == 0
        dens[L // math.gcd(D, L) if D else 1] += 1
res = dict(note="exploratory, not pre-registered", cores=len(quads), cores_where_some_tau0_gives=found,
           steps=dict(cores=20000, seed=9, steps=n_steps, denominator_not_dividing_private_part=bad,
                      even_private_part=odd_bad, zero_steps=zero,
                      top_denominators=[[d, v] for d, v in dens.most_common(15)]))
(RESULTS / "S3_x_and3.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print(res)
