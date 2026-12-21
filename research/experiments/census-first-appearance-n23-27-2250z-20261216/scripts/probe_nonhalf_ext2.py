#!/usr/bin/env python3
"""probe_nonhalf_ext2.py — complete non-half-integer-center (q0 = cd >= 3)
circle census on boards n = 23..28 (pack-layout extension of
probe_nonhalf_ext.py, which covered n <= 22).

Motivation: the published pack layout of census_denom.py /
probe_nonhalf_ext.py (cu,cv 18-bit fields, cd 12 bits, base 24 bits) is
exactly exhausted at n = 23 (basemax(23) = 8,433,216 spills the 24-bit
base field).  This script widens the layout to cu,cv 19-bit fields
(OFF = 2^18), cd 13 bits, base 26 bits (OFFB = 2^25), valid for all
n <= 32 (asserted per run; the run range here is capped at n <= 28 for
time/memory).

Memory: a one-pass key list needs ~40 bytes per kept triple (~22M unique
non-half keys at n = 24 already exceed the ~1 GB sandbox), so this script
uses a TWO-PASS scheme that never stores more than 8 bytes per kept
triple plus small per-bucket transients:

  Pass 1 enumerates all triples, reduces the circumcentre to
  (cu, cv, cd) exactly as in probe_nonhalf_ext.py, drops cd <= 2, and
  appends the 51-bit centre invariant
      hi = ((cu + OFF) << 32) | ((cv + OFF) << 13) | cd
  into one of 8192 array('q') buckets, mixed by
      b = (((cu + OFF) >> 5) ^ ((cv + OFF) >> 5) ^ cd) & 8191
  (any deterministic function of the centre works; the XOR mix keeps the
  dense small-centre region spread out — measured max bucket at n = 23 is
  ~617k entries, i.e. ~25 MB of transient Python ints during tolist).
  Buckets are sorted and every hi value occurring >= 2 times is collected
  into a python set `dupset` (8 bytes per kept triple in steady state;
  dupset is large — 2.68M centres at n = 25 — because every m = 4 circle
  and every pair of concentric circles contributes).

  Pass 2 re-enumerates the triples; only triples whose hi is in dupset
  append (hi, base + OFFB) to two parallel array('q') per bucket
  (16 bytes per stored triple).  Every circle with m >= 4 board points
  has C(m,3) >= 4 >= 2 triples, all with the same centre invariant, so
  its hi is in dupset and ALL of its triples are stored.  Each bucket is
  then processed independently: the stored pairs are combined into the
  full 77-bit keys
      key = (hi << 26) | (base + OFFB)
  (as transient per-bucket Python ints, <= ~400k at a time), sorted, and
  run-length counted.  All triples of a circle share the same centre
  invariant and hence the same bucket, so the visit count of a key within
  its bucket is exactly C(m,3) and m is recovered exactly as in the
  one-pass script.  hi values occurring >= 2 times can also come from
  concentric circles (same centre, different base); their keys are
  stored harmlessly and dropped by exact visit counting (m = 3).
  Circles whose centre invariant is unique to them are never stored and
  can never reach m >= 5.

  The total number of unique non-half circles (m >= 3) is recovered
  exactly: unique = (# hi values with exactly 1 occurrence in pass 1,
  each carrying exactly one m = 3 circle) + (# distinct keys stored in
  pass 2, i.e. all circles of dupset centres).

Every m >= 5 circle found is verified independently by the
residue-class parametrisation (theorem RC) exactly as in
probe_nonhalf_ext.py: class enumeration == geometric box scan,
in-board count == m, OB' (r_2(M) >= 4m for cd >= 3), congruence
M = cu^2 + cv^2 (mod cd).

Output JSON structure is IDENTICAL to probe_nonhalf_ext.py, and for
n = 19..22 the outputs are byte-identical to the published probe outputs
(sha256 in REGENERABLE-sha256.md of the 2035z kit) — this is the
cross-validation of the layout extension and the two-pass scheme.

Usage: probe_nonhalf_ext2.py N OUTJSON   (N in 19..28).
stdlib only, deterministic, exact integer arithmetic.
"""
import sys
import json
from math import gcd, isqrt
from array import array
from collections import Counter

OFF = 1 << 18
OFFB = 1 << 25
NBUCK = 8192


def pack_bounds_ok(n):
    m = n - 1
    smax = 2 * m * m
    cumax = 3 * smax * m
    cdmax = 6 * m * m
    basemax = cdmax * smax + 2 * 2 * cumax * m
    assert 0 <= cumax < OFF, (n, cumax)
    assert 0 < cdmax < (1 << 13), (n, cdmax)
    assert basemax <= OFFB, (n, basemax)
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
    # trial division is fine: M <= ~ 10^8 for these boards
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


