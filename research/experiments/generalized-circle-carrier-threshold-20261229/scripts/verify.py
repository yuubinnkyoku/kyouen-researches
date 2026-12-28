"""Exact sample certificates for the sharp carrier threshold; Python 3, no packages.
A target point is represented implicitly as a real root. Pairwise nonzero
resultants, not floating-point deduplication, certify distinctness.
"""
from itertools import combinations
from math import comb
from random import Random
import json


def det(m):
    if not m:
        return 1
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in m[1:]])
               for j,x in enumerate(m[0]))


def lift(p):
    x,y=p
    return [x*x+y*y,x,y,1]


def curve(pts):
    m=[lift(p) for p in pts]
    return tuple((-1)**j*det([r[:j]+r[j+1:] for r in m]) for j in range(4))


def val(pol,y):
    a,b,c=pol
    return (a*y+b)*y+c


def no_common(f,g):
    a,b,c=f
    d,e,h=g
    if a and d:
        return (a*h-c*d)**2-(a*e-b*d)*(b*h-c*e) != 0
    if not d and a:
        return a*h*h-b*e*h+c*e*e != 0
    if d:
        return no_common(g,f)
    return b*h != c*e


def run(w):
    rng=Random(2026122900+w)
    n=3*(w-1)
    outside=[(1000000*j+rng.randint(1,9999),rng.randint(-4000,4000))
             for j in range(1,n+1)]
    inner=[(0,1),(0,2)]
    seeds=inner+outside
    safe4=0
    for quad in combinations(seeds,4):
        assert det([lift(p) for p in quad]) != 0
        safe4+=1
    restrictions=[]
    linear=double=omitted=0
    for ids in combinations(range(n),3):
        a,_,b,c=curve([outside[i] for i in ids])
        assert a!=0 and b*b-4*a*c>0
        f=(a,b,c)
        assert all(val(f,t)!=0 for t in (1,2))
        restrictions.append(f)
        if ids[0]%3==0 and ids==(ids[0],ids[0]+1,ids[0]+2):
            omitted+=1
        else:
            double+=1
    for pt in inner:
        for pair in combinations(outside,2):
            a,_,b,c=curve((pt,*pair))
            t=pt[1]
            assert a!=0 and val((a,b,c),t)==0
            # a*y^2+b*y+c = (y-t)(a*y+b+a*t)
            g=(0,a,b+a*t)
            assert all(val(g,z)!=0 for z in (1,2))
            restrictions.append(g)
            linear+=1
    compared=0
    for f,g in combinations(restrictions,2):
        assert no_common(f,g)
        compared+=1
    blocked=linear+2*double
    T=3+2*(comb(n+1,3)-(w-1))
    assert omitted==w-1 and blocked+2==T-1
    return dict(w=w,inner=inner,outside=outside,safe_quads=safe4,
                two_old_external_one_target_other_roots=linear,
                external_triple_secants_used=double,
                external_carrier_secants_excluded=omitted,
                restriction_pairs_exactly_disjoint=compared,
                unused_target_sites_blocked=blocked,target_sites=2+blocked,
                terminal_size=3*w-1,threshold=T)


if __name__=='__main__':
    print(json.dumps([run(w) for w in range(2,8)],indent=2))
