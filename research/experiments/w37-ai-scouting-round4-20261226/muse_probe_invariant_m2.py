"""Scout probe: g-invariant line-side 2-cover feasibility for the four involution classes."""
import os, sys, time, itertools
from collections import Counter
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix

ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'research/experiments/w37-3ovoid-plane-20261205'))
import wplane
geo = wplane.build(7)
pts = geo['pts']; geom_lines = geo['iso_lines']
point_idx = {tuple(p): i for i, p in enumerate(pts)}
pair_to_line = {}
for li, L in enumerate(geom_lines):
    for a, b in itertools.combinations(L, 2):
        pair_to_line[(a, b)] = li
inv7 = [0, 1, 4, 5, 2, 3, 6]

def canonical(v):
    v = [int(x) % 7 for x in v]
    for x in v:
        if x:
            ip = inv7[x]
            return tuple((x * ip) % 7 for x in v)
    raise ValueError('zero')

def image_line(M, li):
    u, v = geom_lines[li][0], geom_lines[li][1]
    iu = point_idx[canonical(np.array(M, dtype=int) @ np.array(pts[u], dtype=int))]
    iv = point_idx[canonical(np.array(M, dtype=int) @ np.array(pts[v], dtype=int))]
    return pair_to_line[(min(iu, iv), max(iu, iv))]

MATS = {
    'A_inner_diag': [[1,0,0,0],[0,6,0,0],[0,0,1,0],[0,0,0,6]],
    'B_pseudo': [[0,0,6,0],[0,0,0,6],[1,0,0,0],[0,1,0,0]],
    'C_outer': [[1,0,0,0],[0,1,0,0],[0,0,6,0],[0,0,0,6]],
    'D_class4': [[0,0,0,1],[0,0,6,0],[0,1,0,0],[6,0,0,0]],
}
for name,M in MATS.items():
    seen=set(); orbits=[]
    for li in range(400):
        if li in seen: continue
        im=image_line(M,li); seen.add(li); seen.add(im)
        orbits.append(tuple(sorted(set([li,im]))))
    orbits=sorted(set(orbits)); n=len(orbits)
    Mat=np.zeros((400,n),dtype=np.int16)
    for j,O in enumerate(orbits):
        for l in O:
            for p in geom_lines[l]:
                Mat[p,j]+=1
    for m,label in [(2,'m2'),(4,'m4')]:
        t0=time.time()
        res=milp(c=np.zeros(n),integrality=np.ones(n),bounds=Bounds(0,1),
                 constraints=LinearConstraint(csr_matrix(Mat),np.full(400,m),np.full(400,m)),
                 options={'presolve':True,'time_limit':15})
        status={0:'optimal',1:'limit',2:'infeasible',3:'unbounded',4:'other'}.get(res.status,str(res.status))
        line=f'[invariant {label} {name}] orbits={n} status={status} time={time.time()-t0:.2f}'
        if res.x is not None:
            chosen=[j for j in range(n) if res.x[j]>0.5]
            sel=[l for j in chosen for l in orbits[j]]
            nfixed=sum(1 for j in chosen if len(orbits[j])==1)
            line += f' lines={len(sel)} chosen_fixed_orbits={nfixed}'
        print(line, flush=True)
