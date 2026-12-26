#!/usr/bin/env python3
"""HiGHS MILP: minimize support sum(P+N) over signed kernel vectors x=P-N, Mx=0, P0=1.
With a cutoff sum(P+N)<=S optionally. Any solution of support<48 is a new trade-like relation."""
import sys, json, time
from pathlib import Path
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csc_matrix
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import common
pts, lines, through, _=common.get_geom()
# vars: P0..P399, N0..N399
c=np.ones(800)
A=lil_matrix((400+400+1+1,800),dtype=float)
# point balance rows 0..399: sum_{l ni p} P_l - N_l =0
for p in range(400):
    for l in through[p]:
        A[p,l]=1; A[p,400+l]=-1
# rows 400..799: P_l+N_l<=1
for l in range(400):
    A[400+l,l]=1; A[400+l,400+l]=1
r=800
# P0=1, N0=0
A[r,0]=1; A[r+1,400]=0; r+=2
lb=np.zeros(r); ub=np.zeros(r)
lb[400:800]=-np.inf; ub[400:800]=1
lb[800]=ub[800]=1
lb[801]=ub[801]=0
S=int(sys.argv[1]) if len(sys.argv)>1 else 40
# add support cutoff row? instead rely on bound via extra row sum <=S
A2=lil_matrix((r+1,800),dtype=float); A2[:r]=A; 
for l in range(800): A2[r,l]=1
lb2=np.append(lb,-np.inf); ub2=np.append(ub,S)
secs=float(sys.argv[2]) if len(sys.argv)>2 else 120
tag=sys.argv[3] if len(sys.argv)>3 else "highs"
t=time.time()
res=milp(c=c, integrality=np.ones(800), bounds=Bounds(np.zeros(800),np.ones(800)), constraints=LinearConstraint(csc_matrix(A2),lb2,ub2), options=dict(time_limit=secs, mip_rel_gap=0.0, disp=False))
rec=dict(S=S,tag=tag,status=int(res.status),message=str(res.message),wall=round(time.time()-t,3),fun=float(res.fun) if res.fun is not None else None)
print(json.dumps(rec),flush=True)
if res.x is not None:
    xv=np.rint(res.x).astype(int)
    pos=[l for l in range(400) if xv[l]]; neg=[l for l in range(400) if xv[400+l]]
    rec.update(pos=pos,neg=neg,support=len(pos)+len(neg),fun=int(round(float(res.fun))))
    loads=[sum(1 for l in pos if p in lines[l]) for p in range(400)]
    from collections import Counter
    rec["load_hist"]=dict(sorted(Counter(loads).items()))
    print("SOLUTION",rec["support"],len(pos),len(neg),rec["load_hist"],flush=True)
(HERE/f"highs_signed_S{S}_{tag}.json").write_text(json.dumps(rec,indent=1)+"\n")
