"""Simplified search for a high-order symplectic matrix (target order >= 100).
Tries up to 100 symplectic matrices.

    python singer_search3.py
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

random.seed(2)
best=None; tried=0; sym_count=0
while sym_count < 100 and tried < 500000:
    tried+=1
    M=np.random.randint(0,q,(4,4))
    if matinv(M) is None: continue
    ok,lam=is_symplectic(M)
    if not ok: continue
    sym_count+=1
    perm=[]; bad=False
    for p in pts:
        np_=apply_M(M,list(p))
        if np_ not in idx: bad=True;break
        perm.append(idx[np_])
    if bad: continue
    # order of perm
    cur=perm[:]; order=1
    while not all(cur[i]==i for i in range(npts)):
        cur=[perm[cur[i]] for i in range(npts)]
        order+=1
        if order>npts+5: break
    if best is None or order>best[0]:
        best=(order,M,perm)
    print(f"sym #{sym_count}: order={order}", flush=True)
    if order>=200:
        print("HIGH ORDER", order); break

if best is None:
    print("none"); sys.exit(0)
order,M,perm=best
print("BEST order", order)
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
json.dump(rec, open(os.path.join(HERE,"output","singer_search3.json"),"w"), indent=1)
np.save(os.path.join(HERE,"output","singer_M3.npy"), M)
print("saved")
