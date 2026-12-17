#!/usr/bin/env python3
"""rc_theory.py — machine verification of the residue-class theory of
rational-center lattice circles.

Theorems (hand proofs in the K item / kit README; this script verifies every
consequence in exact integer arithmetic):

  RC  (residue-class parametrisation): a circle with center c = w0/q0
      (w0 = (a,b), true denominator q0) and radius R carries exactly the
      lattice points P = (z + w0)/q0 where z runs over
          {z in Z[i] : |z|^2 = M, z ≡ -w0 (mod q0)},   M = q0^2 R^2 in Z.
      The lattice-point count of the circle is the size of one residue class
      of representations of M.

  OB' (orbit bound): for q0 >= 3 every primitive class mod q0 has D4-orbit
      size >= 4, so r_2(M) >= 4m for any circle with center denominator q0
      and m lattice points; m >= 5 forces r_2(M) >= 20, hence M >= 325
      (min{M : r_2(M) >= 20} = 325).

  EX  (existence): for every q0 >= 1 the circle centered ((q0-1)/q0, 0) with
      radius N(g)^2/q0, g = (1+q0) + q0*i, carries the 5 lattice points
      P_j = (g^j * conj(g)^(4-j) + (q0-1, 0))/q0, j = 0..4.
      (N(g) is odd and all its prime factors are ≡ 1 (mod 4): any odd prime
      dividing s^2+1 with s odd satisfies (-1/p) = 1.)

Checks:
  EX-1..64    witness verification per q0 (exact Gaussian arithmetic).
  OB'-WITN    r_2(N(g)^4) >= 20 for all q0 via factorisation of N(g).
  OB'-CENSUS  for every m>=5 census circle n=3..19 (136,707 circles):
              r_2(M) >= 4m when q0 >= 3, r_2(M) >= m otherwise, with
              M = cd*base + cu^2 + cv^2, plus the congruence
              M ≡ cu^2 + cv^2 (mod cd)   (i.e. M ≡ |u|^2 mod q0).
  RC-SCAN     deep two-way verification (class enumeration vs geometric box
              scan, both finding the full lattice point set of the circle)
              on all q0 >= 3 census circles with R <= 12 (31,960 circles)
              plus a deterministic random sample of 500 q0 <= 2 circles.
  CROSS       census min-M per denominator >= minq_search minimum;
              census first appearance n <= n_full of the minq example.

Usage: rc_theory.py OUTJSON
stdlib only, deterministic (fixed seed), exact integer arithmetic.
"""
import sys
import json
import random
from math import gcd, isqrt
from collections import Counter

Q0MAX = 64
SIEVE = 1_000_000

# ---------- factorisation: SPF sieve (all census M <= 18,850) ----------
SPF = list(range(SIEVE + 1))
for i in range(2, isqrt(SIEVE) + 1):
    if SPF[i] == i:
        for j in range(i * i, SIEVE + 1, i):
            if SPF[j] == j:
                SPF[j] = i


def factor(m):
    assert m <= SIEVE, ("M exceeds sieve", m)
    f = Counter()
    while m > 1:
        p = SPF[m]
        while m % p == 0:
            f[p] += 1
            m //= p
    return f


def r2_from_factors(f):
    d = 1
    for p, e in f.items():
        if p % 4 == 3:
            assert e % 2 == 0, ("odd exponent of 3mod4 prime", p, e)
        elif p != 2:
            d *= (e + 1)
    return 4 * d


def r2(m):
    return r2_from_factors(factor(m))


# ---------- Gaussian integer helpers ----------
def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def gconj(z):
    return (z[0], -z[1])


def gnorm(z):
    return z[0] * z[0] + z[1] * z[1]


