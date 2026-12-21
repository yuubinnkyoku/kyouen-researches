"""Direct ILP (SciPy/HiGHS) for the minimum blocking set inside the double pencil D(77,146)."""
import json, os
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

HERE = os.path.dirname(os.path.abspath(__file__))
BOARD = os.path.abspath(os.path.join(HERE, '..', '..', 'w35-close-k1-tau-20261201', 'independent_tau', 'board.txt'))
rows = [list(map(int, l.split())) for l in open(BOARD) if l.strip()]
N, M = rows[0]
BL = [tuple(sorted(r)) for r in rows[1:]]
nbr = [0]*N
for L in BL:
    mask = sum(1 << p for p in L)
    for p in L: nbr[p] |= mask
for p in range(N): nbr[p] &= ~(1 << p)
x, y = 77, 146
Px = nbr[x] | (1 << x); Py = nbr[y] | (1 << y)
D = [p for p in range(N) if ((Px | Py) >> p) & 1]
assert len(D) == 56
pos = {p: i for i, p in enumerate(D)}
A = np.zeros((M, len(D)))
for li, L in enumerate(BL):
    for p in L:
        if p in pos: A[li, pos[p]] = 1
empty = [li for li in range(M) if A[li].sum() == 0]
print('lines with empty intersection with D:', empty)
assert not empty
c = np.ones(len(D))
cons = LinearConstraint(A, lb=np.ones(M), ub=np.full(M, np.inf))
res = milp(c=c, integrality=np.ones(len(D)), bounds=Bounds(0, 1), constraints=cons,
           options={'time_limit': 60})
print('min ILP status:', res.status, res.message, 'objective:', res.fun)
sol = [D[i] for i in range(len(D)) if res.x[i] > 0.5]
print('solution size:', len(sol), 'blocking:', all(set(sol) & set(L) for L in BL))
assert abs(res.fun - 29) < 1e-6
# infeasibility with at most 28
res28 = milp(c=c, integrality=np.ones(len(D)), bounds=Bounds(0, 1),
             constraints=[cons, LinearConstraint(np.ones((1, len(D))), lb=0, ub=28)],
             options={'time_limit': 60})
print('<=28 status:', res28.status, res28.message)
assert res28.status == 2  # infeasible
out = {'D_size': len(D), 'min': float(res.fun), 'solution': sorted(sol),
       'status': int(res.status), 'le28_status': int(res28.status), 'le28_message': res28.message}
with open(os.path.join(HERE, 'pencil_ilp.json'), 'w') as f:
    json.dump(out, f)
print('wrote pencil_ilp.json')
