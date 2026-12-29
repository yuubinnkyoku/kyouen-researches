from math import isqrt,prod
from collections import Counter
import json
def ga(a,b,q):return ((a[0]*b[0]-a[1]*b[1])%q,(a[0]*b[1]+a[1]*b[0])%q)
def gp(a,k,q):
    r=(1,0)
    for _ in range(k):r=ga(r,a,q)
    return r
def inv(a,q):
    z=pow((a[0]*a[0]+a[1]*a[1])%q,-1,q)
    return (a[0]*z%q,-a[1]*z%q)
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
def norm(a,q):return (a[0]*a[0]+a[1]*a[1])%q
def coset(a,q):return min(ga(a,u,q) for u in [(1,0),(0,1),(-1,0),(0,-1)])
def direct(N,q):
    c=Counter()
    for x in range(-isqrt(N),isqrt(N)+1):
        y=isqrt(N-x*x)
        if y*y==N-x*x:
            for z in set([y,-y]):c[x%q,z%q]+=1
    return c
def model(N,q):
    base=(1,0);rr=[]
    for p,e in fac(N):
        if p==2:base=ga(base,gp((1,1),e,q),q)
        elif p%4==3:
            if e%2:return None
            base=ga(base,(pow(p,e//2,q),0),q)
        else:
            a,b=split(p);pi=(a,b);bar=(a,-b)
            base=ga(base,gp(bar,e,q),q)
            rr.append((ga(pi,inv(bar,q),q),e,p))
    dp=Counter({coset((1,0),q):1})
    for r,e,p in rr:
        out=Counter()
        for key,v in dp.items():
            for k in range(e+1):out[coset(ga(key,gp(r,k,q),q),q)]+=v
        dp=out
    return base,rr,dp
cases=centers=representable=unif=q7cases=0
for q in (3,7,11,19,23,31):
    h=(q+1)//4
    H=[(x,y) for x in range(q) for y in range(q) if norm((x,y),q)==1]
    assert len(H)==q+1 and len({coset(z,q) for z in H})==h
    for g in H:
        codes={coset(gp(g,k,q),q):k for k in range(h)}
        if len(codes)==h:break
    assert len(codes)==h
    for N in range(1,1001):
        if N%q==0:continue
        obs=direct(N,q);out=model(N,q);cases+=1
        if out is None:
            assert not obs
            continue
        base,rr,dp=out;representable+=1
        assert sum(dp.values())==prod(e+1 for _,e,_ in rr)
        ss=[(codes[coset(r,q)],e) for r,e,_ in rr]
        uniform=all(any(s*k%h!=0 and s*k*(e+1)%h==0 for s,e in ss) for k in range(1,h))
        assert uniform==(len({dp.get(k,0) for k in codes})==1)
        unif+=uniform
        for x,y in H:
            residue=ga(base,(x,y),q)
            pred=dp.get(coset((x,y),q),0)
            assert obs.get(residue,0)==pred
            assert norm(residue,q)==N%q
            centers+=1
            if q==7:
                T=prod(e+1 for _,e,_ in rr)
                C=prod((e+1) if pow(p%q,3,q)==1 else int(e%2==0) for _,e,p in rr)
                eps=gp((x,y),4,q)
                assert eps in ((1,0),(q-1,0))
                assert pred==(T+(1 if eps==(1,0) else -1)*C)//2
                q7cases+=1
        assert sum(obs.values())==4*sum(dp.values())
assert direct(29,7)[(2,2)]==2 and direct(29,7)[(6,0)]==0
print(json.dumps(dict(norm_cases=cases,representable_cases=representable,residue_cases=centers,uniform_cases=unif,q7_residue_cases=q7cases,example_N29_q7={'center_5_5':2,'center_1_0':0}),indent=2))
