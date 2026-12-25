import json, glob, itertools, os, sys
from collections import Counter
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'research/experiments/w37-3ovoid-plane-20261205'))
import wplane
geo = wplane.build(7)
pts = geo['pts']; geom_lines = geo['iso_lines']
print('geometry', len(pts), len(geom_lines), type(geom_lines[0]), len(geom_lines[0]))

BASE = os.path.join(ROOT, 'research/experiments/w37-symmetric-m4-covers-20261226/output')
names = ['B_pseudo', 'p3_00', 'p3_01', 'p5_02']
covers = {}
meta = {}
for n in names:
    j = json.load(open(os.path.join(BASE, n + '_inv_m4.json')))
    covers[n] = set(int(x) for x in j['lines'])
    meta[n] = j
    fixed = [v[0] for v in j['variables'] if len(v) == 1]
    inC = [l for l in fixed if l in covers[n]]
    print('===', n, 'fixed lines=', len(fixed), fixed, 'in C count=', len(inC), inC,
          'complement in D fixed count=', len(fixed) - len(inC))

# incidence matrix points x lines
A = np.zeros((400, 400), dtype=np.int8)
for li, L in enumerate(geom_lines):
    A[list(L), li] = 1
print('incidence col sums unique', set(A.sum(axis=0).tolist()), 'row sums unique', set(A.sum(axis=1).tolist()))
Y0 = set(int(x) for x in json.load(open(os.path.join(ROOT, 'research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json')))['solution'])
print('Y0', len(Y0))

# pairwise intersections among new C, D and known 12/36 later
for a, b in itertools.combinations(names, 2):
    Ca, Cb = covers[a], covers[b]
    Da, Db = set(range(400)) - Ca, set(range(400)) - Cb
    inter = Ca & Cb
    load = A[:, sorted(inter)].sum(axis=1)
    print(f'{a} & {b}: inter={len(inter)} load hist={dict(sorted(Counter(load.tolist()).items()))} | Ca & Db={len(Ca & Db)} | Da & Cb={len(Da & Cb)} | Da & Db={len(Da & Db)}')

for n in names:
    C = covers[n]; D = set(range(400)) - C
    interY = C & Y0
    load = A[:, sorted(interY)].sum(axis=1)
    print(n, 'Y0 intersect', len(interY), 'load hist', dict(sorted(Counter(load.tolist()).items())),
          'C\\Y0', len(C - Y0), 'Y0\\C', len(Y0 - C))

# spectra of line intersection graph and point graph for each C
for n in names:
    C = sorted(covers[n])
    setC = [set(geom_lines[li]) for li in C]
    G = np.zeros((200, 200), dtype=np.int8)
    for i in range(200):
        for k in range(i + 1, 200):
            if setC[i] & setC[k]:
                G[i, k] = G[k, i] = 1
    ev = np.linalg.eigvalsh(G.astype(float))
    evr = np.round(ev, 6)
    cnt = Counter(evr.tolist())
    print(n, 'line graph eigenvalues (rounded):', sorted(cnt.items()))
    # point skeleton graph: 400 points, edge if on selected line
    P = np.zeros((400, 400), dtype=np.int8)
    for li in C:
        L = list(geom_lines[li])
        for a in L:
            for b in L:
                if a != b:
                    P[a, b] = 1
    evp = np.linalg.eigvalsh(P.astype(float))
    cntp = Counter(np.round(evp, 5).tolist())
    print(n, 'point graph spectrum distinct:', sorted(cntp.items())[:30], '... n distinct=', len(cntp))
