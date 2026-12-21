# Exhaustive tau + classification for W(3,2) (15 points): all 2^15 subsets.
import sys
from itertools import product, combinations
q=2
reps=[]
for v in product(range(q), repeat=4):
    if v==(0,0,0,0): continue
    k=0
    while v[k]==0: k+=1
    if v[k]==1: reps.append(v)
NP=len(reps); assert NP==15
def dot(u,w): return (u[0]*w[2]+u[1]*w[3]-u[2]*w[0]-u[3]*w[1])%q
toks=open('board2_kit.txt').read().split()
NL=int(toks[1]); SPL=(len(toks)-2)//NL
lines=[]; idx=2
for li in range(NL):
    lines.append(frozenset(int(toks[idx+j]) for j in range(SPL))); idx+=SPL
assert NL==15 and SPL==3
Lm=[sum(1<<p for p in L) for L in lines]
best=99; blockers={}
for S in range(1,1<<NP):
    if any((S & m)==0 for m in Lm): continue
    sz=bin(S).count('1')
    if sz<best:
        best=sz; blockers={}
    if sz==best: blockers[S]=None
print("tau(W(3,2)) =",best," num minimum sets:",len(blockers))
with0=[S for S in blockers if S&1]
print("minimum sets containing point 0:",len(with0))
# classification: pencil family enumeration (k=1 only; q-1=1)
def canon(v):
    k=0
    while v[k]==0: k+=1
    return v  # already canonical (first nonzero is 1 in F_2)
def span_pts(a,b):
    T=set()
    for la in range(q):
        for lb in range(q):
            if la==0 and lb==0: continue
            vv=tuple((la*a[t]+lb*b[t])%q for t in range(4))
            if vv==(0,0,0,0): continue
            T.add(canon(vv))
    return T
F=set()
for r in range(NP):
    rc=reps[r]
    Pi=[i for i,x in enumerate(reps) if dot(rc,x)==0]
    for xx in Pi:
        if xx==r: continue
        Tl=set()
        for y in Pi:
            if y==xx or y==r: continue
            if dot(reps[xx],reps[y])==0: continue
            T=span_pts(reps[xx],reps[y])
            if len(T)!=q+1 or reps[r] in T: continue
            if any(dot(u,w)==0 for u,w in combinations(sorted(T),2)): continue
            Tl.add(frozenset(reps.index(t) for t in T))
        for T in Tl:
            mbar=[i for i,x in enumerate(reps) if all(dot(x,t)==0 for t in [reps[i2] for i2 in T])]
            assert len(mbar)==q+1 and r in mbar
            W=set(Pi)-set(T)-{r}|{m for m in mbar if m!=r}
            assert len(W)==q*q+q-1
            assert all(L&W for L in lines), "not blocking!"
            F.add(frozenset(W))
print("pencil family k=1 distinct sets:",len(F))
Fb={sum(1<<p for p in W) for W in F}
print("family == all minimum sets?",Fb==set(blockers))
