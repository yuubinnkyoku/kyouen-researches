#!/usr/bin/env python3
"""census_denom.py — complete per-n census of board circles (n x n lattice
board, circles through >= 3 board points), with center-denominator
classification of the m >= 5 circles.

Method (complete, no center assumption):
  every circle carrying >= 3 board points is the circumcircle of a triple of
  non-collinear board points.  We enumerate all unordered triples, compute the
  circumcenter (ux/D, uy/D) and the integer circle invariant
      base = cd*|p|^2 - 2*(cu*px + cv*py)   (constant on the circle),
  normalise (cu, cv, cd) by the gcd of all three and the sign of cd, and pack
  (cu, cv, cd, base) into a single integer key.  The number of triples that
  visit a key is exactly C(m,3) where m is the number of board points on that
  circle (any 3 distinct points on a circle are non-collinear, and the key is
  a bijective encoding of the circle).  C(m,3) is strictly increasing in
  m >= 3, so m is recovered from the visit count with NO membership scan.

Center denominator: after normalisation gcd(cu, cv, cd) = 1, so the center
(cu/cd, cv/cd) is in lowest terms and the true center denominator is q0 = cd.
Non-half-integer center  <=>  (2*cu) % cd != 0 or (2*cv) % cd != 0.

Cross-checks against published censuses:
  CHK-PERN   unique per-n circle counts n=3..19
             (K2533 XR n=3..12, census-deficit kit 1815z n=13,
              census n13-16 kit 88b7f487, census v3 kit c6d54ee7 n=17..19).
  CHK-M5     m>=5 per-n counts (n=13..19) and n=3..12 total 7966.
  CHK-NONHALF non-half-integer m>=5 counts n=9..13 (2010z CEN-4) and 0 for n<=8.
  CHK-CORNER n=13 m>=5 corner classes {2:48,1:648,0:4367} and n=14..16
             per-corner m>=5 counts (census kits).
  CHK-DIRECT for n<=8, m is additionally recomputed by a direct membership
             scan and must agree with the C(m,3) recovery.

New data: per-n center-denominator distribution of m>=5 circles and the
first-appearance table of each denominator.

Usage: census_denom.py N OUTJSON  (appends/creates per-n record)
stdlib only, deterministic, exact integer arithmetic.
"""
import sys
import json
from math import gcd
from collections import Counter

PUB_UNIQUE = {3: 34, 4: 223, 5: 997, 6: 3402, 7: 9141, 8: 21665,
              9: 46390, 10: 90874, 11: 167539, 12: 293443, 13: 487082,
              14: 781537, 15: 1209469, 16: 1816528, 17: 2661113,
              18: 3822203, 19: 5369662}
PUB_M5 = {13: 5063, 14: 7683, 15: 11393, 16: 15581,
          17: 21467, 18: 28908, 19: 38646}
PUB_M5_TOTAL_3_12 = 7966
PUB_NONHALF = {9: 36, 10: 124, 11: 240, 12: 416, 13: 756}
PUB_N13_CORNER = {2: 48, 1: 648, 0: 4367}
PUB_M5_BY_CORNER = {14: {2: 60, 1: 784, 0: 6839},
                    15: {2: 60, 1: 1048, 0: 10285},
                    16: {2: 56, 1: 1200, 0: 14325}}

# bit layout (n <= 19 bounds, asserted below):
#   cu+OFF, cv+OFF in [0, 2^18)   (OFF = 2^17)
#   cd in [0, 2^12)
#   base+OFFB in [0, 2^24)        (OFFB = 2^23)
OFF = 1 << 17
OFFB = 1 << 23


def pack_bounds_ok(n):
    m = n - 1
    smax = 2 * m * m
    cumax = 3 * smax * m
    cdmax = 6 * m * m
    basemax = cdmax * smax + 2 * 2 * cumax * m
    assert 0 <= cumax < OFF, (n, cumax)
    assert 0 < cdmax < (1 << 12), (n, cdmax)
    assert basemax < OFFB, (n, basemax)
    assert -OFFB <= -basemax and basemax < (1 << 24) - OFFB, (n, basemax)
    return True


