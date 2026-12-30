from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache
from math import isqrt, comb

def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def det(m):
    if len(m)==1:return m[0][0]
    return sum((-1)**i*v*det([r[:i]+r[i+1:] for r in m[1:]]) for i,v in enumerate(m[0]))
def circ(A,B,C):
    a,b=sub(B,A);c,d=sub(C,A)
    e=sum(x*x for x in B)-sum(x*x for x in A)
    f=sum(x*x for x in C)-sum(x*x for x in A)
    D=a*d-b*c
    assert D!=0
    u,v=F(d*e-b*f,D),F(a*f-c*e,D)
    w=u*A[0]+v*A[1]-sum(x*x for x in A)
    return u,v,w # x²+y²=ux+vy-w

def hyper(P):
    return tuple(q for q in combinations(range(len(P)),4) if det([[1,*P[i],sum(x*x for x in P[i])]for i in q])==0)

def sg(n, edges):
    masks=[sum(1<<i for i in q) for q in edges]
    @lru_cache(None)
    def f(s):
        cs={f(s|(1<<i)) for i in range(n) if not s>>i&1 and not any((s|(1<<i))&m==m for m in masks)}
        return next(i for i in range(n+1) if i not in cs)
    return f(0)

# Integer sample independent determinant implementation.
fixed=[(0,0),(2,0),(0,2),(3,1),(1,4),(5,0)]
d={}
for t in range(-24,25):
    H=hyper(fixed+[(t,3)])
    d.setdefault(H,[]).append(t)
assert len(d)==4 and len(d[()])==43
for H,ts in d.items(): print('integer', H,ts,'SG',sg(7,H))

# rational-coordinate fixed points, line y=0, roots all real and distinct:
P=[(10,1),(1,11),(-10,2),(-3,-10),(7,-7)]
assert hyper(P)==()
polys=[]
for ix in combinations(range(len(P)),3):
    u,v,w=circ(*(P[i] for i in ix))
    D=u*u-4*w
    assert D>0
    p=(u,w)
    # gcd of each pair of monic quadratic polynomials:
    # if coefficients u match then unequal w prevents common root;
    # otherwise common root necessarily rational, unique candidate.
    for U,W in polys:
        assert (u,w)!=(U,W)
        if u!=U:
            x=(w-W)/(u-U)
            assert x*x-u*x+w!=0
    polys.append(p)
    print('triple', ix,'x² -',u,'x +',w,'discriminant',D)
assert len(polys)==comb(len(P),3)
assert all(y!=0 for _,y in P)
print('sharp witness: fixed points',P,'line y=0;',2*len(polys),'distinct critical locations;',len(polys)+1,'labeled hypergraphs')
for t in [1,2,3]:
    Q=[(0,0),(2,0),(0,2),(t,2)]
    print('four-point',t,hyper(Q),'SG',sg(4,hyper(Q)))
