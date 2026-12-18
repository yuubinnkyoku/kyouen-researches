#!/usr/bin/env python3
"""winner_classes_q103.py — winner-class uniformity check for q0=103.

M* = minM(103) = 85,399,925 = 5^2 * 13^2 * 17 * 29 * 41 (K2610 winner,
non-square, all prime factors 1 mod 4). Builds the full rep set of M,
groups reps by residue mod 103, and for every primitive class with >= 5 reps
computes the exact class ncut5 (points (z+w0)/103, w0 = -r mod 103,
ncut5 = 1 + min over 5-subsets of the Chebyshev span max(W,H) — matching
config_enum_chunk.js/scan4q.js spanOf semantics).

Question (K2605 winner-class uniformity): does EVERY primitive >=5 class of
the winner M achieve ncut5 = first(103) = 160, or only some?

Independent of the Node enumeration code (pure Python, brute-force subset
scan with itertools).
"""
import itertools
import json
import math

M = 85399925
Q = 103
FIRST = 160

def cornacchia(p):
    # a base rep (x, y) with x^2 + y^2 = p, x >= y >= 0, for p = 1 mod 4
    x0 = None
    for x in range(int(math.isqrt(p)) + 1, 0, -1):
        if x * x > p:
            continue
        r = p - x * x
        y = math.isqrt(r)
        if y * y == r:
            x0 = (x, y)
            break
    assert x0, p
    return x0

def reps_of(M):
    fac = {}
    m = M
    for p in [5, 13, 17, 29, 41]:
        while m % p == 0:
            fac[p] = fac.get(p, 0) + 1
            m //= p
    assert m == 1, m
    # rep list as list of (x, y); start with 1
    reps = [(1, 0)]
    for p, e in fac.items():
        x, y = cornacchia(p)
        # powers of (x+iy) and conjugates: for p^e, choose a in 0..e of (x+iy)^a * conj^(e-a)
        pw = [(1, 0)]
        for _ in range(e):
            a, b = pw[-1]
            pw.append((a * x - b * y, a * y + b * x))
        cpw = [(a, -b) for a, b in pw]  # conj powers
        new = []
        for (u, v) in reps:
            for a in range(e + 1):
                c1, d1 = pw[a]
                c2, d2 = cpw[e - a]
                ru = u * c1 - v * d1
                rv = u * d1 + v * c1
                new.append((ru * c2 - rv * d2, ru * d2 + rv * c2))
        reps = new
    # unit multiples: full rep set = {u*z : u in {1,-1,i,-i}}
    full = set()
    for x, y in reps:
        for ux, uy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            full.add((x * ux - y * uy, x * uy + y * ux))
    return sorted(full)

def ncut5(pts):
    # min over 5-subsets of (W+H); returns (span, subset)
    best = None
    bs = None
    for sub in itertools.combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in sub]
        ys = [pts[i][1] for i in sub]
        sp = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or sp < best:
            best = sp
            bs = sub
    return best, bs

def main():
    reps = reps_of(M)
    assert len(reps) == 288, len(reps)
    # sanity: all reps satisfy x^2+y^2 = M
    for x, y in reps:
        assert x * x + y * y == M
    groups = {}
    for x, y in reps:
        rx, ry = x % Q, y % Q
        groups.setdefault((rx, ry), []).append((x, y))
    out = {"M": M, "q0": Q, "nReps": len(reps), "nClasses": len(groups), "classes": []}
    n_prim = 0
    n_first = 0
    for (rx, ry), gz in sorted(groups.items()):
        g = math.gcd(rx, math.gcd(ry, Q))
        entry = {"residue": [rx, ry], "nPoints": len(gz), "primitive": g == 1}
        if g == 1 and len(gz) >= 5:
            n_prim += 1
            w0x, w0y = (Q - rx) % Q, (Q - ry) % Q
            pts = [((x + w0x) // Q, (y + w0y) // Q) for x, y in gz]
            assert all((x + w0x) % Q == 0 and (y + w0y) % Q == 0 for x, y in gz)
            sp, sub = ncut5(pts)
            entry["ncut5"] = sp + 1
            entry["span"] = sp
            entry["achievesFirst"] = (sp + 1 == FIRST)
            if sp + 1 == FIRST:
                n_first += 1
            entry["witnessSubset"] = [pts[i] for i in sub]
        out["classes"].append(entry)
    out["nPrimitiveGe5"] = n_prim
    out["nAchievingFirst"] = n_first
    out["uniformity"] = (n_prim == n_first)
    out["first"] = FIRST
    print(json.dumps({k: v for k, v in out.items() if k != "classes"}, indent=1))
    for c in out["classes"]:
        if c.get("primitive") and c["nPoints"] >= 5:
            print(json.dumps({k: v for k, v in c.items() if k != "witnessSubset"}))
    json.dump(out, open("outputs/winner-classes-q103.json", "w"), indent=1)

if __name__ == "__main__":
    main()
