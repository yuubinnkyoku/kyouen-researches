#!/usr/bin/env python3
"""probe_nonhalf_ext.py — complete non-half-integer-center (q0 = cd >= 3)
circle census on boards n = 20, 21, 22 (extension of the n = 3..19
denominator census to answer: at which board size does center denominator 5
first appear, and do any other new denominators appear?).

Method (complete, same as census_denom.py): every circle carrying >= 3
board points is the circumcircle of a triple of non-collinear board points.
All unordered triples are enumerated, the circumcircle invariant
    base = cd*|p|^2 - 2*(cu*px + cv*py)   (constant on the circle)
is computed in exact integer arithmetic, (cu, cv, cd) is normalised by
gcd and sign, and the key is packed as in census_denom.py.  Keys with
cd <= 2 are dropped BEFORE counting (a reduced centre denominator cd >= 3
is exactly a non-half-integer centre: if cd | 2cu and cd | 2cv with
gcd(cu, cv, cd) = 1, then every odd prime of cd divides cu and cv, and if
4 | cd then 2 | cu and 2 | cv; both contradict gcd = 1, so cd <= 2).
Dropping cd <= 2 keys does not affect the visit count of any kept key, so
m is still recovered exactly from the visit count via C(m, 3).

Every m >= 5 circle found is then verified independently by the
residue-class parametrisation (theorem RC): its lattice points are exactly
P = (z + w0)/cd for z in Z[i] with |z|^2 = M, z = -w0 (mod cd), where
w0 = (cu, cv), M = cd*base + cu^2 + cv^2; the number of these points
inside [0, n)^2 must equal m, and a direct geometric box scan must agree.
OB' is checked as well (r_2(M) >= 4m for cd >= 3).

Usage: probe_nonhalf_ext.py N OUTJSON   (N in 20..22; the pack layout of
census_denom.py is asserted to fit, which holds exactly for n <= 22).
stdlib only, deterministic, exact integer arithmetic.
"""
import sys
import json
from math import gcd, isqrt
from collections import Counter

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
    assert basemax < (1 << 24) - OFFB, (n, basemax)
    return True


def class_scan(cu, cv, cd, M):
    """all z = -w0 (mod cd) with |z|^2 = M (residue-class enumeration)."""
    u1 = (-cu) % cd
    u2 = (-cv) % cd
    R = isqrt(M // (cd * cd)) + 1
    out = []
    for t1 in range(-(R + 1), R + 2):
        x = u1 + cd * t1
        for t2 in range(-(R + 1), R + 2):
            y = u2 + cd * t2
            if x * x + y * y == M:
                out.append((x, y))
    return out


def geom_scan(cu, cv, cd, base):
    """all lattice points on the circle (geometric box scan, independent)."""
    M = cd * base + cu * cu + cv * cv
    R = isqrt(M // (cd * cd)) + 1
    cx = cu // cd
    cy = cv // cd
    out = []
    for x in range(cx - R - 1, cx + R + 2):
        for y in range(cy - R - 1, cy + R + 2):
            if cd * (x * x + y * y) - 2 * (cu * x + cv * y) == base:
                out.append((x, y))
    return out


def r2(m):
    """number of representations m = a^2 + b^2 (order/sign counted)."""
    d = 1
    while m % 4 == 0:
        m //= 4
    f = Counter()
    x = m
    p = 2
    # trial division is fine: M <= ~ 10^7 for these boards
    d2 = 1
    while p * p <= x:
        while x % p == 0:
            f[p] += 1
            x //= p
        p += 1
    if x > 1:
        f[x] += 1
    for p, e in f.items():
        if p % 4 == 3:
            assert e % 2 == 0, ("odd exponent of 3mod4 prime", p, e)
        elif p != 2:
            d2 *= (e + 1)
    return 4 * d2


def probe(n):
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
                if cd <= 2:
                    continue
                base = cd * s1 - 2 * (cu * x1 + cv * y1)
                ap(((((cu + OFF) << 18) | (cv + OFF)) << 12 | cd) << 24
                   | (base + OFFB))
    # inverse C(m, 3)
    inv = {}
    for m in range(3, 200):
        inv[m * (m - 1) * (m - 2) // 6] = m
    corners = [(0, 0), (n - 1, 0), (0, n - 1), (n - 1, n - 1)]
    cS = [x * x + y * y for (x, y) in corners]

    keys.sort()
    rows = []
    denom_hist = Counter()
    m5_by_m = Counter()
    bad = []
    uniq = 0

    def process(key, v):
        nonlocal uniq
        uniq += 1
        m = inv.get(v)
        if m is None:
            bad.append(("visit-not-C(m,3)", key, v))
            return
        if m < 5:
            return
        base = (key & ((1 << 24) - 1)) - OFFB
        cd = (key >> 24) & ((1 << 12) - 1)
        cv = ((key >> 36) & ((1 << 18) - 1)) - OFF
        cu = (key >> 54) - OFF
        M = cd * base + cu * cu + cv * cv
        # RC verification: class enumeration == geometric scan,
        # in-board count == m
        zs = class_scan(cu, cv, cd, M)
        pts_c = [((z[0] + cu) // cd, (z[1] + cv) // cd) for z in zs]
        if len(set(pts_c)) != len(pts_c):
            bad.append(("class-dup", cu, cv, cd, base))
        gs = geom_scan(cu, cv, cd, base)
        if sorted(pts_c) != sorted(gs):
            bad.append(("class-vs-geom", cu, cv, cd, base))
        inb = [p for p in pts_c if 0 <= p[0] < n and 0 <= p[1] < n]
        if len(inb) != m:
            bad.append(("inboard-vs-m", cu, cv, cd, base, len(inb), m))
        if len(pts_c) < m:
            bad.append(("class<board", cu, cv, cd, base, len(pts_c), m))
        # OB': r_2(M) >= 4m for cd >= 3
        if r2(M) < 4 * m:
            bad.append(("obp-violation", cu, cv, cd, base, r2(M), 4 * m))
        # congruence M = cu^2 + cv^2 (mod cd)
        if (M - (cu * cu + cv * cv)) % cd != 0:
            bad.append(("congruence", cu, cv, cd, base))
        nc = 0
        for (xx, yy), ss in zip(corners, cS):
            if cd * ss - 2 * (cu * xx + cv * yy) == base:
                nc += 1
        denom_hist[cd] += 1
        m5_by_m[m] += 1
        rows.append([cu, cv, cd, base, m, nc, M])

    prev = None
    cnt = 0
    for k in keys:
        if k == prev:
            cnt += 1
        else:
            if prev is not None:
                process(prev, cnt)
            prev = k
            cnt = 1
    if prev is not None:
        process(prev, cnt)
    del keys
    rows.sort()
    return {"n": n, "nonhalf_m5": len(rows),
            "nonhalf_unique_m3plus": uniq,
            "denom_hist": dict(sorted(denom_hist.items())),
            "m5_by_m": dict(sorted(m5_by_m.items())),
            "circles": rows, "violations": bad}


def main():
    n = int(sys.argv[1])
    out = sys.argv[2]
    assert 19 <= n <= 22, "extension range (19 allowed for cross-validation)"
    res = probe(n)
    res["allPass"] = not res["violations"]
    with open(out, "w") as f:
        json.dump(res, f, sort_keys=True)
        f.write("\n")
    print(f"n={n} nonhalf_m5={res['nonhalf_m5']} "
          f"denoms={res['denom_hist']} violations={len(res['violations'])} "
          f"allPass={res['allPass']}")
    sys.exit(0 if res["allPass"] else 1)


main()
