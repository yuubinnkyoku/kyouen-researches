#!/usr/bin/env python3
"""probe_fam.py REST... - delta atlas for one family (fresh process per family)."""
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

def pairsum(rest):
    p = sorted(rest, reverse=True)
    tot = 0
    for i in range(0, len(p)-1, 2):
        tot += min(p[i], p[i+1]) - 1
    return tot

rest = tuple(int(a) for a in sys.argv[1:])
sigma = sum(rest) + len(rest)
out = {}
for n in range(max(6, sigma+2), sigma+13):
    cells = []; hit = False
    for j in range(0, 16):
        X = tuple(sorted([n]+list(rest)+[1]*j, reverse=True))
        if sum(X) > 36: break
        d, exact = d_direct(X)
        if not exact: hit = True
        cells.append((j, X, d, (n-sigma)-2*j))
    if hit or not cells:
        row.cache_clear(); continue
    cap = max(d for _,_,d,_ in cells)
    if cap < 3:
        row.cache_clear(); continue
    clsmat = {}
    for j, X, d, t in cells:
        ywin = 2*sum(X)+1
        for c in range(1, cap+1):
            clsmat[(j, c)] = classify(c, X, ywin)
    for c in range(1, cap+1, 2):
        pts = [(t, clsmat[(j, c)]) for j, X, d, t in cells if clsmat[(j, c)][0] == "P"]
        if not pts: continue
        tmin, cls = min(pts, key=lambda z: z[0])
        base = cls[1] - tmin
        if base < c - 1 or (base - (c-1)) % 2 != 0: continue
        out.setdefault(c, set()).add((base - (c-1)) // 2)
    row.cache_clear()
ds = {c: sorted(s) for c, s in sorted(out.items())}
print(f"rest={rest} sigma={sigma} pairsum={pairsum(rest)} delta={ds}")
