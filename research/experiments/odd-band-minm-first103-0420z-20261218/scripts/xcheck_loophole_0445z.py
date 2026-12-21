#!/usr/bin/env python3
"""xcheck_loophole_0445z.py — independent cross-check of the 0445z lane's
113/119/127/137 non-loophole decisions (M*=minM, ncut5min(minM)=first).

For each (q0, minM) pair, factor M, build the full rep set (Cornacchia per
prime power + conjugate patterns + unit multiples), group reps by residue mod
q0, and compute the exact ncut5 of every primitive class with >= 5 points
(points (z+w0)/q0, w0 = -r mod q0, ncut5 = 1 + min over 5-subsets of the
Chebyshev span max(W,H) — config_enum_chunk.js/scan4q.js spanOf semantics).

Expected (0445z published, first values from 0015z both-sides universal
determinations): ncut5min(minM) = first(q0):
  113 -> 227, 119 -> 247, 127 -> 182, 137 -> 258.

Fully independent of loophole_check.py (fresh implementation, this session).
"""
import itertools
import json
import math

CASES = [
    (113, 187697425, 227),
    (119, 214476025, 247),
    (127, 162109025, 182),
    (137, 314201225, 258),
]

def factorize(M):
    fac = {}
    m = M
    p = 2
    while p * p <= m:
        while m % p == 0:
            fac[p] = fac.get(p, 0) + 1
            m //= p
        p += 1
    if m > 1:
        fac[m] = fac.get(m, 0) + 1
    return fac

def cornacchia(p):
    for x in range(int(math.isqrt(p)), 0, -1):
        r = p - x * x
        y = math.isqrt(r)
        if y * y == r and x * x + y * y == p:
            return (x, y)
    raise AssertionError(p)

def reps_of(M, fac):
    reps = [(1, 0)]
    for p, e in fac.items():
        x, y = cornacchia(p)
        pw = [(1, 0)]
        for _ in range(e):
            a, b = pw[-1]
            pw.append((a * x - b * y, a * y + b * x))
        cpw = [(a, -b) for a, b in pw]
        new = []
        for (u, v) in reps:
            for a in range(e + 1):
                c1, d1 = pw[a]
                c2, d2 = cpw[e - a]
                ru = u * c1 - v * d1
                rv = u * d1 + v * c1
                new.append((ru * c2 - rv * d2, ru * d2 + rv * c2))
        reps = new
    full = set()
    for x, y in reps:
        for ux, uy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            full.add((x * ux - y * uy, x * uy + y * ux))
    return sorted(full)

def span5(pts):
    best = None
    for sub in itertools.combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in sub]
        ys = [pts[i][1] for i in sub]
        sp = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or sp < best:
            best = sp
    return best

def main():
    out = []
    for q0, M, first in CASES:
        fac = factorize(M)
        # sanity: all prime factors 1 mod 4 (or 2)
        for p in fac:
            assert p == 2 or p % 4 == 1, (M, p)
        reps = reps_of(M, fac)
        assert len(reps) == 4 * math.prod(e + 1 for e in fac.values()), (M, len(reps))
        for x, y in reps:
            assert x * x + y * y == M
        groups = {}
        for x, y in reps:
            groups.setdefault((x % q0, y % q0), []).append((x, y))
        n_prim = 0
        ncut5_min = None
        classes = []
        for (rx, ry), gz in sorted(groups.items()):
            if math.gcd(rx, math.gcd(ry, q0)) != 1 or len(gz) < 5:
                continue
            n_prim += 1
            w0x, w0y = (q0 - rx) % q0, (q0 - ry) % q0
            pts = [((x + w0x) // q0, (y + w0y) // q0) for x, y in gz]
            sp = span5(pts)
            classes.append({"residue": [rx, ry], "nPoints": len(gz), "ncut5": sp + 1})
            if ncut5_min is None or sp + 1 < ncut5_min:
                ncut5_min = sp + 1
        rec = {
            "q0": q0, "minM": M, "factorization": {str(k): v for k, v in fac.items()},
            "nReps": len(reps), "nPrimitiveGe5": n_prim,
            "ncut5min": ncut5_min, "firstPublished": first,
            "ncut5minEqualsFirst": ncut5_min == first,
            "verdict": "non-loophole (M*=minM)" if ncut5_min == first else "MISMATCH",
            "classes": classes,
        }
        out.append(rec)
        print(json.dumps({k: v for k, v in rec.items() if k != "classes"}))
    verdict = "ALL-MATCH" if all(r["ncut5minEqualsFirst"] for r in out) else "MISMATCH"
    print(json.dumps({"verdict": verdict}))
    json.dump({"cases": out, "verdict": verdict},
              open("outputs/xcheck-loophole-0445z.json", "w"), indent=1)

if __name__ == "__main__":
    main()
