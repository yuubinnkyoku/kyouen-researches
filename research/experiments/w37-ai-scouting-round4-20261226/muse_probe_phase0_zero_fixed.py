"""Scout probe Phase 0: does an involution g have a g-invariant m4 cover containing
NO g-fixed line? Necessary for g-swapped decomposition C=H disjoint g(H)."""
import os, sys, time, itertools, json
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

for name, M in MATS.items():
    seen=set(); fixed=[]; pairs=[]
    for li in range(400):
        if li in seen: continue
        im=image_line(M,li); seen.add(li); seen.add(im)
        if im==li: fixed.append(li)
        else: pairs.append(tuple(sorted((li,im))))
    pairs=sorted(set(pairs))
    # verify map involution
    for a,b in pairs:
        assert image_line(M,a)==b and image_line(M,b)==a
    for l in fixed: assert image_line(M,l)==l
    # invariant m4 with fixed lines forced out: only pair vars
    n=len(pairs)
    Mat=np.zeros((400,n),dtype=np.int16)
    for j,(a,b) in enumerate(pairs):
        for l in (a,b):
            for p in geom_lines[l]:
                Mat[p,j]+=1
    t0=time.time()
    res=milp(c=np.zeros(n),integrality=np.ones(n),bounds=Bounds(0,1),
             constraints=LinearConstraint(csr_matrix(Mat),np.full(400,4),np.full(400,4)),
             options={'presolve':True,'time_limit':20})
    status={0:'optimal',1:'limit',2:'infeasible',3:'unbounded',4:'other'}.get(res.status,str(res.status))
    line=f'[Phase0 {name}] fixed={len(fixed)} pairs={len(pairs)} status={status} time={time.time()-t0:.2f}'
    if res.x is not None:
        sel=[]
        for j,(a,b) in enumerate(pairs):
            if res.x[j]>0.5: sel += [a,b]
        line += f' lines={len(sel)} loadhist={dict(sorted(Counter(Mat[:, [j for j in range(n) if res.x[j]>0.5]].sum(axis=1).tolist()).items()))}'
    print(line, flush=True)

# Also solve unforced g-invariant m4 for comparison (fixed lines allowed), 20s limit
for name, M in MATS.items():
    seen=set(); orbits=[]
    for li in range(400):
        if li in seen: continue
        im=image_line(M,li); seen.add(li); seen.add(im)
        orbits.append(tuple(sorted(set([li,im]))))
    orbits=sorted(set(orbits))
    n=len(orbits)
    Mat=np.zeros((400,n),dtype=np.int16)
    for j,O in enumerate(orbits):
        for l in O:
            for p in geom_lines[l]:
                Mat[p,j]+=1
    t0=time.time()
    # maximize fixed lines used to see if any solution can avoid all fixed (already Phase0); for unforced feasibility
    res=milp(c=np.zeros(n),integrality=np.ones(n),bounds=Bounds(0,1),
             constraints=LinearConstraint(csr_matrix(Mat),np.full(400,4),np.full(400,4)),
             options={'presolve':True,'time_limit':20})
    status={0:'optimal',1:'limit',2:'infeasible',3:'unbounded',4:'other'}.get(res.status,str(res.status))
    line=f'[Unforced {name}] orbits={n} status={status} time={time.time()-t0:.2f}'
    if res.x is not None:
        chosen=[j for j in range(n) if res.x[j]>0.5]
        sel=[l for j in chosen for l in orbits[j]]
        nfixed=sum(1 for j in chosen if len(orbits[j])==1)
        line += f' lines={len(sel)} chosen_fixed_orbits={nfixed}'
    print(line, flush=True)
