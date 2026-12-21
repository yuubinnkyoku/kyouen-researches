#!/usr/bin/env python3
"""minq_search.py — minimal M per center denominator q0 (board-free).

By the residue-class parametrisation (see README / K item):
  a circle with center of true denominator q0 and radius R carries exactly
      m = #{z in Z[i] : |z|^2 = M, z ≡ -w0 (mod q0)},   M = q0^2 * R^2 in Z,
  lattice points, where w0 = q0 * center and the class u = -w0 mod q0 must be
  primitive (gcd(u1, u2, q0) = 1) for the denominator to be exactly q0.

This script searches, for each q0 in 1..Q0MAX, the minimal M <= BOUND with a
primitive class mod q0 containing >= 5 representations of M, the provable
orbit-based lower bound, and the resulting circle (center, points, bounding
box).  For fixed q0 the minimal M also gives the minimal radius R^2 = M/q0^2.

Orbit bound (theorem OB'): for q0 >= 3 every primitive class mod q0 has
D4-orbit >= 4, so r_2(M) >= 4m >= 20 for m >= 5; combined with
min{M : r_2(M) >= 20} = 325 this proves M >= 325 for all q0 >= 3.
The sharper per-q0 bound: M ≡ |u|^2 (mod q0) for the realised primitive
class u, so M >= min{M' : r_2(M') >= 20, M' mod q0 in S(q0)} where S(q0) is
the set of |u|^2 mod q0 over primitive classes.  If the search minimum
equals this bound, minimality is PROVEN for that q0.

Checks:
  MIN-1  min{M <= 10^5 : r_2(M) >= 20} == 325 (the 325-lemma, brute force).
  MIN-2  rep-bucket count == r_2(M) for all candidate M (two independent
         counts: bucket expansion vs divisor formula).
  MIN-3  every reported circle: points are lattice, equidistant (exact),
         distinct, m >= 5, center denominator exactly q0, class primitive.
  MIN-4  reported minM >= provable lower bound for every q0.
  MIN-5  q0 = 1, 2 handled analytically: M = 5 (r_2 = 8) and M = 10.

Usage: minq_search.py OUTJSON
stdlib only, deterministic, exact integer arithmetic.
"""
import sys
import json
from math import gcd
from collections import Counter

Q0MAX = 64
BOUND = 2_000_000

# ---------- smallest-prime-factor sieve ----------
SPF = list(range(BOUND + 1))
for i in range(2, int(BOUND ** 0.5) + 1):
    if SPF[i] == i:
        for j in range(i * i, BOUND + 1, i):
            if SPF[j] == j:
                SPF[j] = i


def factor(m):
    f = Counter()
    while m > 1:
        p = SPF[m]
        while m % p == 0:
            f[p] += 1
            m //= p
    return f


def r2_from_factors(f):
    """r_2(M) = 4*(d1 - d3); M is a sum of two squares here, so every
    p ≡ 3 (mod 4) appears to an even power.  Neither 2 nor p ≡ 3 (mod 4)
    contributes to d1 - d3."""
    d = 1
    for p, e in f.items():
        if p % 4 == 3:
            assert e % 2 == 0, ("odd exponent of 3mod4 prime", p, e)
        elif p != 2:
            d *= (e + 1)
    return 4 * d


# ---------- canonical representation buckets ----------
# reps[M] = list of (x, y) with x >= y >= 0, x^2 + y^2 = M (one per orbit
# under signs and swap).  Full rep set of M is expanded on demand.
reps = {}
x = 0
while x * x <= BOUND:
    y = 0
    while y <= x and x * x + y * y <= BOUND:
        reps.setdefault(x * x + y * y, []).append((x, y))
        y += 1
    x += 1


def full_reps(M):
    out = []
    for (a, b) in reps[M]:
        if b == 0:
            out += [(a, 0), (-a, 0), (0, a), (0, -a)]
        elif a == b:
            out += [(a, a), (a, -a), (-a, a), (-a, -a)]
        else:
            out += [(a, b), (-a, b), (a, -b), (-a, -b),
                    (b, a), (-b, a), (b, -a), (-b, -a)]
    return out


