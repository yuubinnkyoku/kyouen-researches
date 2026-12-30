"""Exact finite-field incidence counts, no external dependencies."""
import argparse
from collections import Counter
from itertools import combinations
from math import comb
import json
def chi(x,p):
    x %= p
    if not x: return 0
    return 1 if pow(x,(p-1)//2,p)==1 else -1
def trim(a):
    while a and a[-1] == 0: a.pop()
    return a
def rem(a,b,p):
    a=trim([x%p for x in a]); b=trim([x%p for x in b])
    inv=pow(b[-1],-1,p)
    while len(a)>=len(b):
        q=a[-1]*inv%p; i=len(a)-len(b)
        for j,x in enumerate(b): a[i+j]=(a[i+j]-q*x)%p
        trim(a)
    return a
def mul(a,b,f,p):
    c=[0]*(len(a)+len(b)-1) if a and b else []
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]=(c[i+j]+x*y)%p
    return rem(c,f,p)
def gcd_deg(a,b,p):
    while b:a,b=b,rem(a,b,p)
    return len(a)-1
def root_count_cubic(u,v,p):
    d=(u*u-v)%p
    f=[(-2*u*d)%p,(-3*d)%p,0,1]
    a=[1];x=[0,1];n=p
    while n:
        if n&1:a=mul(a,x,f,p)
        x=mul(x,x,f,p);n//=2
    a += [0]*max(0,2-len(a));a[1]=(a[1]-1)%p
    return gcd_deg(f,trim(a),p)
def predicted(u,v,p):
    assert (u*u-v)%p
    r=1+chi(v,p);s=1+chi(u*u-v,p);e=int(v==0);h=root_count_cubic(u,v,p)
    k=p*p-4*p+1+p*r+3*s-3*p*e+2*h
    assert k%6==0
    return k//6,h
def det3(r,s,t):
    return (r[0]*(s[1]*t[2]-s[2]*t[1])
           -r[1]*(s[0]*t[2]-s[2]*t[0])
           +r[2]*(s[0]*t[1]-s[1]*t[0]))
def xy(u,v,p,i):
    return ((u+v)*pow(2,-1,p)%p,(u-v)*pow(2*i,-1,p)%p)
def lift(u,v,p,i):
    x,y=xy(u,v,p,i)
    return x,y,x*x+y*y
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def audit(p):
    i=next(i for i in range(1,p) if i*i%p==p-1)
    rows=[lift(t,t*t%p,p,i) for t in range(p)]
    points=[(u,v) for u in range(p) for v in range(p) if v!=u*u%p]
    # independent determinant in original x,y,x^2+y^2 coordinates:
    # subtract first parabola point row from the other rows; first column is 1.
    triple_rows=[(a,sub(b,a),sub(c,a)) for a,b,c in combinations(rows,3)]
    hist=Counter();total=0
    for u,v in points:
        w=lift(u,v,p,i)
        raw=sum(det3(b,c,sub(w,a))%p==0 for a,b,c in triple_rows)
        pred,h=predicted(u,v,p)
        assert h==sum((t**3-3*(u*u-v)*t-2*u*(u*u-v))%p==0 for t in range(p))
        assert raw==pred,(p,u,v,raw,pred)
        hist[raw]+=1;total+=raw
    closed_total=comb(p,3)*(p-4)+p*((p-1)//2)*(p-2)
    assert total==closed_total
    return dict(p=p,external_points=len(points),triples=len(triple_rows),determinants=len(points)*len(triple_rows),
                histogram=dict(sorted(hist.items())),total=total)
def large(p):
    # sample root-count computation only, no exhaustive determinant claim
    import random
    rng=random.Random(6131);result=[]
    for _ in range(100):
        u=rng.randrange(p);v=rng.randrange(p)
        if v==u*u%p: continue
        n,h=predicted(u,v,p);result.append([u,v,n,h])
    return dict(p=p,sample_count=len(result),first5=result[:5])
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--primes',nargs='+',type=int,default=[5,13,17,29])
    args=parser.parse_args()
    print(json.dumps(dict(exhaustive=[audit(p) for p in args.primes],large_sample=large(1000000009)),indent=2))
