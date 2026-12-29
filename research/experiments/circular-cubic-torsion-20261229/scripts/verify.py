#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import combinations
from random import Random
from math import lcm
import json
A=84; B=-400; b=20
P=(F(8),F(28)); T=(F(4),F(0))
def check(p):
    if p is not None: assert p[1]**2==p[0]**3+A*p[0]+B
    return p
def neg(p):return None if p is None else (p[0],-p[1])
def add(p,q):
    if p is None:return q
    if q is None:return p
    x,y=p;z,w=q
    if x==z and y==-w:return None
    m=(3*x*x+A)/(2*y) if p==q else (w-y)/(z-x)
    r=m*m-x-z
    return check((r,m*(x-r)-y))
def mul(n,p):
    if n<0:return mul(-n,neg(p))
    r=None
    while n:
        if n&1:r=add(r,p)
        p=add(p,p);n//=2
    return r
def point(k):
    p=add(mul(k[0],P),T if k[1] else None)
    assert p is not None
    x,y=p
    return (F(b,x),y/x)
def det3(M):
    a,b,c=M
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def circle(Q):
    x,y=Q[0]
    return det3([(u-x,v-y,u*u+v*v-x*x-y*y) for u,v in Q[1:]])==0
def collinear(Q):
    x,y=Q[0];u,v=Q[1]
    return all((u-x)*(b-y)==(v-y)*(a-x) for a,b in Q[2:])
def expect(Q):return sum(k[0] for k in Q)==0 and sum(k[1] for k in Q)%2==0
def board(labels):
    pts=[point(k) for k in labels]
    L=lcm(*(x.denominator for p in pts for x in p))
    pts=[tuple(int(L*x) for x in p) for p in pts]
    assert len(set(pts))==len(labels)
    N=len(labels);n=e=0;edges=set()
    for Q in combinations(range(N),4):
        ps=[pts[j] for j in Q]
        got=circle(ps)
        assert not collinear(ps)
        assert got==expect([labels[j] for j in Q]),(labels,Q)
        if got:edges.add(Q);e+=1
        n+=1
    f=0
    for Q in combinations(range(N),5):
        assert not all(t in edges for t in combinations(Q,4))
        f+=1
    return dict(N=N,quadruples=n,quintuples=f,edges=e,scale_digits=len(str(L))),pts
def main():
    rng=Random(9033)
    assert check(P) and check(T)
    assert add(T,T) is None and add(P,P)[0]==F(1625,196)
    pool=[(n,e) for n in range(-7,8) for e in range(2) if n or e]
    Ap=[[(i,0),(-i,0)] for i in range(1,4)]
    Bp=[[(j,0),(-j,1)] for j in range(4,7)]
    pairs=Ap+Bp
    sep=[k for pair in pairs for k in pair]
    cases=[sep,[(n,e) for n in range(-3,4) for e in range(2) if n or e],[(n,0) for n in range(-7,8) if n]]
    cases += [rng.sample(pool,rng.randint(5,13)) for _ in range(20)]
    audit=[]
    for labels in cases:
        row,_=board(labels);audit.append(row)
    pairchecks=0
    for i,j in combinations(range(6),2):
        Q=list(pairs[i])+list(pairs[j])
        assert circle([point(k) for k in Q])==((i<3)==(j<3))
        pairchecks+=1
    print(json.dumps(dict(status="PASS",seed=9033,boards=len(audit),quadruples=sum(x["quadruples"] for x in audit),
          quintuples=sum(x["quintuples"] for x in audit),edges=sum(x["edges"] for x in audit),
          separation_pair_unions=pairchecks,cases=audit),indent=2))
if __name__=="__main__":main()
