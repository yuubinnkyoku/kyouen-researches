from itertools import combinations
from functools import cache
from math import prod,comb
import json

def mex(vals):
    return next(i for i in range(len(vals)+1) if i not in vals)

def det(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))

def circle(ps):
    x,y=ps[0]
    v=[(u-x,w-y,(u-x)**2+(w-y)**2) for u,w in ps[1:]]
    return det(*v)==0

def verify(m):
    primes=[2,3,5,7,11,13][:m]
    L=prod(primes)
    pts=[z for p in primes for z in [(L*p,L//p),(-L*p,-L//p),(L//p,L*p),(-L//p,-L*p)]]
    edges=[]
    for q in combinations(range(4*m),4):
        geo=circle([pts[i] for i in q])
        vals=[0]*m
        for i in q: vals[i//4]+=1 if i%4<2 else -1
        rule=not any(vals) and sum(i%2 for i in q)%2==0
        assert geo==rule,(m,q)
        if geo: edges.append(sum(1<<i for i in q))
    assert len(edges)==m+8*comb(m,2)
    if m>4: return dict(m=m,edges=len(edges),quartets=comb(4*m,4))
    by=[[] for _ in pts]
    for e in edges:
        for i in range(len(pts)):
            if (e>>i)&1: by[i].append(e)
    hist={}
    terminal=set()
    @cache
    def g(S):
        opts=[]
        for i in range(len(pts)):
            if S>>i&1:continue
            T=S|1<<i
            if all(T&e!=e for e in by[i]):opts.append(g(T))
        v=mex(set(opts))
        blocks=[(S>>(4*i))&15 for i in range(m)]
        s=sum(b.bit_count()==1 for b in blocks)
        t=sum(b.bit_count()==3 for b in blocks)
        a=blocks.count(5)+blocks.count(10)
        b=blocks.count(6)+blocks.count(9)
        u=blocks.count(3)+blocks.count(12)
        assert a+t<=1 and b+t<=1
        if t or a+b==2: expect=s%2
        elif a+b==1: expect=1 if s==0 else 3-s%2
        else: expect=int(s%2==0 and (s>0 or m>0))
        assert v==expect,(m,S,v,expect)
        hist[v]=hist.get(v,0)+1
        if not opts:terminal.add(S.bit_count())
        return v
    val=g(0)
    assert terminal==({3} if m==1 else {2*m,2*m+1})
    return dict(m=m,edges=len(edges),quartets=comb(4*m,4),safe_positions=g.cache_info().currsize,grundy_hist=hist,terminal_sizes=sorted(terminal),empty=val)

print(json.dumps([verify(m) for m in range(1,7)],indent=2))
