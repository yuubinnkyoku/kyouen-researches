#!/usr/bin/env python3
"""S10b per-subset domination check for k=2 classes (|B|=10, m=p^2*u).
For every one of the C(10,5)=252 subsets, verify span(S) >= W = min(8 candidates)
and record which candidate dominates the subset type (span(S) >= that candidate).
Also verifies span(S) >= W for ALL subsets (the domination direction of S10b).
Usage: python3 k2verify.py [Pmax]  -- scans (A,B) with p=A^2+B^2 prime <= Pmax."""
import sys
from math import gcd, isqrt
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
            if x == n-1: ok = True; break
        if not ok: return False
    return True

def cands(M,x1,h1,x2,h2):
    mx=max(x1,x2); mh=max(h1,h2); nh=min(h1,h2)
    C={'C1':max(mx,M+mh),'C2':max(mx+x2,M+h1),'C3':max(x1+mx,M+h2),
       'C4':max(2*mx,M-nh),'C5a':max(x1+mx,h1+mh),'C5c':max(x2+mx,h2+mh),
       'C8':max(2*x1,M+h1),'C9':max(2*x2,M+h2)}
    return C

def subset_type(S, P, x1, x2):
    # describe subset by axis/rung composition
    t = []
    for i in S:
        x, y = P[i]
        if x == 0: t.append('a')
        else:
            r = '1' if abs(x) == x1 else '2'
            t.append(r + ('+' if y > 0 else '-'))
    return ''.join(sorted(t))

def run(A,B,p,u):
    M=p*p*u; x1=2*A*B*p*u; h1=(A*A-B*B)*p*u
    x2=4*A*B*(A*A-B*B)*u; h2=abs(A**4-6*A*A*B*B+B**4)*u
    C = cands(M,x1,h1,x2,h2)
    W = min(C.values())
    P=[(0,M),(0,-M)]
    for (x,h) in ((x1,h1),(x2,h2)):
        P += [(x,h),(x,-h),(-x,h),(-x,-h)]
    alldom = True
    domtypes = {}
    for S in combinations(range(10),5):
        xs=[P[i][0] for i in S]; ys=[P[i][1] for i in S]
        sp=max(max(xs)-min(xs),max(ys)-min(ys))
        if sp < W:
            print('DOMINATION FAILURE', A,B,p,u,subset_type(S,P,x1,x2), sp, W)
            alldom = False
        # find dominating candidate(s)
        doms = [k for k,v in C.items() if sp >= v]
        ty = subset_type(S,P,x1,x2)
        domtypes[ty] = domtypes.get(ty,set()) | set(doms)
    return alldom, domtypes

Pmax = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
ndom = 0; types = {}
A = 2
tested = 0
while A*A+1 <= 2*Pmax:
    for B in range(1+(A%2==1), A, 2):
        if A*A+B*B > Pmax: break
        if gcd(A,B) != 1: continue
        p = A*A+B*B
        if not is_prime(p): continue
        for u in (1,3):
            ok, dt = run(A,B,p,u)
            tested += 1
            if ok: ndom += 1
            for ty, ds in dt.items():
                types.setdefault(ty, set()).update(ds)
    A += 1
print(f'subset-domination verified on {ndom}/{tested} (A,B,u) units (Pmax={Pmax})')
print(f'distinct subset types: {len(types)}')
# every type must be dominated by at least one candidate
empty = [ty for ty, ds in types.items() if not ds]
print('types with no dominating candidate:', empty)
