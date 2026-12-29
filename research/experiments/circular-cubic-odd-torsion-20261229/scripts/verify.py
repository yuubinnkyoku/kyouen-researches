from fractions import Fraction as F
from itertools import combinations
from random import Random
from math import lcm
import json
P=(F(5),F(15));T=(F(0),F(10))
def add(p,q):
    if p is None:return q
    if q is None:return p
    x,y=p;z,w=q
    if x==z and y==-w:return None
    m=3*x*x/(2*y) if p==q else (w-y)/(z-x)
    r=m*m-x-z;s=m*(x-r)-y
    assert s*s==r**3+100
    return r,s
def mul(n,p):
    if n<0:return mul(-n,(p[0],-p[1]))
    q=None
    while n:
        if n&1:q=add(q,p)
        p=add(p,p);n//=2
    return q
def point(k):
    x,y=add(mul(k[0],P),mul(k[1],T))
    return F(198,x+34),y/(x+34)
def det3(M):
    a,b,c=M
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def circle(Q):
    x,y=Q[0]
    return det3([(u-x,v-y,u*u+v*v-x*x-y*y) for u,v in Q[1:]])==0
def collinear(Q):
    x,y=Q[0];u,v=Q[1]
    return all((u-x)*(b-y)==(v-y)*(a-x) for a,b in Q[2:])
def zero(Q):return sum(k[0] for k in Q)==0 and sum(k[1] for k in Q)%3==0
def main():
    assert mul(3,T) is None and mul(2,T) is not None
    assert add(P,P)[0]==F(-15,4) and (-34)**3+100==-198**2
    sep=[(-2,0),(-2,1),(-2,2),(-1,0),(1,1),(2,0),(2,1),(2,2)]
    E=[(0,1,5,7),(0,2,5,6),(0,3,4,7),(1,2,6,7),(1,3,4,6),(2,3,4,5)]
    Q=(0,1,5,6);c=[2,2,-1,-1,2,-1]
    assert all(3*int(i in Q)==sum(x*int(i in e) for x,e in zip(c,E)) for i in range(8))
    rng=Random(9039);pool=[(i,z) for i in range(-7,8) for z in range(3) if i or z]
    boards=[sep]+[rng.sample(pool,rng.randint(5,14)) for _ in range(20)]
    n=e=f=0
    for b,labels in enumerate(boards):
        pts=[point(k) for k in labels];L=lcm(*(v.denominator for p in pts for v in p))
        pts=[tuple(int(L*v) for v in p) for p in pts]
        assert len(set(pts))==len(pts);edges=[]
        for K in combinations(range(len(labels)),4):
            ps=[pts[j] for j in K];got=circle(ps)
            assert not collinear(ps);assert got==zero([labels[j] for j in K])
            if got:edges.append(K)
            n+=1;e+=got
        if b==0:assert edges==E and Q not in edges
        edges=set(edges)
        for K in combinations(range(len(labels)),5):
            assert not all(q in edges for q in combinations(K,4));f+=1
    print(json.dumps(dict(status="PASS",boards=len(boards),quadruples=n,quintuples=f,edges=e,separation_edges=len(E),incidence_coordinates=8),indent=2))
if __name__=="__main__":main()