def enumerate_triples(n):
    """yield the reduced circumcircle data of every non-collinear triple.

    Emits (cu, cv, cd, x1, y1, s1) with cd >= 3 (non-half-integer centre),
    gcd(cu, cv, cd) = 1, cd > 0; (x1, y1, s1) is the first triple point
    (needed to compute base = cd*s1 - 2*(cu*x1 + cv*y1) in pass 2).
    """
    pts = [(x, y) for y in range(n) for x in range(n)]
    N = len(pts)
    S = [x * x + y * y for (x, y) in pts]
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
                yield cu, cv, cd, x1, y1, s1


def probe(n):
    pack_bounds_ok(n)

    # ---- pass 1: centre-invariant multiplicity ----
    buckets = [array("q") for _ in range(NBUCK)]
    for cu, cv, cd, x1, y1, s1 in enumerate_triples(n):
        hi = ((cu + OFF) << 32) | ((cv + OFF) << 13) | cd
        buckets[(((cu + OFF) >> 5) ^ ((cv + OFF) >> 5) ^ cd) & (NBUCK - 1)].append(hi)
    dupset = set()
    dup_add = dupset.add
    uniq_hi_single = 0
    for bi in range(NBUCK):
        arr = buckets[bi]
        buckets[bi] = None
        if not len(arr):
            continue
        lst = arr.tolist()
        del arr
        lst.sort()
        prev = lst[0]
        cnt = 1
        for v in lst[1:]:
            if v == prev:
                cnt += 1
            else:
                if cnt == 1:
                    uniq_hi_single += 1
                else:
                    dup_add(prev)
                prev = v
                cnt = 1
        if cnt == 1:
            uniq_hi_single += 1
        else:
            dup_add(prev)
        del lst

    # ---- pass 2: (hi, base) pairs only for candidate centres ----
    hi_arrs = [array("q") for _ in range(NBUCK)]
    lo_arrs = [array("q") for _ in range(NBUCK)]
    dup_has = dupset.__contains__
    for cu, cv, cd, x1, y1, s1 in enumerate_triples(n):
        hi = ((cu + OFF) << 32) | ((cv + OFF) << 13) | cd
        if not dup_has(hi):
            continue
        base = cd * s1 - 2 * (cu * x1 + cv * y1)
        b = (((cu + OFF) >> 5) ^ ((cv + OFF) >> 5) ^ cd) & (NBUCK - 1)
        hi_arrs[b].append(hi)
        lo_arrs[b].append(base + OFFB)
    del dupset

    # inverse C(m, 3)
    inv = {}
    for m in range(3, 200):
        inv[m * (m - 1) * (m - 2) // 6] = m
    corners = [(0, 0), (n - 1, 0), (0, n - 1), (n - 1, n - 1)]
    cS = [x * x + y * y for (x, y) in corners]

    rows = []
    denom_hist = Counter()
    m5_by_m = Counter()
    bad = []
    uniq_stored = 0

    def process(key, v):
        nonlocal uniq_stored
        uniq_stored += 1
        m = inv.get(v)
        if m is None:
            bad.append(("visit-not-C(m,3)", key, v))
            return
        if m < 5:
            return
        base = (key & ((1 << 26) - 1)) - OFFB
        cd = (key >> 26) & ((1 << 13) - 1)
        cv = ((key >> 39) & ((1 << 19) - 1)) - OFF
        cu = ((key >> 58) & ((1 << 19) - 1)) - OFF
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

    # ---- per-bucket: combine, sort, run-length ----
    for bi in range(NBUCK):
        ha = hi_arrs[bi]
        la = lo_arrs[bi]
        hi_arrs[bi] = None
        lo_arrs[bi] = None
        if not len(ha):
            continue
        keys = [(h << 26) | l for h, l in zip(ha, la)]
        del ha, la
        keys.sort()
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
    # unique non-half circles with m >= 3:
    #   centres with a single pass-1 occurrence carry exactly one m=3 circle;
    #   centres in dupset have all their circles stored and counted.
    uniq = uniq_hi_single + uniq_stored
    return {"n": n, "nonhalf_m5": len(rows),
            "nonhalf_unique_m3plus": uniq,
            "denom_hist": dict(sorted(denom_hist.items())),
            "m5_by_m": dict(sorted(m5_by_m.items())),
            "circles": rows, "violations": bad}


def main():
    n = int(sys.argv[1])
    out = sys.argv[2]
    assert 19 <= n <= 28, "extension range (19..22 cross-validation, 23..28 new)"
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
