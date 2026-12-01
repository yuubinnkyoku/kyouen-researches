# k=1 pencil witness in K1489-kit labeling, with full checks.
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
ridx={v:i for i,v in enumerate(reps)}
r=0; rc=reps[r]
Pi=[i for i,x in enumerate(reps) if dot(rc,x)==0]
found=False
for xx in Pi:
    if xx==r or found: continue
    for y in Pi:
        if y in (xx,r) or found: continue
        if dot(reps[xx],reps[y])==0: continue
        T=canonpts=set()
        for la in range(q):
            for lb in range(q):
                if la==0 and lb==0: continue
                vv=tuple((la*reps[xx][t]+lb*reps[y][t])%q for t in range(4))
                if vv==(0,0,0,0): continue
                T.add(canon(vv))
        if len(T)!=q+1 or rc in T: continue
        if any(dot(u,w)==0 for u,w in combinations(sorted(T),2)): continue
        Tidx={ridx[t] for t in T}
        mbar=[i for i,x in enumerate(reps) if all(dot(x,t)==0 for t in T)]
        assert len(mbar)==q+1 and r in mbar
        M={m for m in mbar if m!=r}
        W=(set(Pi)-Tidx-{r})|M
        assert len(W)==q*q+q-1
        unc=[L for L in lines if not (L&W)]
        assert not unc
        hist={}
        for L in lines:
            c=len(L&W); hist[c]=hist.get(c,0)+1
        print(f"q={q} witness |B|={len(W)} uncovered=0 histogram={dict(sorted(hist.items()))}")
        print("waste identity: sum(c-1)={}".format(sum(len(L&W)-1 for L in lines)), " (q+1)|B|-NP =",(q+1)*len(W)-NP)
        out=" ".join(map(str,sorted(W)))
        print("W:",out)
        open(sys.argv[3],'w').write(out+"\n")
        found=True
assert found
