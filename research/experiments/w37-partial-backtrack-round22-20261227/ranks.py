import sys, time
sys.path.insert(0, r"research/experiments/partial-backtrack-round22")
import common
import numpy as np
pts, lines, through, _ = common.get_geom()
M = np.zeros((400,400), dtype=np.int8)
for l,L in enumerate(lines):
    for p in L: M[p,l]=1
print("sum M", M.sum())
# rank mod2 via bitsets
t=time.time()
rows=[]
for p in range(400):
    v=0
    for l in through[p]: v |= 1<<l
    rows.append(v)
# gaussian elimination on rows
basis={}
rank=0
for v in rows:
    x=v
    while x:
        b=x.bit_length()-1
        if b in basis: x ^= basis[b]
        else:
            basis[b]=x; rank+=1; break
print("rank mod2", rank, "nullity", 400-rank, "time", time.time()-t)
# rank over Q via numpy (float) / sympy? use modular ranks p=3,5,7,11...
for q in (3,5,7,11,13):
    # gaussian mod q using numpy
    t=time.time()
    A=M.astype(np.int64)%q
    r=0
    for c in range(400):
        piv=np.nonzero(A[r:,c])[0]
        if len(piv)==0: continue
        i=r+piv[0]
        if i!=r: A[[r,i]]=A[[i,r]]
        inv=pow(int(A[r,c]), q-2, q)
        A[r]=(A[r]*inv)%q
        # eliminate below
        col=A[r+1:,c]
        nz=np.nonzero(col)[0]
        if len(nz):
            A[r+1+nz]=(A[r+1+nz]-np.outer(col[nz],A[r]))%q
        r+=1
        if r==400: break
    print("rank mod",q,r,"nullity",400-r,"time",round(time.time()-t,2))

