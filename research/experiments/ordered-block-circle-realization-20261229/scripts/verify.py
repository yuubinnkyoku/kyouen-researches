from fractions import Fraction as F
from itertools import combinations
from math import lcm
from random import Random
import json

def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

def circle(a,b,c):
    dx,dy=b[0]-a[0],b[1]-a[1]
    ex,ey=c[0]-a[0],c[1]-a[1]
    d=dx*ey-dy*ex
    assert d
    p=(b[0]**2+b[1]**2-a[0]**2-a[1]**2)/2
    q=(c[0]**2+c[1]**2-a[0]**2-a[1]**2)/2
    u,v=(p*ey-q*dy)/d,(dx*q-ex*p)/d
    return u,v,(a[0]-u)**2+(a[1]-v)**2

def on(p,C):
    u,v,r=C
    return (p[0]-u)**2+(p[1]-v)**2==r

def free(P):
    lines=list(combinations(P,2))
    circles={circle(*s) for s in combinations(P,3)}
    t=0
    while True:
        p=F(t),F(t*t)
        if p not in P and all(cross(a,b,p) for a,b in lines) and not any(on(p,c) for c in circles):return p
        t+=1

def append_circle(P,C,anchor):
    lines=list(combinations(P,2))
    circles={circle(*s) for s in combinations(P,3)}-{C}
    u,v,_=C
    h=0
    while True:
        t=-2*((anchor[0]-u)+(anchor[1]-v)*h)/(1+h*h)
        p=anchor[0]+t,anchor[1]+h*t
        if p not in P and all(cross(a,b,p) for a,b in lines) and not any(on(p,c) for c in circles):
            assert on(p,C)
            return p
        h+=1

def order(blocks):
    # Equivalent peeling: a last block has at most three nonprivate vertices.
    todo=list(blocks)
    out=[]
    while todo:
        u=next((b for b in todo if len(b-set().union(*(s for s in todo if s!=b)))>=len(b)-3),None)
        if u is None:return None
        out.append(u);todo.remove(u)
    return out[::-1]

def realize(n,blocks):
    assert all(len(b)>=4 for b in blocks)
    assert all(len(a&b)<=2 for a,b in combinations(blocks,2))
    ordered=order(blocks);assert ordered is not None
    points={}
    for b in ordered:
        chosen=sorted(b&points.keys())
        remaining=sorted(b-points.keys())
        while len(chosen)<3:
            v=remaining.pop(0);points[v]=free(list(points.values()));chosen.append(v)
        C=circle(*(points[v] for v in chosen))
        assert {v for v,p in points.items() if on(p,C)}==set(chosen)
        for v in remaining:
            points[v]=append_circle(list(points.values()),C,points[chosen[0]])
    for v in range(n):
        if v not in points:points[v]=free(list(points.values()))
    L=lcm(*(x.denominator for p in points.values() for x in p))
    out=[tuple(int(x*L) for x in points[v]) for v in range(n)]
    return out

def det(m):
    if not m:return 1
    return sum((-1)**j*a*det([r[:j]+r[j+1:] for r in m[1:]]) for j,a in enumerate(m[0]))

def audit(n,blocks):
    P=realize(n,blocks)
    assert len(P)==len(set(P))
    for q in combinations(range(n),3):
        assert cross(*(P[v] for v in q))
    for q in combinations(range(n),4):
        val=det([[x*x+y*y,x,y,1] for x,y in (P[v] for v in q)])
        assert (val==0)==any(set(q)<=b for b in blocks)
    return dict(n=n,blocks=[sorted(b) for b in blocks],points=P,
                max_coordinate_bits=max(abs(x).bit_length() for p in P for x in p),
                four_checks=len(list(combinations(range(n),4))))

def small():
    for n in range(4,7):
        choices=[set(q) for q in combinations(range(n),4)]
        for bits in range(1<<len(choices)):
            B=[q for i,q in enumerate(choices) if bits>>i&1]
            if all(len(a&b)<=2 for a,b in combinations(B,2)) and order(B) is not None:
                yield n,B

def seeded():
    # Explicit hyperbola obstruction from K3665.
    yield 8,[{0,1,2,3},{2,3,4,5},{4,5,6,7}]
    # Some blocks share three old vertices drawn from different blocks.
    yield 12,[{0,1,2,3,4},{2,3,5,6},{0,5,6,7,8},{1,4,7,9,10,11}]
    rng=Random(2026122904)
    for i in range(12):
        B=[];n=0
        for j in range(3+i%3):
            while True:
                old=set(rng.sample(range(n),rng.randint(0,min(n,3))))
                if all(len(old&b)<=2 for b in B):break
            size=rng.randint(4,5)
            b=old|set(range(n,n+size-len(old)))
            n+=size-len(old);B.append(b)
        yield n,B

if __name__=='__main__':
    s=[audit(n,b) for n,b in small()]
    r=[audit(n,b) for n,b in seeded()]
    print(json.dumps(dict(small_count=len(s),seeded_count=len(r),four_checks=sum(x['four_checks'] for x in s+r),max_coordinate_bits=max(x['max_coordinate_bits'] for x in s+r),small=s,seeded=r),indent=2))
