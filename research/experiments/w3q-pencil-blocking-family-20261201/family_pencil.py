# Pencil family enumeration P(r,x,{T1..Tk}) on W(3,q), K1489-kit labeling.
# P = (r^perp \ (T1 u ... u Tk u {r})) u (T1^perp\{r}) u ... u (Tk^perp\{r}),
# Ti projective lines of the plane r^perp through a common point x, avoiding r,
# 1 <= k <= q-1. |P| = q^2+q-1. Blocking verified per instance.
import sys
from itertools import product, combinations
q=int(sys.argv[1]); board=sys.argv[2]
reps=[]
for v in product(range(q), repeat=4):
    if v==(0,0,0,0): continue
    k=0
    while v[k]==0: k+=1
    if v[k]==1: reps.append(v)
NP=len(reps)
def dot(u,w): return (u[0]*w[2]+u[1]*w[3]-u[2]*w[0]-u[3]*w[1])%q
def canon(v):
    k=0
    while v[k]==0: k+=1
    if v[k]!=1:
        inv=pow(v[k],q-2,q)
        v=tuple((x*inv)%q for x in v)
    return v
toks=open(board).read().split()
NPb,NL=int(toks[0]),int(toks[1]); SPL=(len(toks)-2)//NL
assert NPb==NP and SPL==q+1
lines=[]; idx=2
for li in range(NL):
    lines.append(frozenset(int(toks[idx+j]) for j in range(SPL))); idx+=SPL
def perp_pts_of(vs):
    return [i for i,x in enumerate(reps) if all(dot(x,v)==0 for v in vs)]
def span_pts(a,b):
    T=set()
    for la in range(q):
        for lb in range(q):
            if la==0 and lb==0: continue
            vv=tuple((la*a[t]+lb*b[t])%q for t in range(4))
            if vv==(0,0,0,0): continue
            T.add(canon(vv))
    return T
F=set(); per_k={}
for r in range(NP):
    rc=reps[r]
    Pi=[i for i,x in enumerate(reps) if dot(rc,x)==0]
    assert len(Pi)==q*q+q+1
    for x in Pi:
        if x==r: continue
        # projective lines of Pi through x, avoiding r: span(x,y), y in Pi, not collinear with x, r not in span
        Tl=[]
        seenT=set()
        for y in Pi:
            if y==x or y==r: continue
            if dot(reps[x],reps[y])==0: continue  # collinear with x -> span is a W-line
            T=span_pts(reps[x],reps[y])
            if len(T)!=q+1 or rc in T: continue
            if not all(dot(u,w)!=0 for u,w in combinations(sorted(T),2)): continue
            Tidx=frozenset(reps.index(t) for t in T)
            if Tidx in seenT: continue
            seenT.add(Tidx)
            Tl.append((T,Tidx))
        for k in range(1, min(q-1, len(Tl))+1):
            for combo in combinations(Tl, k):
                remT=set()
                for T,Tidx in combo: remT|=set(Tidx)
                if len(remT)!=1+k*q: continue  # pencil union size
                W=set(Pi)-remT-{r}
                for T,Tidx in combo:
                    mbar=perp_pts_of(T)
                    assert len(mbar)==q+1 and r in mbar
                    W|=set(mbar)-{r}
                assert len(W)==q*q+q-1, (len(W),)
                if any(not (L&W) for L in lines):
                    print("NOT BLOCKING instance!",r,x,k); sys.exit(1)
                F.add(frozenset(W))
                per_k[k]=per_k.get(k,0)+1
print(f"q={q}: pencil instances per k: {per_k}; deduped distinct sets: {len(F)}")
import json
json.dump([sorted(map(int,w)) for w in F], open(f'family_q{q}.json','w'))
print("saved family_q%d.json"%q)
