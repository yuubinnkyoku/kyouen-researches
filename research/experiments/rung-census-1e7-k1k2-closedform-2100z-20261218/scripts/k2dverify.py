#!/usr/bin/env python3
"""D2 per-subset domination check for k=2: for every rotated 5-subset S
(of the 10 rotated points = 5 antipodal pairs), verify span_rot(S) >= min(d1,d2).
d1 = max(x1-h1, x2-h2) + max(M, x1+h1, x2+h2)
d2 = 2*max(M, x2+h2)
Subset types are described by pair composition (doubled pairs + singles).
Per type we record the minimum margin min(span(S) - min(d1,d2)) over all
tested units and all subsets of that type: margin 0 types are the tight
cases a universal proof must handle first.
Output: one summary line per unit-class, then a per-type margin table.
"""
import sys
from math import gcd
from itertools import combinations

def is_prime(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % q == 0: return n == q
    d = n-1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a,d,n)
        if x in (1,n-1): continue
        ok = False
        for _ in range(r-1):
            x = x*x % n
            if x in (1,n-1): ok = True; break
        if not ok: return False
    return True

def run(A,B,p,u):
    M=p*p*u; x1=2*A*B*p*u; h1=(A*A-B*B)*p*u
    x2=4*A*B*(A*A-B*B)*u; h2=abs(A**4-6*A*A*B*B+B**4)*u
    d1 = max(x1-h1,x2-h2) + max(M,x1+h1,x2+h2)
    d2 = 2*max(M,x2+h2)
    Dmin = min(d1,d2)
    # rotated points, labeled: pair 0 = axis (a+/a-), pairs 1,2 = the two
    # non-axis antipodal pairs; b = mirrored point, - = antipode.
    pts = [('a+',(-M,M)),('a-',(M,-M)),
           ('1a',(x1-h1,x1+h1)),('1b',(x1+h1,x1-h1)),
           ('1a-',(h1-x1,-x1-h1)),('1b-',(-x1-h1,-x1+h1)),
           ('2a',(x2-h2,x2+h2)),('2b',(x2+h2,x2-h2)),
           ('2a-',(h2-x2,-x2-h2)),('2b-',(-x2-h2,-x2+h2))]
    alldom = True
    domtypes = {}
    for S in combinations(range(10),5):
        us=[pts[i][1][0] for i in S]; vs=[pts[i][1][1] for i in S]
        sp=max(max(us)-min(us),max(vs)-min(vs))
        ty=''.join(sorted(pts[i][0] for i in S))
        if sp < Dmin:
            print('DOMFAIL',A,B,p,u,ty,sp,Dmin)
            alldom = False
        doms = [k for k,v in (('d1',d1),('d2',d2)) if sp >= v]
        domtypes.setdefault(ty,set()).update(doms)
        margin = sp - Dmin
        key = ty
        if key not in run.minmargin or margin < run.minmargin[key]:
            run.minmargin[key] = margin
    return alldom, domtypes
run.minmargin = {}

Pmax = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
ndom=0; tested=0; types={}
A=2
while A*A+1 <= 2*Pmax:
    for B in range(1+(A%2==1), A, 2):
        if A*A+B*B > Pmax: break
        if gcd(A,B)!=1: continue
        p=A*A+B*B
        if not is_prime(p): continue
        for u in (1,3):
            ok,dt = run(A,B,p,u)
            tested+=1
            if ok: ndom+=1
            for ty,ds in dt.items(): types.setdefault(ty,set()).update(ds)
    A+=1
print(f'D-subset-domination verified on {ndom}/{tested} units (Pmax={Pmax})')
print(f'distinct types: {len(types)}')
empty=[ty for ty,ds in types.items() if not ds]
print('types with no dominating candidate:', empty)
# how many types dominated only by d1, only by d2, both (union over units)
only1=[ty for ty,ds in types.items() if ds=={'d1'}]
only2=[ty for ty,ds in types.items() if ds=={'d2'}]
both=[ty for ty,ds in types.items() if ds=={'d1','d2'}]
print('only-d1:',len(only1),'only-d2:',len(only2),'both:',len(both))
# per-type minimum margin table (tight cases first)
print('--- per-type min margin (span - min(d1,d2)), ascending ---')
for ty,mg in sorted(run.minmargin.items(), key=lambda kv: (kv[1],kv[0])):
    print(f'{ty}\t{mg}')
