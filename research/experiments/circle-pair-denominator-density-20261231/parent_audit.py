from itertools import product
from math import gcd,lcm
from fractions import Fraction as F
from random import Random
rng=Random(20261231)
normals=[(a,b) for a,b in product(range(-4,5),repeat=2) if gcd(a,b)==1]
def dot(n,v): return n[0]*v[0]+n[1]*v[1]
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def reflected(n,A,P):
    # independently solve reflection by projection onto the line
    v=(-n[1],n[0])
    t=F(dot(v,sub(P,A)),dot(v,v))
    Q=tuple(2*(a+t*b)-p for a,b,p in zip(A,v,P))
    # both circle equations, with integer centers A and A+v
    B=tuple(a+b for a,b in zip(A,v))
    assert dot(sub(P,A),sub(P,A))==dot(sub(Q,A),sub(Q,A))
    assert dot(sub(P,B),sub(P,B))==dot(sub(Q,B),sub(Q,B))
    return Q
count=0
for _ in range(2000):
    n=rng.choice(normals); A=tuple(rng.randrange(-5,6) for _ in range(2)); P=tuple(rng.randrange(-8,9) for _ in range(2))
    D=dot(n,n)//gcd(2,dot(n,n)); Q=reflected(n,A,P)
    assert lcm(*(q.denominator for q in Q))==D//gcd(D,dot(n,sub(P,A)))
    count+=1
print("reflection checks",count)
count=0
for _ in range(250):
    n1,n2=rng.choices(normals,k=2); A1,A2=[tuple(rng.randrange(-3,4) for _ in range(2)) for _ in range(2)]
    D1,D2=[dot(n,n)//gcd(2,dot(n,n)) for n in [n1,n2]]
    s1,s2=[rng.randrange(1,12) for _ in range(2)]
    m1,m2=D1//gcd(D1,s1),D2//gcd(D2,s2)
    period=lcm(m1,m2)
    if period>200:continue
    delta=gcd(m1,m2,det(n1,n2))
    expected=F(delta,m1*m2) if dot(n2,sub(A2,A1))%delta==0 else F(0)
    hits=sum(dot(n1,sub(P,A1))%m1==0 and dot(n2,sub(P,A2))%m2==0 for P in product(range(period),repeat=2))
    actual=F(hits,period*period)
    assert actual==expected
    count+=1
print("joint density checks",count)
