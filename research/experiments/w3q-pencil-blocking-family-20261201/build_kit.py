# W(3,q) board builder in the K1489-kit labeling (canonical reps: first nonzero
# coord 1, lexicographic; form dot(u,w)=u0*w2+u1*w3-u2*w0-u3*w1) with full
# structural asserts: NP=q^3+q^2+q+1, NL same, degrees q+1, srg(n,q(q+1),q-1,q+1),
# GQ axiom for all (point, external line) pairs.
import sys
from itertools import product
q=int(sys.argv[1]); out=sys.argv[2]
reps=[]
for v in product(range(q), repeat=4):
    if v==(0,0,0,0): continue
    k=0
    while v[k]==0: k+=1
    if v[k]==1: reps.append(v)
NP=len(reps)
assert NP==q**3+q**2+q+1
def dot(u,w): return (u[0]*w[2]+u[1]*w[3]-u[2]*w[0]-u[3]*w[1])%q
lines=set()
for i in range(NP):
    for j in range(NP):
        if i==j or dot(reps[i],reps[j])!=0: continue
        s=set()
        for a in range(q):
            for b in range(q):
                if a==0 and b==0: continue
                vv=tuple((a*reps[i][t]+b*reps[j][t])%q for t in range(4))
                if vv==(0,0,0,0): continue
                k=0
                while vv[k]==0: k+=1
                if vv[k]==1: s.add(vv)
        if len(s)==q+1:
            lines.add(frozenset(idx for idx,v2 in enumerate(reps) if v2 in s))
lines={frozenset(L) for L in lines}
NL=len(lines)
assert NL==NP
deg=[0]*NP
for L in lines:
    for p in L: deg[p]+=1
assert all(d==q+1 for d in deg)
coll={p:set() for p in range(NP)}
for L in lines:
    for p in L: coll[p]|=L-{p}
assert all(len(coll[p])==q*(q+1) for p in range(NP))
obs=set()
for i in range(NP):
    for j in range(i+1,NP):
        obs.add((1 if j in coll[i] else 0, len(coll[i]&coll[j])))
assert obs=={(1,q-1),(0,q+1)}, obs
for L in lines:
    for p in range(NP):
        if p in L: continue
        assert sum(1 for x in L if x==p or dot(reps[p],reps[x])==0)==1
ls=sorted(tuple(sorted(L)) for L in lines)
open(out,'w').write(" ".join(map(str,[NP,NL]))+"\n"+"\n".join(" ".join(map(str,L)) for L in ls)+"\n")
print(f"kit-form board built: q={q} NP={NP} NL={NL} -> {out}")