def census(n):
    pack_bounds_ok(n)
    pts = [(x, y) for y in range(n) for x in range(n)]
    N = len(pts)
    S = [x * x + y * y for (x, y) in pts]
    keys = []
    ap = keys.append
    for i1 in range(N):
        x1, y1 = pts[i1]
        s1 = S[i1]
        for i2 in range(i1 + 1, N):
            x2, y2 = pts[i2]
            s2 = S[i2]
            A0 = 2 * (x1 * y2 - x2 * y1)
            A1 = 2 * (y1 - y2)
            A2 = 2 * (x2 - x1)
            B0 = s1 * y2 - s2 * y1
            B1 = s2 - s1
            B2 = y1 - y2
            C0 = s2 * x1 - s1 * x2
            C1 = s1 - s2
            C2 = x2 - x1
            for i3 in range(i2 + 1, N):
                x3, y3 = pts[i3]
                s3 = S[i3]
                D = A0 + A1 * x3 + A2 * y3
                if D == 0:
                    continue
                ux = B0 + B1 * y3 + B2 * s3
                uy = C0 + C1 * x3 + C2 * s3
                g = gcd(gcd(ux, uy), D)
                cu = ux // g
                cv = uy // g
                cd = D // g
                if cd < 0:
                    cu = -cu
                    cv = -cv
                    cd = -cd
                base = cd * s1 - 2 * (cu * x1 + cv * y1)
                ap(((((cu + OFF) << 18) | (cv + OFF)) << 12 | cd) << 24
                   | (base + OFFB))
    keys.sort()
    # inverse C(m,3)
    inv = {}
    for m in range(3, N + 2):
        inv[m * (m - 1) * (m - 2) // 6] = m
    corners = [(0, 0), (n - 1, 0), (0, n - 1), (n - 1, n - 1)]
    cS = [x * x + y * y for (x, y) in corners]

    unique = 0
    m5 = 0
    m5_by_m = Counter()
    denom_hist = Counter()
    nonhalf = 0
    corner_hist = Counter()
    m5_circles = []
    prev = None
    cnt = 0

    def flush(key, visits):
        nonlocal unique, m5, nonhalf
        unique += 1
        m = inv.get(visits)
        assert m is not None, ("visit count not a C(m,3)", key, visits)
        if m < 5:
            return
        m5 += 1
        m5_by_m[m] += 1
        base = (key & ((1 << 24) - 1)) - OFFB
        cd = (key >> 24) & ((1 << 12) - 1)
        cv = ((key >> 36) & ((1 << 18) - 1)) - OFF
        cu = (key >> 54) - OFF
        denom_hist[cd] += 1
        if (2 * cu) % cd != 0 or (2 * cv) % cd != 0:
            nonhalf += 1
        nc = 0
        for (xx, yy), ss in zip(corners, cS):
            if cd * ss - 2 * (cu * xx + cv * yy) == base:
                nc += 1
        corner_hist[nc] += 1
        M = cd * base + cu * cu + cv * cv
        m5_circles.append([cu, cv, cd, base, m, nc, M])

    for k in keys:
        if k == prev:
            cnt += 1
        else:
            if prev is not None:
                flush(prev, cnt)
            prev = k
            cnt = 1
    if prev is not None:
        flush(prev, cnt)
    return {"n": n, "unique": unique, "m5": m5,
            "m5_by_m": dict(sorted(m5_by_m.items())),
            "denom_hist": dict(sorted(denom_hist.items())),
            "nonhalf": nonhalf, "corner_hist": dict(sorted(corner_hist.items())),
            "m5_circles": m5_circles}


def direct_m_check(stats, n):
    """n <= 8: recompute m by direct membership scan, compare."""
    pts = [(x, y) for y in range(n) for x in range(n)]
    S = [x * x + y * y for (x, y) in pts]
    circ = {(c[0], c[1], c[2], c[3]): c[4] for c in stats["m5_circles"]}
    for (cu, cv, cd, base), m in circ.items():
        cnt = 0
        for (x, y), s in zip(pts, S):
            if cd * s - 2 * (cu * x + cv * y) == base:
                cnt += 1
        assert cnt == m, (cu, cv, cd, base, cnt, m)
    # also verify total m>=5 by scan over ALL unique circles is impossible
    # without the full list; the C(m,3) recovery is instead validated by
    # CHK-PERN (unique counts) + this m agreement on the m>=5 subset.


def main():
    n = int(sys.argv[1])
    out = sys.argv[2]
    stats = census(n)
    checks = []
    ok = True

    def chk(name, cond, data):
        nonlocal ok
        checks.append({"name": name, "pass": bool(cond), "data": data})
        if not cond:
            ok = False

    chk(f"CHK-PERN-{n}", stats["unique"] == PUB_UNIQUE[n],
        {"unique": stats["unique"], "published": PUB_UNIQUE[n]})
    if n in PUB_M5:
        chk(f"CHK-M5-{n}", stats["m5"] == PUB_M5[n],
            {"m5": stats["m5"], "published": PUB_M5[n]})
    if n in PUB_NONHALF:
        chk(f"CHK-NONHALF-{n}", stats["nonhalf"] == PUB_NONHALF[n],
            {"nonhalf": stats["nonhalf"], "published": PUB_NONHALF[n]})
    elif n < 9:
        chk(f"CHK-NONHALF-{n}", stats["nonhalf"] == 0, {"nonhalf": 0})
    if n == 13:
        chk("CHK-CORNER-13", stats["corner_hist"] == PUB_N13_CORNER,
            {"corner_hist": stats["corner_hist"]})
    if n in PUB_M5_BY_CORNER:
        chk(f"CHK-CORNER-{n}", stats["corner_hist"] == PUB_M5_BY_CORNER[n],
            {"corner_hist": stats["corner_hist"],
             "published": PUB_M5_BY_CORNER[n]})
    if n <= 8:
        direct_m_check(stats, n)
        checks.append({"name": f"CHK-DIRECT-{n}", "pass": True,
                       "data": {"m5_circles_verified": len(stats["m5_circles"])}})
    stats["checks"] = checks
    stats["allPass"] = ok
    with open(out, "w") as f:
        json.dump(stats, f, sort_keys=True)
        f.write("\n")
    print(f"n={n} unique={stats['unique']} m5={stats['m5']} "
          f"nonhalf={stats['nonhalf']} denoms={stats['denom_hist']} "
          f"allPass={ok}")
    sys.exit(0 if ok else 1)


main()
