"""LP probes on the exact-2-cover polytope over 300 free lines."""
import time, json
import numpy as np
import geom
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix

d, Zfree, U, E = geom.zfree_seed()
free = sorted(set(Zfree) | set(U))
A = d['A'][:, free].astype(float)
m, n = A.shape
zf = set(Zfree)
res = {}
rng = np.random.default_rng(7)

# 1) random LP objectives
for k in range(6):
    c = rng.normal(size=n) if k else np.zeros(n)
    t = time.time()
    r = linprog(c, A_eq=A, b_eq=np.full(400, 2.0), bounds=(0, 1), method='highs')
    dt = time.time() - t
    if r.success:
        x = r.x
        frac = np.sum((x > 1e-6) & (x < 1 - 1e-6))
        rec = dict(k=k, status=r.status, obj=float(r.fun), frac_vars=int(frac), sumx=float(x.sum()), wall=round(dt, 3),
                   hist=[int(np.sum(np.abs(x - v) < 1e-6)) for v in (0, 1)], maxfrac=float(np.max(np.minimum(x, 1 - x))))
        print('LP', rec, flush=True)
        res['lp_%d' % k] = rec
        if k == 1:
            json.dump(dict(free=free, x=x.tolist()), open('lp_random1.json', 'w'))
    else:
        print('LP fail', r.message, flush=True)
        res['lp_%d' % k] = dict(fail=r.message)

# 2) LP min edit from Zfree
edit = np.array([-1.0 if l in zf else 1.0 for l in free])
r = linprog(edit, A_eq=A, b_eq=np.full(400, 2.0), bounds=(0, 1), method='highs')
print('min edit LP success', r.success, 'obj', r.fun, 'frac', int(np.sum((r.x > 1e-6) & (r.x < 1 - 1e-6))), flush=True)
res['min_edit_lp'] = dict(obj=float(r.fun), frac=int(np.sum((r.x > 1e-6) & (r.x < 1 - 1e-6))))
if r.success:
    json.dump(dict(free=free, x=r.x.tolist()), open('lp_minedit.json', 'w'))
# 3) LP with lower bounds x_e >=? and Zfree fixed variables? no
json.dump(res, open('lp_probe_results.json', 'w'), indent=1)