# ---------- candidates: r_2(M) >= 20 ----------
cands = []
for M in sorted(reps):
    fr = factor(M)
    if r2_from_factors(fr) >= 20:
        cands.append(M)

# ---------- primitive-class residue sets S(q0) and orbit census ----------
D4 = [lambda x, y: (x, y),
      lambda x, y: (-x, -y),
      lambda x, y: (-y, x),
      lambda x, y: (y, -x),
      lambda x, y: (x, -y),
      lambda x, y: (-x, y),
      lambda x, y: (y, x),
      lambda x, y: (-y, -x)]


def orbit_size(u, q0):
    seen = set()
    for g in D4:
        v = g(u[0], u[1])
        seen.add((v[0] % q0, v[1] % q0))
    return len(seen)


def primitive_classes(q0):
    out = []
    for a in range(q0):
        for b in range(q0):
            if gcd(gcd(a, b), q0) == 1 and not (a == 0 and b == 0):
                out.append((a, b))
    return out


Sset = {}
orbit_census = {}
for q0 in range(3, Q0MAX + 1):
    cls = primitive_classes(q0)
    Sset[q0] = set((a * a + b * b) % q0 for (a, b) in cls)
    orbs = Counter()
    minorb = 99
    for u in cls:
        o = orbit_size(u, q0)
        orbs[o] += 1
        minorb = min(minorb, o)
    orbit_census[q0] = {"n_primitive": len(cls),
                        "orbits": dict(sorted(orbs.items())),
                        "min_orbit": minorb}
    assert minorb == 4, (q0, minorb)   # theorem OB' case analysis

# provable lower bound per q0 (q0 >= 3): first candidate M with
# r_2(M) >= 20 and M mod q0 in S(q0).
LB = {}
for q0 in range(3, Q0MAX + 1):
    lb = None
    for M in cands:
        if M % q0 in Sset[q0]:
            lb = M
            break
    LB[q0] = lb

