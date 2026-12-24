"""Search for a symplectic matrix over F_7 whose induced collineation has
order >= 100 (towards a Singer cycle of order 400).  Keep searching until found
or 500 symplectic matrices tried.

    python singer_search2.py
"""
import json, os, sys, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane

q = 7
J = np.array([[0,0,1,0],[0,0,0,1],[-1,0,0,0],[0,-1,0,0]], dtype=int) % q

def matinv(M):
    n=4
    A = np.hstack([M.copy(), np.eye(n,dtype=int)]) % q
    for col in range(n):
        piv=None
        for r in range(col,n):
            if A[r,col]%q!=0: piv=r;break
        if piv is None: return None
        A[[col,piv]]=A[[piv,col]]
        invpivot=pow(int(A[col,col]),-1,q)
        A[col]=(A[col]*invpivot)%q
        for r in range(n):
            if r!=col and A[r,col]%q!=0:
                A[r]=(A[r]-A[r,col]*A[col])%q
    return A[:,n:].astype(int)%q

def is_symplectic(M):
    MtJM=(M.T@J@M)%q
    lam=int(MtJM[0,2])%q
    if lam==0: return False,None
    if np.array_equal(MtJM%q,(lam*J)%q): return True,lam
    return False,None

def apply_M(M,p_vec):
    return wplane.canon(list((M@np.array(p_vec,dtype=int))%q), q)

geo=wplane.build(q); pts=geo["pts"]; idx={p:i for i,p in enumerate(pts)}
npts=len(pts)

random.seed(1)
best=None; tried=0; sym_count=0
while sym_count < 500 and tried < 2000000:
    tried+=1
    M=np.random.randint(0,q,(4,4))
    Minv=matinv(M)
    if Minv is None: continue
    ok,lam=is_symplectic(M)
    if not ok: continue
    sym_count+=1
    # point perm
    perm=[]
    bad=False
    for p in pts:
        np_=apply_M(M,list(p))
        if np_ not in idx: bad=True;break
        perm.append(idx[np_])
    if bad: continue
    # order
    power=list(range(npts)); order=None
    for k in range(1,npts+2):
        if k==1:
            power=perm[:]
        else:
            power=[perm[power[i]] for i in range(npts)] if False else [perm[x] for x in power]
        # simpler: iterate
    # compute order properly
    cur=list(range(npts)); order=0
    for k in range(1,npts+2):
        cur=[perm[cur[i]] for i in range(npts)] if k>1 else perm[:]
        if k==1: cur=perm[:]
        if all(cur[i]==i for i in range(npts)):
            order=k; break
    if order is None: order=npts+1
    if best is None or order>best[0]:
        best=(order,M,perm)
        print(f"sym #{sym_count}: order={order}")
    if order>=200:
        print("Found high-order matrix, order", order)
        break

if best is None:
    print("none"); sys.exit(0)
order,M,perm=best
print("BEST order", order)
# orbit decomposition
visited=[False]*npts; orbits=[]
for i in range(npts):
    if visited[i]: continue
    orb=[]; j=i
    while not visited[j]:
        visited[j]=True; orb.append(j); j=perm[j]
    orbits.append(orb)
print("num orbits", len(orbits), "sizes", sorted(set(len(o) for o in orbits)))
rec={"best_order":order,"num_orbits":len(orbits),"orbit_sizes":sorted(len(o) for o in orbits),
     "sym_matrices_tried":sym_count,"total_trials":tried}
json.dump(rec, open(os.path.join(HERE,"output","singer_search2.json"),"w"), indent=1)
np.save(os.path.join(HERE,"output","singer_M2.npy"), M)
print("saved")
