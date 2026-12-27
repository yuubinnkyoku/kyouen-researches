#!/usr/bin/env python3
"""Anchor induced C5 (0,7,301,58,8) and root propagation statistics."""
import json, time
from pathlib import Path
import numpy as np
H=Path(__file__).resolve().parent
lines=np.load(H/'lines400.npy').astype(int)
A64=np.fromfile(H/'adj_400x7.u64',dtype='<u8').reshape(400,7)
adj=[sum(int(A64[i,w])<<(64*w) for w in range(7)) for i in range(400)]
C4=np.fromfile(H/'c4_tuples.u16',dtype='<u2').reshape(-1,4).astype(int)
through=[[] for _ in range(400)]
for li,L in enumerate(lines):
    for p in L: through[int(p)].append(li)
assert all(len(t)==8 for t in through)
def isadj(a,b): return (adj[a]>>b)&1
anchors=[0,7,301,58,8]
print('adjacent consecutive',[isadj(anchors[i],anchors[(i+1)%5]) for i in range(5)])
print('nonadjacent',[isadj(anchors[i],anchors[j]) for i in range(5) for j in range(i+1,5) if (j-i)%5 not in(1,4)])
inter=[]
for i in range(5):
    a,b=anchors[i],anchors[(i+1)%5]
    pt=set(lines[a])&set(lines[b]); inter.append(int(next(iter(pt))))
assert len(set(inter))==5
print('intersection points',inter)
print('through anchors points loads:')
from collections import Counter
c=Counter()
for a in anchors:
    for p in lines[a]: c[int(p)]+=1
print(sorted(Counter(c.values()).items()))
# Variables: -1 unknown,0 false,1 true
val=[-1]*400
for a in anchors: val[a]=1
# constraint lists
P=through
def propagate(val, use_c4=True, use_degree=False):
    val=val[:]
    changed=True; rounds=0
    while changed:
        changed=False; rounds+=1
        # at-most2
        for p,t in enumerate(P):
            ones=[l for l in t if val[l]==1]; unk=[l for l in t if val[l]==-1]
            if len(ones)>2: return None,'amt>2'
            if len(ones)==2:
                for l in unk: val[l]=0; changed=True
            # at least2
            need=2-len(ones)
            if need>len(unk): return None,'demand'
            if need==len(unk) and need>0:
                for l in unk: val[l]=1; changed=True
            elif need>len(unk): return None,'demand2'
        if use_c4:
            # clauses: if all but one true -> remaining false; if any false clause satisfied
            # numpy fast over active only? loop 960k each round maybe slow; vectorize with state codes
            st=val_at=C4 # use numpy arrays val_np
        # skip c4 inside loop for now handled below
    return val,rounds
# do combined vectorized propagation
vn=np.array(val,dtype=np.int8)
t0=time.time(); rounds=0
Ct=C4.astype(np.int32)
while True:
    rounds+=1; changed=False
    # at-most2/at-least2 point loops
    for p,t in enumerate(P):
        ones=[l for l in t if vn[l]==1]; unk=[l for l in t if vn[l]==-1]
        if len(ones)>2: raise RuntimeError('amt')
        if len(ones)==2:
            for l in unk: vn[l]=0; changed=True
        else:
            need=2-len(ones)
            if need>len(unk): raise RuntimeError('demand')
            if need>0 and need==len(unk):
                for l in unk: vn[l]=1; changed=True
    # C4 vectorized: evaluate after point propagation; counts of true among each tuple
    tv=vn[Ct]  # 960400x4
    ntrue=(tv==1).sum(axis=1); nfalse=(tv==0).sum(axis=1)
    # if ntrue==4 conflict; if ntrue==3 and nfalse==0 -> set remaining false
    idx=np.nonzero((ntrue==3)&(nfalse==0))[0]
    if len(idx):
        changed=True
        for row in idx:
            cv=Ct[row]
            for l in cv:
                if vn[l]==-1: vn[l]=0
    # check conflict ntrue4
    if np.any(ntrue==4) or np.any((ntrue+(vn[Ct]==-1).sum(axis=1))<4): # irrelevant
        pass
    if np.any(ntrue==4): raise RuntimeError('c4 conflict')
    if not changed: break
    if rounds>100: break
print('UP rounds',rounds,'elapsed',round(time.time()-t0,2))
val=vn.tolist()
print('counts true/false/unknown',sum(v==1 for v in val),sum(v==0 for v in val),sum(v==-1 for v in val))
T=[i for i,v in enumerate(val) if v==1]; F=[i for i,v in enumerate(val) if v==0]; U=[i for i,v in enumerate(val) if v==-1]
print('forced true extra',sorted(set(T)-set(anchors)))
print('unknown',len(U))
# groups by number of adjacent anchors
grp={}
for l in U:
    g=[i for i,a in enumerate(anchors) if isadj(l,a)]
    grp.setdefault(tuple(g),[]).append(l)
print('unknown groups by adjacent anchors:')
for g,ls in sorted(grp.items(),key=lambda kv:(len(kv[0]),kv[0])):
    print(g,len(ls),ls[:20])
print('zero-adjacent',len(grp.get((),[])))
# unknown line may still be forbidden? no
# point residual demands using forced true among candidates + anchors
d=[]
for p,t in enumerate(P):
    ones=sum(1 for l in t if val[l]==1)
    avail=[l for l in t if val[l]==-1]
    d.append((2-ones,len(avail)))
from collections import Counter as C2
print('point remaining demand/avail',sorted(C2(d).items()))
# adjacency among unknown: degree within unknown etc
adjU={l:(adj[l] & sum(1<<u for u in U)).bit_count() for l in U}
print('unknown induced degree hist',sorted(C2(adjU.values()).items()))
# residual C4 clauses over unknown after simplification
rclauses=Counter()
for ri,row in enumerate(Ct):
    us=tuple(sorted(int(l) for l in row if vn[l]==-1))
    ts=int((vn[row]==1).sum())
    if ts>=4: raise RuntimeError
    if ts==3 and len(us)>0: raise RuntimeError('should propagated')
    # clause forbids all us true with ts fixed true; if len(us)==0 satisfied/conflict
    # any row literal for a false vertex is already true -> clause satisfied; skip those
    if len(us)==0:
        continue
    if nfalse[ri]==0:
        rclauses[len(us)]+=1
    else:
        rclauses[('sat_only_false',)]+=1
print('residual unsatisfied C4 clause lengths',sorted(rclauses.items(),key=lambda kv:str(kv[0])))
# point clauses
print('sum unknown incidences',sum(len(t) and sum(1 for l in t if vn[l]==-1) for t in P))
# save
out=dict(anchors=anchors,intersection_points=inter,
         forced_true=T,forced_false=F,unknown=U,
         groups={','.join(map(str,k)):v for k,v in grp.items()},
         up_rounds=rounds,elapsed_s=round(time.time()-t0,2),
         residual_c4_by_len={str(k[0] if isinstance(k,tuple) else k):int(v) for k,v in rclauses.items()})
(H/'anchor_stats.json').write_text(json.dumps(out,indent=1)+'\n')
np.save(H/'val_anchor.npy',vn)
