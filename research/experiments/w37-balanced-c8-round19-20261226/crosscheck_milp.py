#!/usr/bin/env python3
"""Independent cross-check of the C8 balanced-slice INFEASIBLE results using
SciPy/HiGHS MILP (different solver stack from OR-Tools CP-SAT)."""
import itertools, json, sys, time
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-other-sym-round14-20261226"))
import symlib

geo = symlib.Geo()
el = json.loads((OUT / "element_and_calibration.json").read_text())
eidx = int(sys.argv[1]) if len(sys.argv) > 1 else 0
tlim = float(sys.argv[2]) if len(sys.argv) > 2 else 20.0
if eidx == 0:
    lorbs = el["line_orbits_all"]
else:
    t = np.array(el["elements_found"][eidx]["M"], dtype=int)
    lorbs = symlib.orbit_partition(symlib.apply_matrix(geo, t)[0])
long_orbs = [o for o in lorbs if len(o) == 8]
short = sorted(l for o in lorbs if len(o) < 8 for l in o)
long_lines = sorted(l for o in long_orbs for l in o)
pos = {l: i for i, l in enumerate(long_lines)}
orb_vars = [[pos[l] for l in o] for o in long_orbs]
inc = [[] for _ in range(400)]
for l in long_lines:
    for p in geo.lines[l]:
        inc[p].append(pos[l])
choices = list(itertools.combinations(short, 2))
out = []
t0 = time.time()
for i, ch in enumerate(choices):
    load = [0] * 400
    for l in ch:
        for p in geo.lines[l]:
            load[p] += 1
    A = lil_matrix((49 + 400, 392))
    lb = np.zeros(49 + 400)
    ub = np.zeros(49 + 400)
    for r, vs in enumerate(orb_vars):
        A[r, vs] = 1
        lb[r] = ub[r] = 2
    for p in range(400):
        r = 49 + p
        A[r, inc[p]] = 1
        lb[r] = ub[r] = 2 - load[p]
    A = A.tocsr()
    res = milp(c=np.zeros(392), integrality=np.ones(392), bounds=Bounds(0, 1),
               constraints=LinearConstraint(A, lb, ub),
               options=dict(time_limit=tlim, presolve=True, disp=False))
    status = {0: "OPTIMAL", 1: "LIMIT", 2: "INFEASIBLE", 3: "UNBOUNDED", 4: "ERROR"}.get(res.status, str(res.status))
    out.append(dict(choice_index=i, choice=list(ch), status=status, message=str(res.message), elapsed=None))
    print(i, ch, status, res.message, flush=True)
    (OUT / f"crosscheck_milp_e{eidx}.json").write_text(json.dumps(dict(element_index=eidx, time_limit=tlim,
        elapsed=round(time.time() - t0, 2), results=out), indent=1) + "\n")
print("TOTAL element", eidx, dict(Counter(r["status"] for r in out)), "elapsed", round(time.time() - t0, 2), flush=True)
