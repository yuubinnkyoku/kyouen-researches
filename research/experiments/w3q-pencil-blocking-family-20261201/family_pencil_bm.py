# Bitmask-accelerated pencil family enumeration (see family_pencil.py for the
# definition; instance blocking is verified with line bitmasks).
import sys, json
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
Lmasks=[]
idx=2
for li in range(NL):
    m=0
    for j in range(SPL):
        m |= 1<<int(toks[idx+j]); 
    Lmasks.append(m); idx+=SPL
perpPtIdx=[i for i in range(NP)]
Pi_of_r=[]
for r in range(NP):
    rc=reps[r]
    b=0
    for i,x in enumerate(reps):
        if dot(rc,x)==0: b|=1<<i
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
F=set(); per_k={}
for r in range(NP):
    Pi=Pi_of_r[r]
    PiList=[i for i in range(NP) if (Pi>>i)&1]
    for x in PiList:
        if x==r: continue
        Tl=[]
        seenT=set()
        for y in PiList:
            if y==x or y==r: continue
            if dot(reps[x],reps[y])==0: continue
            T=span_pts(reps[x],reps[y])
            if len(T)!=q+1 or reps[r] in T: continue
            if not all(dot(u,w)!=0 for u,w in combinations(sorted(T),2)): continue
            Tidx=frozenset(ridx[t] for t in T)
            if Tidx in seenT: continue
            seenT.add(Tidx)
            # perp of T (as vector set) -> bitmask
            mb=0
            for i,xx in enumerate(reps):
                if all(dot(xx,t)==0 for t in T): mb|=1<<i
            assert (mb>>r)&1==1 and bin(mb).count('1')==q+1
            Tl.append((Tidx,mb))
        for k in range(1, min(q-1, len(Tl))+1):
            for combo in combinations(Tl, k):
                remT=0
                for Tidx,mb in combo: remT|= (sum(1<<i for i in Tidx))
                if bin(remT).count('1')!=1+k*q: continue
                W=Pi & ~remT & ~(1<<r)
                for Tidx,mb in combo:
                    W |= mb & ~(1<<r)
                assert bin(W).count('1')==q*q+q-1
                ok=True
                for L in Lmasks:
                    if not (W & L): ok=False; break
                if not ok:
                    print("NOT BLOCKING instance!",r,x,k); sys.exit(1)
                F.add(W)
                per_k[k]=per_k.get(k,0)+1
print(f"q={q}: pencil instances per k: {per_k}; deduped distinct sets: {len(F)}")
json.dump([sorted([i for i in range(NP) if (w>>i)&1]) for w in F], open(f'family_q{q}.json','w'))
print("saved family_q%d.json"%q)
