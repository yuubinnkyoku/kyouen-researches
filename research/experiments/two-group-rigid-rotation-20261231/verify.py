"""One fixed assembly and one rotating assembly. Standard library, exact arithmetic."""
from itertools import combinations, permutations
from fractions import Fraction as F
from math import comb
import json


def det(rows):
    n = len(rows)
    from math import prod
    return sum((-1)**sum(i>j for i,j in combinations(p,2)) *
               prod(rows[i][j] for i,j in enumerate(p)) for p in permutations(range(n)))


def inc(points):
    # Distinct independent evaluation: translate row 4 to the origin,
    # then expand the 3x3 determinant in oriented areas.
    (h,k) = points[-1]
    p = [(x-h,y-k) for x,y in points[:-1]]
    return sum((x*x+y*y) * (p[(i+1)%3][0]*p[(i+2)%3][1]
               - p[(i+1)%3][1]*p[(i+2)%3][0]) for i,(x,y) in enumerate(p))


def main():
    # Near the circle through (2,0), (1,1), (0,0); rationally perturbed.
    ts = [F(-5,2),F(-3,2),F(-1,3),F(1,5),F(3,4),F(5,4),F(7,3),F(5)]
    ps = [(2/(1+t*t)+F(2*i*i+3,10**7),
           2*t/(1+t*t)+F(i**3-2*i+7,10**7)) for i,t in enumerate(ts)]
    assert len({x*x+y*y for x,y in ps})==len(ps)
    # Balanced 4+4; test all quad types.
    def rotate(q,c,s):
        return [ps[i] if i%2==0 else (c*ps[i][0]-s*ps[i][1],
                                       s*ps[i][0]+c*ps[i][1]) for i in q]
    polys=[]; checks=0; pure=0; types={}
    for q in combinations(range(len(ps)),4):
        def direct(c,s): return det([[x,y,x*x+y*y,1] for x,y in rotate(q,c,s)])
        dn,ds,dm=direct(1,0),direct(0,1),direct(-1,0)
        c,u,v=(dn+dm)/2,(dn-dm)/2,ds-(dn+dm)/2
        for t in [F(i,3) for i in range(-7,8)]:
            co,si=(1-t*t)/(1+t*t),2*t/(1+t*t)
            assert inc(rotate(q,co,si))==c+u*co+v*si
            checks+=1
        n=sum(i%2 for i in q)
        if n in (0,4):
            assert c!=0 and u==v==0
            pure+=1; continue
        # half angle t = tan(theta/2), omitted theta=pi nonroot.
        a,b,k=c-u,2*v,c+u
        assert a and b*b-4*a*k>0
        polys.append((a,b,k))
        types[n]=types.get(n,0)+1
    pairs=0
    for (a,b,c),(d,e,f) in combinations(polys,2):
        # Cross-multiply to eliminate the quadratic term; a common root
        # must also satisfy l*t+h=0. If l=0,h!=0 it cannot exist.
        l,h=d*b-a*e,d*c-a*f
        assert (l==0 and h!=0) or (l!=0 and a*h*h-b*h*l+c*l*l!=0)
        pairs+=1
    assert len(polys)==comb(8,4)-2*comb(4,4)==68 and pairs==2278
    print(json.dumps(dict(points=[[str(x),str(y)] for x,y in ps],
        pure=pure,mixed_types=types,simple_distinct_angles=2*len(polys),
        disjoint_quadratic_pairs=pairs,independent_incircle_checks=checks),indent=2))


if __name__=='__main__': main()
