#!/usr/bin/env python3
"""case3_q46_791282.py — case-3 saturation check for the q0=46 winner
M=791282 = 2*629^2 (0250z winner-parity session's next-task candidate).

For every primitive >=5 class of M at q0, compute:
  n  = ncut5 = 1 + min over 5-subsets of Chebyshev span max(W,H)
  nd = ndiagMin = min over 5-subsets of the Chebyshev span in diagonal
     coordinates (u,v) = (x-y, x+y): max(range(u), range(v))  [K2606 L3p]
and the saturation signatures:
  case-3: nd == 2n-2   (square bbox, diagonal corner pair in argmin subset)
  case-2: nd == 2n-3

Calibration (K2606 published): q0=6, M=84050 has a class rho=(5,1) with
n=53, nd=104 (=2n-2, case-3 saturation). The script self-tests against it
before the q0=46 target.
"""
import itertools
import json
import math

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
    # base rep for p = 1 mod 4; for p = 2 return (1, 1)
    if p == 2:
        return (1, 1)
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

def class_stats(pts):
    """Returns (n, nd, argmin_subset) with n = ncut5, nd = ndiagMin."""
    best_n = None
    best_sub_n = None
    best_nd = None
    best_sub_nd = None
    for sub in itertools.combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in sub]
        ys = [pts[i][1] for i in sub]
        W = max(xs) - min(xs)
        H = max(ys) - min(ys)
        sp = max(W, H)
        if best_n is None or sp < best_n:
            best_n = sp
            best_sub_n = sub
        uu = [pts[i][0] - pts[i][1] for i in sub]
        vv = [pts[i][0] + pts[i][1] for i in sub]
        nd_s = max(max(uu) - min(uu), max(vv) - min(vv))
        if best_nd is None or nd_s < best_nd:
            best_nd = nd_s
            best_sub_nd = sub
    return best_n + 1, best_nd, best_sub_n, best_sub_nd

def analyze(q0, M):
    fac = factorize(M)
    reps = reps_of(M, fac)
    # r2(N) = 4 * prod(e_p + 1) over ODD primes p only (exponent of 2 is irrelevant)
    assert len(reps) == 4 * math.prod(e + 1 for p, e in fac.items() if p > 2), (M, len(reps))
    for x, y in reps:
        assert x * x + y * y == M
    groups = {}
    for x, y in reps:
        groups.setdefault((x % q0, y % q0), []).append((x, y))
    res = []
    for (rx, ry), gz in sorted(groups.items()):
        if math.gcd(rx, math.gcd(ry, q0)) != 1 or len(gz) < 5:
            continue
        w0x, w0y = (q0 - rx) % q0, (q0 - ry) % q0
        pts = [((x + w0x) // q0, (y + w0y) // q0) for x, y in gz]
        n, nd, sub_n, sub_nd = class_stats(pts)
        res.append({
            "residue": [rx, ry], "nPoints": len(gz), "n": n, "nd": nd,
            "case3": nd == 2 * n - 2, "case2": nd == 2 * n - 3,
            "l4slack": (2 * n - 4) - nd,
            "argminSubset": [pts[i] for i in sub_n],
        })
    return res

def main():
    out = {"calibration": None, "target": None}
    # calibration: q0=6, M=84050 — expect a class rho=(5,1) with n=53, nd=104
    cal = analyze(6, 84050)
    cal_hit = [c for c in cal if c["residue"] == [5, 1]]
    ok = bool(cal_hit) and cal_hit[0]["n"] == 53 and cal_hit[0]["nd"] == 104
    out["calibration"] = {
        "q0": 6, "M": 84050, "expectedRho": [5, 1], "expectedN": 53, "expectedNd": 104,
        "found": cal_hit, "ok": ok,
        "allClasses": [{k: v for k, v in c.items() if k != "argminSubset"} for c in cal],
    }
    print("calibration:", json.dumps(out["calibration"]["found"]))
    print("calibration ok:", ok)
    assert ok, "calibration failed — nd definition mismatch"

    # target: q0=46, M=791282
    tgt = analyze(46, 791282)
    out["target"] = {
        "q0": 46, "M": 791282, "factorization": "2*629^2, 629=17*37",
        "classes": [{k: v for k, v in c.items() if k != "argminSubset"} for c in tgt],
        "argminSubsets": {str(c["residue"]): c["argminSubset"] for c in tgt},
    }
    for c in tgt:
        print(json.dumps({k: v for k, v in c.items() if k != "argminSubset"}))
    json.dump(out, open("outputs/case3-q46-791282.json", "w"), indent=1)

if __name__ == "__main__":
    main()
