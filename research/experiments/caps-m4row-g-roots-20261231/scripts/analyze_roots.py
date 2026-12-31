#!/usr/bin/env python3
"""Root-system census of g = NumL_a(t,v)/t^{(M+1)} (2300z fast lane, K8364).

Observational grade (mpmath, 50+ decimal digits, exact Fraction coefficient
conversion).  NOTE: numpy.roots on these badly-scaled polynomials produces
garbage (spurious complex roots, e.g. 22 reported for (45,2) vs 6 true);
high precision with exact coefficient conversion is required.

For v in {2,3}, a in [6,45]:
  - exact polynomial division t^{(M+1)} | Num  (Fraction arithmetic)
  - mpmath polyroots at dps=50, extraprec=1000
  - classification: real vs complex (|imag| > 1e-20), skeleton matching
    (nearest point of {j/(v+1): j in [1,a-1]} U {i/v: i in [1,a-1]}),
    exit root (max real root)
Output: output/root_census.json
"""
import json, sys, time
from fractions import Fraction
import mpmath as mp

mp.mp.dps = 50

def prod(rng):
    r = 1
    for x in rng:
        r *= x
    return r

def NumL(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prod(N - j for j in range(4, a)) * prod(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prod(N - j for j in range(4, a)) * prod(tv - i for i in range(0, 3))
    t3 = tv * prod(N - j for j in range(1, a))
    t4 = (t - a) * t * prod(N - j for j in range(1, a))
    t5 = prod(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prod(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def M_of(a, v): return (a - 1) // (v + 1)

def Num_coeffs(a, v):
    """Exact descending coefficients of NumL_a(t,v) via divided differences."""
    deg = a + 1
    vals = [NumL(a, t, v) for t in range(0, deg + 1)]
    dd = [Fraction(x) for x in vals]
    for k in range(1, deg + 1):
        for i in range(deg, k - 1, -1):
            dd[i] = (dd[i] - dd[i - 1]) / Fraction(k)
    poly = [Fraction(0)] * (deg + 1)
    for k in range(0, deg + 1):
        if dd[k] != 0:
            cur = [Fraction(1)]
            for j in range(k):
                new = [Fraction(0)] * (len(cur) + 1)
                for idx, c in enumerate(cur):
                    new[idx] += c * (-j)
                    new[idx + 1] += c
                cur = new
            for idx, c in enumerate(cur):
                poly[idx] += dd[k] * c
    return poly[::-1]

def poly_div_exact(num_coeffs, div_coeffs):
    num = list(map(Fraction, num_coeffs))
    dv = list(map(Fraction, div_coeffs))
    assert dv[0] == 1
    q = [Fraction(0)] * (len(num) - len(dv) + 1)
    for i in range(len(q)):
        coef = num[i]
        if coef != 0:
            q[i] = coef
            for j in range(1, len(dv)):
                num[i + j] -= coef * dv[j]
    assert all(x == 0 for x in num[len(q):]), "division not exact"
    return q

def falling_desc(m):
    cur = [1]
    for j in range(m):
        new = [0] * (len(cur) + 1)
        for idx, c in enumerate(cur):
            new[idx] += c * (-j)
            new[idx + 1] += c
        cur = new
    return cur[::-1]

def skeleton(a, v):
    pts = set()
    for j in range(1, a):
        pts.add(Fraction(j, v + 1))
    for i in range(1, a):
        pts.add(Fraction(i, v))
    return sorted(pts)

def main():
    out = {"dps": 50, "cases": []}
    t0 = time.time()
    for v in (2, 3):
        for a in range(6, 46):
            M = M_of(a, v)
            q = poly_div_exact(Num_coeffs(a, v), falling_desc(M + 1))
            mpq = [mp.mpf(c.numerator) / mp.mpf(c.denominator) for c in q]
            mx = max(abs(x) for x in mpq)
            mpq = [x / mx for x in mpq]
            roots = mp.polyroots(mpq, maxsteps=300, extraprec=1000)
            assert len(roots) == len(q) - 1, (a, v, len(roots))
            sk = skeleton(a, v)
            reals, complexs = [], []
            for r in roots:
                if abs(mp.im(r)) <= mp.mpf("1e-20"):
                    reals.append(float(mp.re(r)))
                else:
                    complexs.append((float(mp.re(r)), abs(float(mp.im(r)))))
            reals.sort()
            # skeleton matching for real roots
            near = []
            for r in reals:
                best = min(sk, key=lambda s: abs(float(s) - r))
                dist = abs(float(best) - r)
                near.append({"root": round(r, 6), "skeleton": str(best),
                             "dist": round(dist, 6), "close": dist < 0.05})
            nclose = sum(1 for x in near if x["close"])
            exit_root = reals[-1] if reals else None
            out["cases"].append({
                "a": a, "v": v, "M": M, "deg_g": len(q) - 1,
                "n_real": len(reals), "n_complex": len(complexs),
                "complex_pairs": [{"re": round(x[0], 6), "absim": round(x[1], 6)} for x in complexs],
                "real_roots": [round(x, 6) for x in reals],
                "n_close_to_skeleton": nclose,
                "exit_root": round(exit_root, 6) if exit_root is not None else None,
            })
            print(f"v={v} a={a}: real={len(reals)} complex={len(complexs)} close={nclose}/{len(reals)} exit={exit_root and round(exit_root,3)}")
    out["seconds"] = round(time.time() - t0, 1)
    with open("output/root_census.json", "w") as f:
        json.dump(out, f, separators=(",", ":"))
    # summary
    allreal = [c for c in out["cases"] if c["n_complex"] == 0]
    print(f"total {len(out['cases'])} cases, all-real: {len(allreal)}")
    first = min((c for c in out["cases"] if c["n_complex"] > 0), key=lambda c: (c["v"], c["a"]), default=None)
    if first:
        print(f"first non-real case: (a={first['a']}, v={first['v']}) with {first['n_complex']} complex roots")
    print(f"saved output/root_census.json ({out['seconds']}s)")

if __name__ == "__main__":
    main()
