"""Independent exhaust of prescribed lines and direct four-point determinants. Python stdlib."""
from itertools import permutations,product
from fractions import Fraction as F
from math import gcd,lcm
def det(rows):
    return sum((-1)**sum(p[i]>p[j] for j in range(4) for i in range(j))*rows[0][p[0]]*rows[1][p[1]]*rows[2][p[2]]*rows[3][p[3]] for p in permutations(range(4)))
def lift(q,G):
    a,b,d=G
    return det([(x,y,a*x*x+2*b*x*y+d*y*y,1) for x,y in q])
def make(A,B,C):
    # 2S = [[C+A,B],[B,C-A]]; decomposition by square completion.
    h,k,l=C+A,B,C-A
    if h: vecs=[((h,k),F(1,h)),((0,1),F(h*l-k*k,h))]
    elif l: vecs=[((k,l),F(1,l)),((1,0),F(h*l-k*k,l))]
    else: vecs=[((1,1),F(k,2)),((1,-1),-F(k,2))]
    ((u,r),(v,s))=sorted(vecs,key=lambda t:-t[1])
    assert r>0>s
    pts=[u,v,tuple(-r*i for i in u),tuple(s*i for i in v)]
    m=lcm(*(F(e).denominator for p in pts for e in p))
    return [(int(m*x),int(m*y)) for x,y in pts]
n=0
for A,B,C in product(range(-5,6),repeat=3):
    if C*C>=A*A+B*B or gcd(A,gcd(B,C))!=1 or (A,B)<(0,0): continue
    q=make(A,B,C)
    # determinants at three independent metric arguments recover the full affine linear form
    U=lift(q,(1,0,1)); V=lift(q,(2,0,0))-U; W=lift(q,(1,1,1))-U
    assert (U,V,W)!=(0,0,0)
    assert (U*A==V*C and U*B==W*C and V*B==W*A)
    n+=1
quads=[[(a,b),(c,d),(-a,-b),(-c,-d)] for a,b,c,d in [(1,0,0,1),(1,1,1,-1),(3,1,1,-2)]]
for G,expected in [((1,0,1),[1,1,0]),((2,-1,2),[1,0,1]),((6,0,16),[0,1,1])]:
    assert G[0]*G[2]>G[1]**2 and [lift(q,G)==0 for q in quads]==expected
print(n,'distinct rational chords checked by independent symbolic coefficient recovery; 3 pairwise sharpness witnesses')
