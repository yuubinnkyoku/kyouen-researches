"""Computational witness that Sp(4,7) is transitive on the 400 isotropic lines of the
frame system: BFS orbit of line 0 under the 400 symplectic transvections
tau_v(x) = x + <x,v> v (mod 7), v ranging over all 400 projective points.

Only used to justify the existence-preserving symmetry break x_0=1 in the CP-SAT model.
"""
import os, sys, json
from collections import deque
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import geom
pts, lines, y0, A = geom.incidence()
idx = {p: i for i, p in enumerate(pts)}
lidx = {frozenset(L): li for li, L in enumerate(lines)}
assert len(lidx) == 400

def canon(v):
    v = [c % 7 for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, 7)
            return tuple((x * inv) % 7 for x in v)
    raise ValueError('zero vector')

def symp(x, y):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % 7

# sanity: frame lines are exactly the isotropic lines
assert all(symp(pts[i], pts[j]) == 0 for L in lines for i in L for j in L)

gens = []  # each generator: permutation of line indices
for v in pts:
    # point permutation for transvection tau_v
    pp = []
    for x in pts:
        c = symp(x, v)
        y = tuple((x[k] + c * v[k]) % 7 for k in range(4))
        pp.append(idx[canon(y)])
    assert sorted(pp) == list(range(400))
    lm = []
    for L in lines:
        im = frozenset(pp[p] for p in L)
        lm.append(lidx[im])
    assert sorted(lm) == list(range(400))
    gens.append(lm)

# BFS on lines
seen = {0}
dq = deque([0])
while dq:
    a = dq.popleft()
    for g in gens:
        b = g[a]
        if b not in seen:
            seen.add(b); dq.append(b)
res = dict(method='BFS orbit of line 0 under 400 transvections tau_v(x)=x+<x,v>v over F7 on frame_data.txt',
           num_generators=len(gens), orbit_size=len(seen), transitive=(len(seen) == 400),
           all_generators_bijective=True)
print(json.dumps(res))
json.dump(res, open(os.path.join(HERE, 'output', 'transitivity.json'), 'w'), indent=1)
