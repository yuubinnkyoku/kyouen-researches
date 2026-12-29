#!/usr/bin/env python3
"""verify_full.py - END-TO-END closed-form d for near-tower families.

d(n, rest, 1^j) = min( 2 * #{odd c <= cap : t <= rho - c - 2*Delta(rest,c)}, cap )
with EVERYTHING from closed forms of the rest multiset only:
  pairsum(rest)  = sum over adjacent pairs (sorted desc) of (min(a,b)-1)
  Delta(1)=Delta(3)=0; Delta(5)=sum_pairs min(contrib,2); Delta(c>=7)=pairsum
  shift(rest)    = (r - l) - 2*pairsum(rest)  [= sum_pairs |a-b| + sum_singles (m-1)]
  cap           = 4*floor((n - shift)/4) + 1
  sigma = r + l; t = (n - sigma) - 2j; rho = (n - sigma) % 2
Compare against direct engine d on the full family grid.
"""
import sys
sys.path.insert(0, "/home/user/work/row3")
from rowengine import row

def classify(c, X, ywin):
    sig = sum(X) & 1
    vals = [row(c, X, y) for y in range(ywin + 1)]
    if all(v == sig for v in vals): return ("S", None)
    if vals.count(2) == 1:
        tau = vals.index(2)
        if all(v == 1-sig for v in vals[:tau]) and all(v == sig for v in vals[tau+1:]):
            return ("P", tau)
    return ("O", None)

def d_direct(X, cmax=20):
    s = sum(X); ywin = 2*s+1; d = 0
    for c in range(1, cmax+1):
        if classify(c, X, ywin)[0] == "S": d += 1
        else: return d, True
    return d, False

def closed_forms(rest):
    p = sorted(rest, reverse=True)
    pairs = [(p[i], p[i+1]) for i in range(0, len(p)-1, 2)]
    singles = [p[i] for i in range(len(p)-1, len(p), 2)] if len(p) % 2 else []
    pairsum = sum(min(a,b)-1 for a, b in pairs)
    delta5 = sum(min(min(a,b)-1, 2) for a, b in pairs)
    r = sum(rest); l = len(rest)
    shift = (r - l) - 2*pairsum
    return pairsum, delta5, shift

def d_formula(n, rest, j):
    l = len(rest); r = sum(rest)
    pairsum, delta5, shift = closed_forms(rest)
    sigma = r + l
    t = (n - sigma) - 2*j
    rho = (n - sigma) % 2
    cap = 4*((n - shift)//4) + 1
    cnt = 0
    c = 1
    while c <= cap:
        if c <= 3: dl = 0
        elif c == 5: dl = delta5
        else: dl = pairsum
        if t <= rho - c - 2*dl: cnt += 1
        c += 2
    return min(2*cnt, cap)

ALL = [(), (2,), (3,), (4,), (5,), (6,), (7,), (2,2,), (2,2,2,), (2,2,2,2,), (2,3,), (3,2,), (4,2,), (4,3,), (5,2,), (5,3,), (6,2,), (3,3,), (4,4,), (5,5,), (3,2,2,), (4,2,2,), (5,2,2,), (6,2,2,), (3,3,2,), (4,3,2,), (5,3,2,), (4,3,3,), (4,4,2,)]
import sys as _s2
fams = ALL[int(_s2.argv[1]):int(_s2.argv[2])] if len(_s2.argv) > 2 else ALL
ncell = 0; bad = []
for rest in fams:
    sigma = sum(rest) + len(rest)
    for n in range(max(6, sigma+2), sigma+13):
        hit = False
        for j in range(0, 16):
            X = tuple(sorted([n]+list(rest)+[1]*j, reverse=True))
            if sum(X) > 36: break
            d, exact = d_direct(X)
            if not exact: hit = True
            if hit: break
            pred = d_formula(n, rest, j)
            ncell += 1
            if pred != d:
                bad.append((rest, n, j, t if (t := (n-sigma)-2*j) is not None else 0, pred, d))
    row.cache_clear()
print(f"cells={ncell} bad={len(bad)}")
for b in bad[:25]: print("BAD:", b)
