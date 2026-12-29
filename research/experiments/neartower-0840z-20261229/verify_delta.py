#!/usr/bin/env python3
"""verify_delta.py - DELTA law for near-tower families (n, rest, 1^j):

For each family and odd row c <= cap:
  base(rest,n,c)  = tau - t at the smallest P-form t (the near-threshold offset)
  delta(rest,n,c) = (base - (c-1)) / 2   (integer >= 0)
Claims (machine-checked):
  D1: delta is independent of n (per rest, c).
  D2: odd row c < cap is ON (all-sigma) ⟺ t <= rho - c - 2*delta, rho = (n-sigma) mod 2.
      (the cap row is additionally ON early, above its theta; benign for d)
  D3: d(X) = min( 2 * #{odd c <= cap : t <= theta_c}, cap ).
  D4: delta = 0 for all rests with len <= 1 (towers and single-part).
Atlas: print delta(rest, c) tables.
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

fams = [(), (2,), (3,), (4,), (5,), (6,), (2,2,), (2,2,2,), (2,2,2,2,), (2,3,), (4,2,), (3,2,2,), (3,3,), (4,4,), (5,5,), (2,2,3,3,)]
ncheck = 0; bad = []
delta_atlas = {}
for rest in fams:
    sigma = sum(rest) + len(rest)
    for n in range(max(6, sigma+2), sigma+13):
        cells = []
        hit = False
        for j in range(0, 16):
            X = tuple(sorted([n]+list(rest)+[1]*j, reverse=True))
            if sum(X) > 36: break
            d, exact = d_direct(X)
            if not exact: hit = True
            cells.append((j, X, d, (n-sigma)-2*j))
        if hit or not cells: continue
        cap = max(d for _,_,d,_ in cells)
        if cap < 3: continue
        rho = (n - sigma) % 2
        clsmat = {}
        for j, X, d, t in cells:
            ywin = 2*sum(X)+1
            for c in range(1, cap+1):
                clsmat[(j, c)] = classify(c, X, ywin)
        thetas = {}
        for c in range(1, cap+1, 2):
            pts = [(t, clsmat[(j, c)]) for j, X, d, t in cells if clsmat[(j, c)][0] == "P"]
            if not pts:
                bad.append((rest, n, "no-P-cells", c)); continue
            tmin, cls = min(pts, key=lambda z: z[0])
            base = cls[1] - tmin
            if base < c - 1 or (base - (c-1)) % 2 != 0:
                bad.append((rest, n, "base-parity", c, tmin, base)); continue
            delta = (base - (c-1)) // 2
            delta_atlas.setdefault((rest, c), set()).add(delta)
            theta = rho - c - 2*delta
            thetas[c] = theta
            for j, X, d, t in cells:
                ncheck += 1
                cls = clsmat[(j, c)]
                if t <= theta and cls[0] != "S":
                    bad.append((rest, n, "below-theta-not-S", c, t, theta, cls))
                if t > theta and cls[0] == "S":
                    kind = "cap-row-early-on" if c == cap else "above-theta-S"
                    bad.append((rest, n, kind, c, t, theta, cls))
        if thetas:
            for j, X, d, t in cells:
                ncheck += 1
                cnt = sum(1 for c, th in thetas.items() if t <= th)
                pred = min(2*cnt, cap)
                if pred != d:
                    bad.append((rest, n, "d-recon", j, t, pred, d))
    row.cache_clear()
for k, s in delta_atlas.items():
    ncheck += 1
    if len(s) > 1: bad.append(("D1", k, sorted(s)))
for (rest, c), s in delta_atlas.items():
    if len(rest) <= 1 and s != {0}: bad.append(("D4", rest, c, sorted(s)))
kinds = {}
for b in bad: kinds[b[2] if len(b) > 2 and isinstance(b[2], str) else b[0]] = kinds.get(b[2] if len(b) > 2 and isinstance(b[2], str) else b[0], 0) + 1
print(f"checks={ncheck} bad={len(bad)}")
print("bad-by-kind:", dict(sorted(kinds.items())))
for b in bad[:8]: print("BAD:", b)
print("--- DELTA atlas (rest, odd c) -> delta ---")
for k in sorted(delta_atlas, key=lambda z: (len(z[0]), z[0], z[1])):
    print(f"rest={str(k[0]):14s} c={k[1]:2d} delta={sorted(delta_atlas[k])}")
