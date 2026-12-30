from itertools import combinations,permutations
from fractions import Fraction as F
from math import prod
from random import Random
from sympy import Poly, symbols, gcd as pgcd
from sympy.polys.domains import QQ
rng=Random(20261231)
def det(rows):
    return sum((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))*prod(rows[i][p[i]] for i in range(4)) for p in permutations(range(4)))
def evaldet(A,B,S,c,s):
    pts=A+[(c*x-s*y,s*x+c*y) for x,y in B]
    return det([[1,x,y,x*x+y*y] for x,y in (pts[i] for i in S)])
def coeff(A,B,S):
    d0,dpi,d1,d3=[evaldet(A,B,S,c,s) for c,s in [(1,0),(-1,0),(0,1),(0,-1)]]
    u,v,w=(d0+dpi)/2,(d0-dpi)/2,(d1-d3)/2
    assert (d1+d3)/2==u
    return u,v,w
A= [(F(x),F(rng.randint(-100,100),10000)) for x in [2,3,5,7]]
B= [(F(x),F(rng.randint(-100,100),10000)) for x in [11,13,17,19]]
assert len(set(x*x+y*y for x,y in A+B))==8
t=symbols("t"); polynomials=[]
for S in combinations(range(8),4):
    if all(i<4 for i in S) or all(i>=4 for i in S):continue
    c,u,v=coeff(A,B,S)
    for r in [F(-5,3),F(-1),F(1,2),F(7,3)]:
        co,si=(1-r*r)/(1+r*r),2*r/(1+r*r)
        assert evaldet(A,B,S,co,si)==c+u*co+v*si
    assert c-u!=0 and u*u+v*v>c*c
    p=Poly((c-u)*t*t+2*v*t+c+u,t,domain=QQ)
    assert p.degree()==2 and p.count_roots(-float("inf"),float("inf"))==2
    for q in polynomials:
        assert pgcd(p,q).degree()==0
    polynomials.append(p)
print("A",A,"B",B)
print("mixed quadruples",len(polynomials),"distinct angles",2*len(polynomials),"pairwise gcd checks",len(polynomials)*(len(polynomials)-1)//2)
