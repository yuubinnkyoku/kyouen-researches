#!/usr/bin/env python3
"""extract_shift.py - machine-extract cap shift for near-tower families.

Claim: cap(rest, n) = 4*floor((n - shift(rest))/4) + 1, shift(rest) integer, n-independent.
Saturation filter: by D3 (d = min(2*cnt, cap), cap odd), dmax is odd iff the grid
reached the true cap; truncated grids stop at even d. So keep only n with
dmax % 4 == 1. Extraction: shift in [n-cap-2, n-cap+1] per n; intersect; verify.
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

def extract(rest, jmax=20):
    sigma = sum(rest) + len(rest)
    ncaps = []; trunc = 0
    for n in range(max(6, sigma+2), sigma+13):
        hit = False; dmax = 0
        for j in range(0, jmax):
            X = tuple(sorted([n]+list(rest)+[1]*j, reverse=True))
            if sum(X) > 36: break
            d, exact = d_direct(X)
            if not exact: hit = True
            if d > dmax: dmax = d
        if hit: continue
        if dmax < 5: continue
        if dmax % 4 != 1: trunc += 1; continue
        ncaps.append((n, dmax))
    if not ncaps:
        return None, trunc
    cands = None
    for n, cap in ncaps:
        cs = set(range(max(0, n - cap - 2), n - cap + 2))
        cands = cs if cands is None else (cands & cs)
    ok = [sh for sh in sorted(cands) if all(cap == 4*((n - sh)//4) + 1 for n, cap in ncaps)]
    return (ncaps, ok), trunc

fams = [(), (2,), (3,), (4,), (5,), (6,), (7,), (2,2,), (2,2,2,), (2,2,2,2,), (2,3,), (4,2,), (3,2,2,), (3,3,), (4,4,), (5,5,), (2,2,3,3,)]
print("rest | saturated (n,cap) | truncated-n count | shift")
for rest in fams:
    r, trunc = extract(rest)
    row.cache_clear()
    if r is None:
        print(f"{rest} | NONE | {trunc} | -")
    else:
        ncaps, ok = r
        pern = " ".join(f"{n}:{c}" for n, c in ncaps)
        print(f"{rest} | {pern} | {trunc} | {ok}")
