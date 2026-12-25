import json, os, sys, time
from collections import Counter
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix

ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'research/experiments/w37-3ovoid-plane-20261205'))
import wplane
geo = wplane.build(7)
geom_lines = geo['iso_lines']
BASE = os.path.join(ROOT, 'research/experiments/w37-symmetric-m4-covers-20261226/output')
names = ['B_pseudo', 'p3_00', 'p3_01', 'p5_02']
covers = {}
for n in names:
    j = json.load(open(os.path.join(BASE, n + '_inv_m4.json')))
    covers[n] = sorted(set(int(x) for x in j['lines']))
Y0 = set(int(x) for x in json.load(open(os.path.join(ROOT, 'research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json')))['solution'])

def load_matrix(line_subset):
    # 400 x len(T)
    M = np.zeros((400, len(line_subset)), dtype=np.int8)
    for k, l in enumerate(line_subset):
        for p in geom_lines[l]:
            M[p, k] = 1
    return M

for n in names:
    C = covers[n]
    for side, T in [('C', C), ('D', sorted(set(range(400)) - set(C)))]:
        Bm = load_matrix(T)
        # spread subset: exactly1 per point
        t0 = time.time()
        res = milp(c=np.zeros(len(T)), integrality=np.ones(len(T)), bounds=Bounds(0, 1),
                   constraints=LinearConstraint(csr_matrix(Bm), np.ones(400), np.ones(400)),
                   options={'presolve': True, 'time_limit': 20})
        status = {0: 'optimal', 1: 'limit', 2: 'infeasible', 3: 'unbounded', 4: 'other'}.get(res.status, str(res.status))
        line = f'{n} {side}: spread_subset status={status} time={time.time()-t0:.2f}'
        if res.x is not None:
            sel = [T[k] for k in range(len(T)) if res.x[k] > 0.5]
            line += f' size={len(sel)} overlapY0={len(set(sel)&Y0)}'
        print(line)

# max overlap of a 2-cover with each new C, via MILP on all 400 lines
A = np.zeros((400, 400), dtype=np.int8)
for l in range(400):
    for p in geom_lines[l]:
        A[p, l] = 1
for n in names:
    Cset = set(covers[n])
    obj = np.array([-1.0 if l in Cset else 0.0 for l in range(400)])
    t0 = time.time()
    res = milp(c=obj, integrality=np.ones(400), bounds=Bounds(0, 1),
               constraints=LinearConstraint(csr_matrix(A), np.full(400, 2), np.full(400, 2)),
               options={'presolve': True, 'time_limit': 30, 'mip_rel_gap': 0.0})
    status = {0: 'optimal', 1: 'limit', 2: 'infeasible', 3: 'unbounded', 4: 'other'}.get(res.status, str(res.status))
    line = f'{n}: max-overlap-2cover status={status} time={time.time()-t0:.2f}'
    if res.x is not None:
        sel = [l for l in range(400) if res.x[l] > 0.5]
        H = set(sel)
        line += f' overlapC={len(H & Cset)} overlapD={len(H & (set(range(400))-Cset))} overlapY0={len(H & Y0)} fun={res.fun}'
    if getattr(res, 'mip_dual_bound', None) is not None:
        line += f' dual={res.mip_dual_bound}'
    print(line)
