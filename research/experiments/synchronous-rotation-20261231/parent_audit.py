"""Independent interpolation of lifted determinant, exact root and collision checks."""
from itertools import combinations
import json
from sympy import symbols, Rational, Poly, QQ, Matrix, interpolate
from pathlib import Path
T=symbols("t")
D=Poly(1+T*T,T,domain=QQ)
raw=json.loads((Path(__file__).parent/"result.json").read_text())
for name,case in raw.items():
    pts=[[[Rational(v) for v in ab] for ab in p] for p in case["coordinates"]]
    def pos(i,q):
        (ax,ay),(bx,by)=pts[i]
        c=(1-q*q)/(1+q*q);s=2*q/(1+q*q)
        return ax+bx*c-by*s,ay+bx*s+by*c
    def lifted(v):
        x,y=v;return [x,y,x*x+y*y,1]
    def f(q,ids):
        return Matrix([lifted(pos(i,q)) for i in ids]).det()*(1+q*q)**2
    pols=[]; total=0; counts=0; tri=0
    for row in case["polynomials"]:
        ids=row["labels"]
        p=Poly(interpolate([(i,f(Rational(i),ids)) for i in [-3,-2,-1,0,2]],T),T,domain=QQ)
        assert p.eval(5)==f(Rational(5),ids)
        assert Matrix([lifted((pts[i][0][0]-pts[i][1][0],pts[i][0][1]-pts[i][1][1])) for i in ids]).det()!=0
        while not p.rem(D):p=p.exquo(D)
        cert=Poly.from_list([int(c) for c in row["primitive_high_to_low"]],T,domain=QQ)
        assert p.monic()==cert.monic()
        assert p.count_roots()==p.degree()
        assert p.gcd(p.diff()).degree()==0
        for t in combinations(ids,3):
            def area(q):
                return Matrix([[*pos(i,q),1] for i in t]).det()*(1+q*q)
            ar=Poly(interpolate([(i,area(Rational(i))) for i in [-1,0,2]],T),T,domain=QQ)
            assert ar.eval(3)==area(Rational(3))
            assert p.gcd(ar).degree()==0
            tri+=1
        total+=p.degree();counts+=6;pols.append(p)
    assert all(p.gcd(q).degree()==0 for p,q in combinations(pols,2))
    assert total==case["distinct_events"]
    for a,b in combinations(pts,2):
        assert sum((u-v)**2 for u,v in zip(a[0],b[0]))!=sum((u-v)**2 for u,v in zip(a[1],b[1]))
    print(name,"events",total,"lifted_det",counts,"area_polynomials",tri,"pairwise",len(list(combinations(pols,2))))
