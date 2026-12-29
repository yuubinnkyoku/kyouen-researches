from fractions import Fraction as F
from itertools import product
import json

def var(seq):
    s=[(x>0)-(x<0) for x in seq if x]
    return sum(x!=y for x,y in zip(s,s[1:]))
def bound(d,u,v,w):
    a=[1,v,1,u,w]
    b=[1,v*((-1)**d),1,-u,w]
    return var(a)+var(b)+(w==0)
bounds={}
for d in (3,4):
    counts=[bound(d,u,v,w) for u,v,w in product((-1,0,1),repeat=3)]
    bounds[str(d%2)]=max(counts)
assert bounds=={'1':4,'0':6}

def trim(p):
    while p and not p[-1]: p.pop()
    return p
def rem(p,q):
    p=p[:]
    while p and len(p)>=len(q):
        k=len(p)-len(q); u=p[-1]/q[-1]
        for i,b in enumerate(q):p[k+i]-=u*b
        trim(p)
    return p
def sturm_count(p):
    p=trim([F(x) for x in p]); q=trim([i*p[i] for i in range(1,len(p))])
    chain=[p]
    while q:
        chain.append(q)
        p,q=q,[-x for x in rem(p,q)]
    return var([r[-1]*(-1)**(len(r)-1) for r in chain])-var([r[-1] for r in chain])
def circle_poly(d,a,u,v,w):
    p=[F(0)]*(2*d+1)
    for i,x in [(2*d,a*a),(2,1),(d,v*a),(1,u),(0,w)]:p[i]+=x
    return p
cases=0; maxima={}; sharp={}
for d in range(2,13):
    m=4 if d==2 or d%2 else 6
    for a,u,v,w in product((-2,-1,1,2),(-3,0,3),(-3,0,3),(-3,0,3)):
        # Skip empty/point circles.
        if F(u*u+v*v,4)<=w:continue
        k=sturm_count(circle_poly(d,a,u,v,w))
        assert 0<=k<=m
        if d>=3: assert k<=bound(d,u,v*a,w)
        maxima[d]=max(maxima.get(d,0),k); cases+=1
    w=F(1,2) if d==2 else F(-1,64)
    k=sturm_count(circle_poly(d,1,0,-3,w))
    assert k==m
    sharp[d]=k
print(json.dumps(dict(sign_patterns=54,variation_bounds=bounds,sturm_cases=cases,observed_maxima=maxima,sharp_witness_counts=sharp),indent=2))
