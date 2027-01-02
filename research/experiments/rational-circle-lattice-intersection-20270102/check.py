"""Exact independent direct point-set comparison, no game search."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm


def circle(q, ax, ay, B):
    return (F(ax,q), F(ay,q), F(B,q*q))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def intersections(c1,c2,scale=1):
    x,y,r=c1
    X,Y,R=c2
    delta=(X-x,Y-y)
    d=lcm(*(v.denominator for v in delta))
    a,b=(int(d*v) for v in delta)
    g=gcd(a,b)
    if g==0:
        raise ValueError("distinct centers required")
    a,b=a//g,b//g
    h=(X*X+Y*Y-R-x*x-y*y+r)*d/(2*g)
    if h.denominator!=1:
        return set(),"nonintegral_axis"
    h=int(h)
    # n primitive. A modular inverse gives one particular solution.
    if b==0:
        x0=(h//a,0)
    elif abs(b)==1:
        x0=(0,h//b)
    else:
        z=h*pow(a,-1,abs(b))%abs(b)
        x0=(z,(h-a*z)//b)
    q=scale*lcm(x.denominator,y.denominator,r.denominator)
    A=(int(q*x),int(q*y))
    B=int(q*q*r)
    n=(a,b);v=(-b,a);N=a*a+b*b
    U=q*h-dot(n,A)
    W=dot(v,(q*x0[0]-A[0],q*x0[1]-A[1]))
    D=N*B-U*U
    if D<0:
        return set(),"negative"
    k=isqrt(D)
    if k*k!=D:
        return set(),"nonsquare"
    out=set()
    for root in {k,-k}:
        if (root-W)%(q*N)==0:
            t=(root-W)//(q*N)
            out.add((x0[0]+t*v[0],x0[1]+t*v[1]))
    return out,"square" if out else "square_no_congruence"


def direct_points(c):
    x,y,r=c
    return {(i,j) for i,j in product(range(-5,6),repeat=2)
            if (i-x)**2+(j-y)**2==r}


# Centers inside [-1,1]^2, radii <=sqrt(12), so direct scan covers whole circles.
cs=sorted({circle(q,a,b,B) for q,a,b,B in product(range(1,4),range(-1,2),range(-1,2),range(1,13))})
sets={c:direct_points(c) for c in cs}
counts=Counter(); reasons=Counter(); scale_checks=0
for c1,c2 in combinations(cs,2):
    if c1[:2]==c2[:2]:
        continue
    got,reason=intersections(c1,c2)
    want=sets[c1]&sets[c2]
    assert got==want,(c1,c2,got,want)
    # Arbitrary admissible q should not change the set.
    assert intersections(c1,c2,scale=3)[0]==want
    scale_checks+=1
    counts[len(want)]+=1
    reasons[reason]+=1
# Independent lattice-counterexample to discriminant-only test.
c1=circle(2,-1,-1,13)
c2=circle(2,-3,-2,32)
assert intersections(c1,c2)==(set(),"square_no_congruence")
assert direct_points(c1).isdisjoint(direct_points(c2))
print("distinct circles:",len(cs))
print("distinct-center pairs:",sum(counts.values()))
print("intersection count histogram:",dict(sorted(counts.items())))
print("arithmetic branches:",dict(sorted(reasons.items())))
print("scale-3 consistency checks:",scale_checks)
print("square-only counterexample verified; mismatches: 0")

# CRT classification on all primitive normals with |a|,|b|<=10,
# h=1..3 and all positive roots s<=2N. Direct substitution into n·x=h
# and x²+y²=B is independent of the congruence solver.
def odd_prime_count(n):
    count=0
    if n%2==0:
        n//=2
    p=3
    while p*p<=n:
        if n%p==0:
            count+=1
            while n%p==0:
                n//=p
        p+=2
    return count+(n>1)


crt=Counter()
for a,b in product(range(-10,11),repeat=2):
    if gcd(a,b)!=1:
        continue
    N=a*a+b*b
    w=odd_prime_count(N)
    for h in range(1,4):
        if gcd(h,N)!=1:
            continue
        for s in range(1,2*N+1):
            if (s*s+h*h)%N:
                continue
            B=(s*s+h*h)//N
            B2=B+N-2*h
            if B2<=0:
                continue
            # one coordinate enumeration, exact square check for other
            direct=set()
            for x in range(-isqrt(B),isqrt(B)+1):
                y=isqrt(B-x*x)
                if x*x+y*y==B:
                    for z in {y,-y}:
                        if a*x+b*z==h:
                            direct.add((x,z))
            got,_=intersections(circle(1,0,0,B),circle(1,a,b,B2))
            assert got==direct
            if w==0:
                assert len(direct)==2
            elif w==1:
                assert len(direct)==1
            else:
                assert len(direct)<=1
            crt[w,len(direct)]+=1
assert crt[2,0]>0
assert intersections(circle(1,0,0,5),circle(1,1,8,68))[0]==set()
print("CRT classification cases:",sum(crt.values()))
print("(odd prime factor count, intersection count):",dict(sorted(crt.items())))
print("N=65 mixed CRT sign obstruction verified")
