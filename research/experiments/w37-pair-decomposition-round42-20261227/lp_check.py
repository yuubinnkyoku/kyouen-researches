import sys, os, time, json
sys.path.insert(0, os.path.dirname(__file__))
from lib_residual import analyze
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

A = analyze()
lines = A['lines']; cand = A['cand']; dem = A['dem']
pvs = [j for j, l in A['pair_vars']]
rows = []
with open(os.path.join(os.path.dirname(__file__), 'root_pair_orbits.tsv')) as f:
    for line in f:
        if line.startswith('#') or not line.strip(): continue
        parts = line.rstrip('\n').split('\t')
        rows.append(dict(idx=int(parts[0]), k=int(parts[1]), mask=int(parts[2]), pairs=parts[3], orbit_size=int(parts[4]), known=int(parts[5]), count=int(parts[6])))

# Equality constraints: for each point p with dem>0: sum_{j: p in line(cand[j])} x_j = dem[p]
# D0 rows omitted (no incident vars).
Aeq = lil_matrix((400, 372), dtype=float)
for j, l in enumerate(cand):
    for p in lines[l]:
        Aeq[p, j] = 1.0
Aeq = Aeq.tocsr()
beq = dem.astype(float)
out = []
for r in rows:
    bounds = [(0, 1)] * 372
    for i, j in enumerate(pvs):
        v = 1 if (r['mask'] >> i) & 1 else 0
        bounds[j] = (v, v)
    t = time.time()
    res = linprog(np.zeros(372), A_eq=Aeq, b_eq=beq, bounds=bounds, method='highs')
    dt = time.time() - t
    ok = res.status == 0
    out.append(dict(idx=r['idx'], k=r['k'], mask=r['mask'], known=r['known'], lp_feasible=bool(ok), status=int(res.status), dt=dt))
    print('idx', r['idx'], 'k', r['k'], 'mask', r['mask'], 'known', r['known'], 'LP', 'FEAS' if ok else 'INFEAS', 'status', res.status, round(dt, 3), flush=True)
print('LP infeasible orbits:', [o['idx'] for o in out if not o['lp_feasible']], 'of', len(out))
print('LP feasible excluded orbits:', [(o['idx'], o['k'], o['mask']) for o in out if o['lp_feasible'] and not o['known']])
json.dump(out, open(os.path.join(os.path.dirname(__file__), 'lp_check_results.json'), 'w'), indent=1)