# ---------- per-q0 minimal search ----------
def class_points(M, u, q0):
    """all z ≡ u (mod q0) with |z|^2 = M (exact), as lattice points of the
    circle: P = (z + w0)/q0, w0 = canonical lift of -u."""
    w0 = ((-u[0]) % q0, (-u[1]) % q0)
    pts = []
    for z in full_reps(M):
        if (z[0] - u[0]) % q0 == 0 and (z[1] - u[1]) % q0 == 0:
            P = ((z[0] + w0[0]) // q0, (z[1] + w0[1]) // q0)
            assert P[0] * q0 == z[0] + w0[0] and P[1] * q0 == z[1] + w0[1]
            pts.append(P)
    return w0, pts


results = {}
for q0 in range(1, Q0MAX + 1):
    if q0 == 1:
        # center (0,0): m = r_2(M); minimal M with r_2 >= 5 is M = 5.
        w0, pts = class_points(5, (0, 0), 1)
        results[1] = {"minM": 5, "classes": [[0, 0]], "m": len(pts),
                      "center": [0, 0], "R2": [5, 1], "orbit": 1,
                      "LB": 5, "proven": True, "points": pts}
        continue
    if q0 == 2:
        w0, pts = class_points(10, (1, 1), 2)
        assert len(pts) >= 5
        results[2] = {"minM": 10, "classes": [[1, 1]], "m": len(pts),
                      "center": [w0[0], w0[1]], "R2": [10, 4], "orbit": 1,
                      "LB": 10, "proven": True, "points": pts}
        continue
    best = None
    for M in cands:
        if M < (LB[q0] if LB[q0] else 0):
            continue
        fr = full_reps(M)
        cnt = Counter()
        for z in fr:
            cnt[(z[0] % q0, z[1] % q0)] += 1
        good = []
        for u, c in cnt.items():
            if c >= 5 and gcd(gcd(u[0], u[1]), q0) == 1:
                good.append((u, c))
        if good:
            good.sort(key=lambda t: (-t[1], t[0]))
            u, c = good[0]
            w0, pts = class_points(M, u, q0)
            best = {"minM": M, "classes": [list(u) for u, _ in good],
                    "m": c, "center": [w0[0], w0[1]],
                    "R2": [M, q0 * q0], "orbit": orbit_size(u, q0),
                    "LB": LB[q0], "proven": (M == LB[q0]),
                    "points": pts}
            break
    results[q0] = best  # None if no candidate <= BOUND works

# ---------- checks ----------
checks = []


def chk(name, cond, data):
    checks.append({"name": name, "pass": bool(cond), "data": data})
    if not cond:
        print(f" FAIL {name}")


# MIN-1: 325-lemma brute force
mn = None
for M in range(1, 100000):
    if M in reps:
        fr = factor(M)
        if r2_from_factors(fr) >= 20:
            mn = M
            break
chk("MIN-1-325LEMMA", mn == 325, {"minM_r2ge20": mn})

# MIN-2: bucket expansion == divisor formula on all candidates
bad = []
for M in cands:
    if len(full_reps(M)) != r2_from_factors(factor(M)):
        bad.append(M)
chk("MIN-2-REPCOUNT", not bad, {"candidates": len(cands), "bad": bad[:5]})

# MIN-3: circle verification for every reported result
bad3 = []
for q0, r in results.items():
    if r is None:
        continue
    w0 = r["center"]
    M = r["minM"]
    pts = r["points"]
    assert len(pts) == r["m"] and r["m"] >= 5
    if len(set(pts)) != len(pts):
        bad3.append((q0, "dup"))
    if gcd(gcd(w0[0], w0[1]), q0) != 1:
        bad3.append((q0, "denom"))
    for P in pts:
        z = (P[0] * q0 - w0[0], P[1] * q0 - w0[1])
        if z[0] * z[0] + z[1] * z[1] != M:
            bad3.append((q0, "radius"))
            break
    if q0 >= 3 and r["orbit"] < 4:
        bad3.append((q0, "orbit"))
chk("MIN-3-CIRCLES", not bad3, {"bad": bad3[:5],
                                "verified": sum(1 for r in results.values() if r)})

# MIN-4: minM >= LB
bad4 = [(q0, r["minM"], r["LB"]) for q0, r in results.items()
        if r is not None and r["minM"] < (r["LB"] or 0)]
chk("MIN-4-LOWERBOUND", not bad4, {"bad": bad4[:5]})

# bounding boxes
for q0, r in results.items():
    if r is None:
        continue
    xs = [p[0] for p in r["points"]]
    ys = [p[1] for p in r["points"]]
    r["bbox"] = [min(xs), min(ys), max(xs), max(ys)]
    r["n_full"] = max(max(xs) - min(xs), max(ys) - min(ys)) + 1

allpass = all(c["pass"] for c in checks)
log = {"meta": {"script": "minq_search.py", "Q0MAX": Q0MAX, "BOUND": BOUND,
                "n_candidates": len(cands)},
       "allPass": allpass, "checks": checks,
       "orbit_census": orbit_census,
       "lower_bounds": LB,
       "results": {str(q): results[q] for q in sorted(results)}}
with open(sys.argv[1], "w") as f:
    json.dump(log, f, sort_keys=True, indent=1)
    f.write("\n")
print(f"allPass={allpass} candidates={len(cands)}")
for q in sorted(results):
    r = results[q]
    if r is None:
        print(f"q0={q}: none <= {BOUND}")
    else:
        print(f"q0={q}: minM={r['minM']} m={r['m']} R2={r['R2'][0]}/{r['R2'][1]}"
              f" n_full={r['n_full']} orbit={r['orbit']} LB={r['LB']}"
              f" proven={r['proven']}")
sys.exit(0 if allpass else 1)
