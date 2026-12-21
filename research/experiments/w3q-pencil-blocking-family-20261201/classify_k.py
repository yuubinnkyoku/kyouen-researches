# For each published witness, which k generate it? (re-runs the enumeration
# with set->set-of-k tracking, q=5 only)
import sys, json
from itertools import product, combinations
q=5; board='board5_kit.txt'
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
        inv=pow(v[k],q-2,q); v=tuple((x*inv)%q for x in v)
    return v
Pi_of_r=[]
for r in range(NP):
    b=0
    for i,x in enumerate(reps):
        if dot(reps[r],x)==0: b|=1<<i
    Pi_of_r.append(b)
def span_pts(a,b):
    T=set()
    for la in range(q):
        for lb in range(q):
            if la==0 and lb==0: continue
            vv=tuple((la*a[t]+lb*b[t])%q for t in range(4))
            if vv==(0,0,0,0): continue
            T.add(canon(vv))
    return T
ridx={v:i for i,v in enumerate(reps)}
Fk={}
for r in range(NP):
    Pi=Pi_of_r[r]
    PiList=[i for i in range(NP) if (Pi>>i)&1]
    for x in PiList:
        if x==r: continue
        Tl=[]; seenT=set()
        for y in PiList:
            if y==x or y==r: continue
            if dot(reps[x],reps[y])==0: continue
            T=span_pts(reps[x],reps[y])
            if len(T)!=q+1 or reps[r] in T: continue
            if not all(dot(u,w)!=0 for u,w in combinations(sorted(T),2)): continue
            Tidx=frozenset(ridx[t] for t in T)
            if Tidx in seenT: continue
            seenT.add(Tidx)
            mb=0
            for i,xx in enumerate(reps):
                if all(dot(xx,t)==0 for t in T): mb|=1<<i
            Tl.append((Tidx,mb))
        for k in range(1, min(q-1, len(Tl))+1):
            for combo in combinations(Tl, k):
                remT=0
                for Tidx,mb in combo: remT|=sum(1<<i for i in Tidx)
                if bin(remT).count('1')!=1+k*q: continue
                W=Pi & ~remT & ~(1<<r)
                for Tidx,mb in combo: W |= mb & ~(1<<r)
                if bin(W).count('1')!=q*q+q-1: continue
                Fk.setdefault(W,set()).add(k)
known=[frozenset(int(x) for x in l.split()) for l in open('k29q5.txt') if l.strip()]
prof={}
for s in known:
    w=0
    for p in s: w|=1<<p
    ks=Fk.get(w)
    assert ks is not None, "witness not in family!"
    prof[frozenset(sorted(ks))]=prof.get(frozenset(sorted(ks)),0)+1
print("k-profiles of the 106 published witnesses:")
for kk,c in sorted(prof.items()): print(f"  k in {sorted(kk)}: {c}")
print("total distinct family sets:", len(Fk))
