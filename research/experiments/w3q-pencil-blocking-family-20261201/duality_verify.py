# Duality lemma machine check: for ALL instances (r, x, S):
#   B(r; x; S) == B(x; r; S^c)
# where the dual uses the lines m_mu = T_mu^perp of Pi_x through r avoiding x.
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
def lines_at(r,x):
    """lines of Pi_r through x avoiding r: list of (Tidx frozenset, mb bitmask of T^perp)"""
    Pi=Pi_of_r[r]
    out=[]
    seen=set()
    for y in range(NP):
        if not (Pi>>y)&1 or y==x or y==r: continue
        if dot(reps[x],reps[y])==0: continue
        T=span_pts(reps[x],reps[y])
        if len(T)!=q+1 or reps[r] in T: continue
        if not all(dot(u,w)!=0 for u,w in combinations(sorted(T),2)): continue
        Tidx=frozenset(ridx[t] for t in T)
        if Tidx in seen: continue
        seen.add(Tidx)
        mb=0
        for i,xx in enumerate(reps):
            if all(dot(xx,t)==0 for t in T): mb|=1<<i
        assert (mb>>r)&1==1 and bin(mb).count('1')==q+1
        out.append((Tidx,mb))
    return out
checked=0; bad=0
for r in range(NP):
    Pi_r=Pi_of_r[r]
    for x in range(NP):
        if not (Pi_r>>x)&1 or x==r: continue
        L1=lines_at(r,x)          # T_mu lines (indices 0..q-1)
        L2=lines_at(x,r)          # dual lines = m_mu, in SOME order; map via T^perp sets
        # map: dual line with mb == T_mu's mb? No: dual lines are m_mu; identify by
        # matching perp: m_mu^perp == T_mu. dual entry (Midx, mbM) with Midx=m_mu,
        # mbM = perp of m_mu = T_mu (as point set). Match: mbM's bitset == some Tidx.
        byT={}
        for Midx,mbM in L2:
            Tset=frozenset(i for i in range(NP) if (mbM>>i)&1)
            byT[Tset]=Midx
        assert len(L1)==q and len(L2)==q and len(byT)==q
        for k in range(1,q):
            for S in combinations(range(q), k):
                remT=0
                for i in S: remT|=sum(1<<p for p in L1[i][0])
                if bin(remT).count('1')!=1+k*q: continue
                W=Pi_r & ~remT & ~(1<<r)
                for i in S: W |= L1[i][1] & ~(1<<r)
                # dual: root x, pencil point r, lines {m_mu : mu not in S}
                Sc=[i for i in range(q) if i not in S]
                remU=0
                for i in Sc: remU|=sum(1<<p for p in byT[L1[i][0]])
                if bin(remU).count('1')!=1+(q-k)*q: bad+=1; print("dual size bad",r,x,S); continue
                W2=Pi_of_r[x] & ~remU & ~(1<<x)
                for i in Sc:
                    # perp of m_mu = T_mu (point set), minus x
                    Tm=0
                    for p in L1[i][0]: Tm|=1<<p
                    W2 |= Tm & ~(1<<x)
                checked+=1
                if W!=W2:
                    bad+=1
                    if bad<5: print("DUALITY FAIL",r,x,S,bin(W).count('1'),bin(W2).count('1'))
    if r%20==0: print("r",r,"checked",checked,"bad",bad,flush=True)
print(f"q={q}: checked={checked} bad={bad}")
