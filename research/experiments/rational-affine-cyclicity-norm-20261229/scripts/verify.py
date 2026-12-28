from fractions import Fraction as F
from itertools import combinations,product
from math import isqrt,gcd
import json

def det3(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))
def metric_coefs(P):
    x,y=P[0]
    v=[(u-x,w-y) for u,w in P[1:]]
    return tuple(det3(*[(x,y,f(x,y)) for x,y in v]) for f in (lambda x,y:x*x,lambda x,y:2*x*y,lambda x,y:y*y))
def circle(P):
    a,b,c=metric_coefs(P)
    return a+c==0
def trans(P,A):
    a,b,c,d=A
    return [(a*x+b*y,c*x+d*y) for x,y in P]
def norm_ok(r):
    n=r.numerator*r.denominator
    p=2
    while p*p<=n:
        e=0
        while n%p==0:n//=p;e+=1
        if p%4==3 and e%2:return False
        p+=1
    return n%4!=3

def main():
    # Each positive reduced a,b gives axis-diagonal quad
    # (1,0),(0,1),(-a,0),(0,-b).
    tests=0
    yes=0
    maxnum=20
    for a,b in product(range(1,maxnum+1),repeat=2):
        r=F(b,a)
        P=[(1,0),(0,1),(-a,0),(0,-b)]
        # Norm representations via integer m,n with m²+n²=a*b.
        w=next(((m,isqrt(a*b-m*m)) for m in range(isqrt(a*b)+1)
            if isqrt(a*b-m*m)**2==a*b-m*m),None)
        assert (w is not None)==norm_ok(r)
        if w:
            x,y=(F(z,a) for z in w)
            # v=(1,0), choose u=(x,y) or rotate if necessary.
            if not y:x,y=-y,x
            A=(x,1,y,0)
            assert -y and circle(trans(P,A))
            yes+=1
        tests+=1

    # Exhaust all non-singular integer matrices in the small box.
    maps=[A for A in product(range(-4,5),repeat=4) if A[0]*A[3]!=A[1]*A[2]]
    checks=0
    for A in maps:
        a,b,c,d=A
        r=F(a*a+c*c,b*b+d*d)
        assert norm_ok(r)
        # direct circles on small diagonal family, not just norm arithmetic
        for k,l in [(1,2),(1,3),(2,3),(1,5),(2,8),(3,9)]:
            P=[(1,0),(0,1),(-k,0),(0,-l)]
            assert circle(trans(P,A))==(r==F(l,k))
            checks+=1
    # Check no shear-identically-zero noncollinear quadruple in grid.
    shear_tests=0; maxroot=0; cols=0
    for P in combinations(list(product(range(5),repeat=2)),4):
        a,b,c=metric_coefs(P)
        x,y=P[0];v=[(u-x,w-y) for u,w in P[1:]]
        col=all(x*v2[1]==y*v2[0] for (x,y),v2 in combinations(v,2))
        assert (a==b==c==0)==col
        t=6*4**4+1
        assert circle(trans(P,(1,t,0,1)))==col
        cols+=col;shear_tests+=1
    Q=[(0,0),(1,0),(1,1),(0,1)]
    R=[(1,0),(0,1),(-1,0),(0,-2)]
    assert metric_coefs(Q)[0]==metric_coefs(Q)[2]==0 and metric_coefs(Q)[1]!=0
    a,b,c=metric_coefs(R)
    assert a and b==0 and c==-2*a
    assert all(not(circle(trans(Q,A)) and circle(trans(R,A))) for A in maps)
    print(json.dumps(dict(diagonal_integer_ratios=tests,constructive_positive_cases=yes,integer_matrices=len(maps),matrix_family_checks=checks,shear_grid_quartets=shear_tests,collinear_quartets=cols,simultaneous_obstruction={'metric_ray':[2,0,1],'det_square_class':2}),indent=2))
if __name__=='__main__':main()
