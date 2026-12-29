from math import isqrt,gcd,prod
from collections import Counter
import json

def fac(n):
    d=2
    while d*d<=n:
        e=0
        while n%d==0:n//=d;e+=1
        if e:yield d,e
        d+=1
    if n>1:yield n,1

def split(p):
    for a in range(1,isqrt(p)+1):
        b=isqrt(p-a*a)
        if b*b==p-a*a:return a,b
    raise AssertionError(p)

def direct(N,Q):
    c=Counter()
    for x in range(-isqrt(N),isqrt(N)+1):
        y=isqrt(N-x*x)
        if y*y==N-x*x:
            for z in set([y,-y]):c[x%Q,z%Q]+=1
    return c

def model(N,p,Q,s):
    U=(1,Q-1,s,(-s)%Q)
    def cos(x):return min(x*u%Q for u in U)
    b=1; ratios=[]
    for P,e in fac(N):
        if P==2:b=b*pow(1+s,e,Q)%Q
        elif P%4==3:
            if e%2:return None
            b=b*pow(P,e//2,Q)%Q
        else:
            x,y=split(P);u=(x+s*y)%Q;v=(x-s*y)%Q
            if P==p:
                assert (gcd(u,Q)==1)!=(gcd(v,Q)==1)
                b=b*pow(u if gcd(u,Q)==1 else v,e,Q)%Q
            else:
                assert gcd(u*v,Q)==1
                b=b*pow(v,e,Q)%Q
                ratios.append((u*pow(v,-1,Q)%Q,e))
    assert gcd(b,Q)==1
    dp=Counter({cos(1):1})
    for r,e in ratios:
        out=Counter()
        for x,v in dp.items():
            for k in range(e+1):out[cos(x*pow(r,k,Q)%Q)]+=v
        dp=out
    assert sum(dp.values())==prod(e+1 for _,e in ratios)
    return b,ratios,dp

cases=representable=branches=centers=uniform=singular=0
mods=[(5,1),(5,2),(5,3),(13,1),(13,2),(17,1),(29,1)]
for p,k in mods:
    Q=p**k; s=next(t for t in range(Q) if (t*t+1)%Q==0)
    units=[u for u in range(Q) if gcd(u,Q)==1]; h=len(units)//4
    U=(1,Q-1,s,(-s)%Q)
    cos=lambda x:min(x*u%Q for u in U)
    for g in units:
        codes={cos(pow(g,j,Q)):j for j in range(h)}
        if len(codes)==h:break
    assert len(codes)==h
    for N in range(1,501):
        obs=direct(N,Q);cases+=1
        if any(e%2 for P,e in fac(N) if P%4==3):
            assert not obs;continue
        representable+=1
        # Each branch is parametrized by its unit component; if p∤N one suffices.
        for t in ((s,-s) if N%p==0 else (s,)):
            b,ratios,dp=model(N,p,Q,t); branches+=1
            singular+=N%p==0
            ss=[(codes[cos(r)],e) for r,e in ratios]
            uni=all(any(i*j%h and i*j*(e+1)%h==0 for i,e in ss) for j in range(1,h))
            assert uni==(len({dp.get(c,0) for c in codes})==1)
            uniform+=uni
            for u in units:
                v=N*pow(u,-1,Q)%Q
                x=(u+v)*pow(2,-1,Q)%Q
                y=(u-v)*pow(2*t,-1,Q)%Q
                assert (x*x+y*y-N)%Q==0 and gcd(gcd(x,y),Q)==1
                pred=dp.get(cos(u*pow(b,-1,Q)%Q),0)
                assert pred==obs.get((x,y),0)
                centers+=1
        # primitive norm representations have all p factors in one orientation
        primitive=sum(v for (x,y),v in obs.items() if gcd(gcd(x,y),Q)==1)
        total=prod(e+1 for P,e in fac(N) if P%4==1 and P!=p)
        assert primitive==4*total*(2 if N%p==0 else 1)
print(json.dumps(dict(moduli=[p**k for p,k in mods],norm_cases=cases,representable_cases=representable,branch_cases=branches,singular_branches=singular,center_residue_cases=centers,uniform_branches=uniform),indent=2))
