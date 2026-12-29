from fractions import Fraction as F
from itertools import product
from math import gcd
import json

def var(xs):
    s=[(x>0)-(x<0) for x in xs if x]
    return sum(a!=b for a,b in zip(s,s[1:]))
def trim(p):
    p=list(p)
    while p and not p[-1]:p.pop()
    return p
def rem(p,q):
    p=trim(p)
    while p and len(p)>=len(q):
        k=len(p)-len(q);a=p[-1]/q[-1]
        for i,b in enumerate(q):p[k+i]-=a*b
        p=trim(p)
    return p
def sturm_positive(p):
    p=trim(F(x) for x in p)
    q=trim(i*p[i] for i in range(1,len(p)));seq=[p]
    while q:
        seq.append(q);p,q=q,[-x for x in rem(p,q)]
    return var([next(a for a in p if a) for p in seq])-var([p[-1] for p in seq])
def branch(m,n,a,U,V,W,sigma,tau):
    p=[F(0)]*(2*m+2*n+1)
    for i,v in [(2*m+2*n,1),(2*m+n,sigma*U),(2*m,W),(m,tau*a*V),(0,a*a)]:
        p[i]+=v
    return sturm_positive(p)
def sb(U,V,W,epsilon):
    return var([1,U,W,V,1])+var([1,-U,W,epsilon*V,1])
for eps in (-1,1):
    assert max(sb(u,v,w,eps) for u,v,w in product((-1,0,1),repeat=3))==(4 if eps==-1 else 6)
cases=sharp=0;maximum={-1:0,1:0};records=[]
for m,n in product(range(1,9),range(1,6)):
    if gcd(m,n)!=1:continue
    for eps in (-1,1):
        for a,U,V,W in product((-2,-1,1,2),(-3,0,3),(-3,0,3),(-3,0,3)):
            if F(U*U+V*V,4)<=W:continue
            k=branch(m,n,a,U,V,W,1,1)+branch(m,n,a,U,V,W,-1,eps)
            assert k<=sb(U,a*V,W,eps)<=(4 if eps==-1 else 6)
            maximum[eps]=max(maximum[eps],k);cases+=1
        # circle x²+y²−20x−20y+50=0, center (10,10), R²=150
        pos=branch(m,n,1,-20,-20,50,1,1)
        neg=branch(m,n,1,-20,-20,50,-1,eps)
        assert pos==4 and neg==(0 if eps==-1 else 2)
        sharp+=1;records.append(dict(exponent=[m,n],epsilon=eps,positive=pos,negative=neg))
print(json.dumps(dict(sign_patterns=54,sturm_circles=cases,observed_maximum=maximum,sharp_cases=sharp,sharp_records=records),indent=2))
