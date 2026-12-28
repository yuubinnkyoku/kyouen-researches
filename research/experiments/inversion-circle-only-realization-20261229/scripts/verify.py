from itertools import combinations,product
from math import lcm
import json
from random import Random

def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def forbidden(P):
    a,*rest=P
    u,v,w=[(b[0]-a[0],b[1]-a[1]) for b in rest]
    return (u[0]**2+u[1]**2)*(v[0]*w[1]-v[1]*w[0])+(v[0]**2+v[1]**2)*(w[0]*u[1]-w[1]*u[0])+(w[0]**2+w[1]**2)*(u[0]*v[1]-u[1]*v[0])==0

def image(P,center):
    a,b=center
    vectors=[(x-a,y-b) for x,y in P]
    den=[x*x+y*y for x,y in vectors]
    L=lcm(*den)
    Q=[(x*(L//d),y*(L//d)) for (x,y),d in zip(vectors,den)]
    return Q,L,max(den)

def check(P,W):
    triples=list(combinations(P,3))
    # Original 3-point generalized circle vanishes at center iff determinant zero.
    # For collinear triples, the determinant vanishes even if center is off line
    # only if the fourth is on the same line; a genuine circle cannot contain
    # three distinct collinear points.
    bound=2*len(triples)
    t=next(t for t in range(bound+1) if all(not forbidden((*T,(t,W+1))) for T in triples))
    t2=W+5*W**3+1
    counts=[]
    for t0 in (t,t2):
        Q,L,d=image(P,(t0,W+1))
        assert len(set(Q))==len(P)
        assert all(cross(*z)!=0 for z in combinations(Q,3))
        assert L<=d**len(P)
        assert all(abs(c)<=L for z in Q for c in z)
        count=0
        for q in combinations(range(len(P)),4):
            x=forbidden([P[i] for i in q])
            y=forbidden([Q[i] for i in q])
            assert x==y
            count+=x
        counts.append(count)
    assert counts[0]==counts[1]
    return dict(n=len(P),W=W,t_small=t,t_uniform=t2,triples=len(triples),quartets=len(list(combinations(P,4))),forbidden=counts[0])

def main():
    rng=Random(9003)
    out=[]
    for W in range(1,5):
        P=list(product(range(W+1),repeat=2))
        out.append(check(P,W))
    for W in (5,8,12,30):
        for r in range(3):
            P=sorted(rng.sample(list(product(range(W+1),repeat=2)),min(15,(W+1)**2)))
            out.append(check(P,W))
    for P,W in [([(i,0) for i in range(10)],9), ([(0,i) for i in range(10)],9), ([(i,i) for i in range(10)],9), ([(0,0),(1,1)],1), ([(0,0)],1)]:
        out.append(check(P,W))
    print(json.dumps(dict(boards=len(out),image_checks=2*len(out),triple_checks=2*sum(x["triples"] for x in out),quadruple_checks=2*sum(x["quartets"] for x in out),records=out),indent=2))
if __name__=="__main__":main()