# ---------- EX witnesses ----------
ex_results = []
ex_ok = True
ob_witn_ok = True
for q0 in range(1, Q0MAX + 1):
    g = (1 + q0, q0)
    gb = gconj(g)
    Ng = gnorm(g)
    M = Ng ** 4
    gp = [(1, 0)]
    for _ in range(4):
        gp.append(gmul(gp[-1], g))
    gbp = [(1, 0)]
    for _ in range(4):
        gbp.append(gmul(gbp[-1], gb))
    w0 = (q0 - 1, 0)
    pts = []
    ok = True
    for j in range(5):
        z = gmul(gp[j], gbp[4 - j])
        if z[0] % q0 != 1 % q0 or z[1] % q0 != 0:
            ok = False
        if gnorm(z) != M:
            ok = False
        P = ((z[0] + w0[0]) // q0, (z[1] + w0[1]) // q0)
        if P[0] * q0 != z[0] + w0[0] or P[1] * q0 != z[1] + w0[1]:
            ok = False
        if gnorm((P[0] * q0 - w0[0], P[1] * q0 - w0[1])) != M:
            ok = False
        pts.append(P)
    if len(set(pts)) != 5:
        ok = False
    if gcd(gcd(w0[0], w0[1]), q0) != 1:
        ok = False
    # OB' on the witness: N(g) odd, all prime factors ≡ 1 mod 4
    fN = factor(Ng)
    witn_ok = Ng % 2 == 1
    r2M = 4
    for p, e in fN.items():
        if p % 4 != 1:
            witn_ok = False
        r2M *= (4 * e + 1)
    if r2M < 20:
        witn_ok = False
    ex_ok = ex_ok and ok
    ob_witn_ok = ob_witn_ok and witn_ok
    ex_results.append({"q0": q0, "Ng": Ng, "M": str(M), "ok": ok,
                       "r2M": r2M, "witness_ok": witn_ok,
                       "points": pts})

# ---------- load census ----------
circles = []
for n in range(3, 20):
    with open(f"output/census-n{n}.json") as f:
        st = json.load(f)
        for c in st["m5_circles"]:
            circles.append((n, c[0], c[1], c[2], c[3], c[4], c[6]))

# ---------- OB'-CENSUS + congruence ----------
ob_bad = []
cong_bad = []
for (n, cu, cv, cd, base, m, M) in circles:
    if (M - (cu * cu + cv * cv)) % cd != 0:
        cong_bad.append((n, cu, cv, cd, M))
    rr = r2(M)
    need = 4 * m if cd >= 3 else m
    if rr < need:
        ob_bad.append((n, cu, cv, cd, m, M, rr))

# ---------- RC-SCAN (deep, two-way) ----------
rng = random.Random(20261216)


def class_scan(cu, cv, cd, M):
    """all z ≡ -w0 (mod cd) with |z|^2 = M, via the class lattice."""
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
    return (u1, u2), out


def geom_scan(cu, cv, cd, base):
    """all lattice points on the circle (geometric box scan, independent of
    class theory)."""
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


def circle_board_points(cu, cv, cd, base, n):
    pts = []
    for x in range(n):
        for y in range(n):
            if cd * (x * x + y * y) - 2 * (cu * x + cv * y) == base:
                pts.append((x, y))
    return pts


scan_targets = [i for i, c in enumerate(circles)
                if c[3] >= 3 and c[6] / (c[3] * c[3]) <= 144]
low = [i for i, c in enumerate(circles)
       if c[3] <= 2 and c[6] / (c[3] * c[3]) <= 144]
scan_targets += rng.sample(low, min(500, len(low)))

scan_bad = []
scanned = 0
scanned_nonhalf = 0
m_class_geq = 0
for idx in scan_targets:
    n, cu, cv, cd, base, m, M = circles[idx]
    u, zs = class_scan(cu, cv, cd, M)
    # the circle's own lift w0 = (cu, cv); z ≡ -w0 (mod cd), P = (z+w0)/cd
    pts = [((z[0] + cu) // cd, (z[1] + cv) // cd) for z in zs]
    if len(set(pts)) != len(pts):
        scan_bad.append((idx, "dup"))
    gs = geom_scan(cu, cv, cd, base)
    if sorted(pts) != sorted(gs):
        scan_bad.append((idx, "class-vs-geom"))
    bp = circle_board_points(cu, cv, cd, base, n)
    if len(bp) != m:
        scan_bad.append((idx, "board-count", len(bp), m))
    if not set(bp) <= set(pts):
        scan_bad.append((idx, "board-subset"))
    if len(pts) < m:
        scan_bad.append((idx, "m-class<m-board", len(pts), m))
    if len(pts) >= m:
        m_class_geq += 1
    scanned += 1
    if cd >= 3:
        scanned_nonhalf += 1

# ---------- CROSS with minq ----------
with open("output/minq-table.json") as f:
    minq = json.load(f)["results"]
census_minM = {}
census_first = {}
for (n, cu, cv, cd, base, m, M) in circles:
    if cd not in census_minM or M < census_minM[cd]:
        census_minM[cd] = M
    if cd not in census_first or n < census_first[cd]:
        census_first[cd] = n
cross_bad = []
for q, r in minq.items():
    q0 = int(q)
    if r is None:
        continue
    if q0 in census_minM and census_minM[q0] < r["minM"]:
        cross_bad.append(("census-minM-below-minq", q0, census_minM[q0], r["minM"]))
    if q0 in census_first and census_first[q0] > r["n_full"]:
        cross_bad.append(("first-appearance", q0, census_first[q0], r["n_full"]))

# ---------- summary ----------
checks = []


def chk(name, cond, data):
    checks.append({"name": name, "pass": bool(cond), "data": data})
    if not cond:
        print(f" FAIL {name}")


chk("EX-1..64-WITNESSES", ex_ok, {"n": len(ex_results)})
chk("OB'-WITNESS-r2", ob_witn_ok, {"n": len(ex_results)})
chk("OB'-CENSUS", not ob_bad,
    {"circles": len(circles), "bad": ob_bad[:5]})
chk("CONGRUENCE-CENSUS", not cong_bad,
    {"circles": len(circles), "bad": cong_bad[:5]})
chk("RC-SCAN", not scan_bad,
    {"scanned": scanned, "scanned_nonhalf": scanned_nonhalf,
     "m_class>=m_board": m_class_geq, "bad": scan_bad[:5]})
chk("CROSS-MINQ", not cross_bad, {"bad": cross_bad[:5],
                                  "census_first": census_first})
allpass = all(c["pass"] for c in checks)
log = {"meta": {"script": "rc_theory.py", "Q0MAX": Q0MAX},
       "allPass": allpass, "checks": checks,
       "census_minM_per_denom": {str(k): v for k, v in sorted(census_minM.items())},
       "census_first_appearance": {str(k): v for k, v in sorted(census_first.items())},
       "ex_witnesses": ex_results}
with open(sys.argv[1], "w") as f:
    json.dump(log, f, sort_keys=True, indent=1)
    f.write("\n")
print(f"allPass={allpass}")
print(f"OB'-CENSUS circles={len(circles)} ob_bad={len(ob_bad)} cong_bad={len(cong_bad)}")
print(f"RC-SCAN scanned={scanned} nonhalf={scanned_nonhalf} bad={len(scan_bad)}")
print(f"census_first={census_first}")
print(f"census_minM={census_minM}")
sys.exit(0 if allpass else 1)
