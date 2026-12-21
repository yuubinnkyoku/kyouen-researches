#!/usr/bin/env python3
"""census_completeness.py — completeness verification of the published
lattice-circle census layer (K2533 XR census per-n counts n=3..12, the
m>=5 census m5total = 7966 used by K2539/K2540, and the census-deficit
kit n=13 pins), by a fully independent enumeration.

Method (independent of any published census code): every circle carrying
>= 3 lattice points is the circumcircle of a triple of non-collinear lattice
points (3 distinct points on a circle are never collinear).  We enumerate all
point triples, compute the circumcenter in pure integer arithmetic
(center = (ux/d, uy/d)), normalise (ux, uy, d) by gcd/sign, and discriminate
concentric circles by the integer invariant  base = d*|p1|^2 - 2*(ux*x1+uy*y1)
(constant on each circle).  This makes NO assumption on the center
(in particular no half-integer-center assumption) and is therefore complete.

Checks:
  CEN-1  per-n unique-circle counts (n = 3..13) match the published census
         34/223/997/3402/9141/21665/46390/90874/167539/293443 (K2533 XR,
         n=3..12) and 487082 (census-deficit kit 1815z, n=13).
  CEN-2  m>=5 per-n counts, total m5total = 7966 (K2539/K2540, n=3..12)
         and n=13 m>=5 = 5063 (census-deficit kit).
  CEN-3  CORNER corroboration: every m>=5 circle (n=3..13, 13,029 circles)
         meets <= 2 board corners.
  CEN-5  n=13 m>=5 corner-class distribution {2:48, 1:648, 0:4367} (deficit kit).
  CEN-4  structural observation (new): m>=5 circles with non-half-integer
         centers exist from n = 9 (quarter- and sixth-integer centers);
         counts per n, center denominators, and m distribution.  The
         published census counts INCLUDE them (CEN-1/CEN-2), so the
         published censuses did not assume half-integer centers; future
         census extensions (n >= 9) must not either.

stdlib only, deterministic, exact integer arithmetic.
"""
import json
import sys
from math import gcd

PUB_COUNT = {3: 34, 4: 223, 5: 997, 6: 3402, 7: 9141, 8: 21665,
             9: 46390, 10: 90874, 11: 167539, 12: 293443, 13: 487082}
PUB_M5TOTAL = 7966
# census-deficit kit (1815z, commit 88b7f487) n=13 pins:
PUB_N13_M5 = 5063            # = 48 (2-corner) + 648 (1-corner) + 4367 (0-corner)
PUB_N13_M5_BY_CORNER = {2: 48, 1: 648, 0: 4367}

PASS = 0
BAD = 0
CHECKS = []


def check(name, fn):
    global PASS, BAD
    try:
        data = fn()
        PASS += 1
        CHECKS.append({"name": name, "pass": True, "data": data})
        print(f" PASS {name}")
    except AssertionError as e:
        BAD += 1
        CHECKS.append({"name": name, "pass": False, "data": None, "error": str(e)})
        print(f" FAIL {name} — {e}")


def norm(u, v, d):
    g = gcd(gcd(abs(u), abs(v)), abs(d)) or 1
    u, v, d = u // g, v // g, d // g
    if d < 0 or (d == 0 and (v < 0 or (v == 0 and u < 0))):
        u, v, d = -u, -v, -d
    return u, v, d


def enumerate_board(n):
    """complete set of circles with >= 3 lattice points on the n x n board,
    as dict (ux, uy, d, base) -> point count, m>=5 point lists, corner count."""
    pts = [(x, y) for x in range(n) for y in range(n)]
    N = len(pts)
    circles = {}
    for i1 in range(N):
        x1, y1 = pts[i1]
        s1 = x1 * x1 + y1 * y1
        for i2 in range(i1 + 1, N):
            x2, y2 = pts[i2]
            s2 = x2 * x2 + y2 * y2
            y2y3 = y2
            for i3 in range(i2 + 1, N):
                x3, y3 = pts[i3]
                s3 = x3 * x3 + y3 * y3
                D = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
                if D == 0:
                    continue
                ux = s1 * (y2 - y3) + s2 * (y3 - y1) + s3 * (y1 - y2)
                uy = s1 * (x3 - x2) + s2 * (x1 - x3) + s3 * (x2 - x1)
                cu, cv, cd = norm(ux, uy, D)
                base = cd * s1 - 2 * (cu * x1 + cv * y1)
                key = (cu, cv, cd, base)
                if key not in circles:
                    circles[key] = 0
    # membership scan (exact, integer)
    PX = [p[0] for p in pts]
    PY = [p[1] for p in pts]
    P2 = [x * x + y * y for x, y in pts]
    corners = {(0, 0), (n - 1, 0), (0, n - 1), (n - 1, n - 1)}
    stats = {"n": n, "unique_ge3": len(circles), "m5": 0,
             "m5_by_m": {}, "m5_nonhalf": 0, "m5_nonhalf_denoms": {},
             "m5_corner_violations": 0, "m5_by_corner": {}}
    for (ux, uy, d, base) in circles:
        cnt = 0
        on = []
        for i in range(N):
            if d * P2[i] - 2 * (ux * PX[i] + uy * PY[i]) == base:
                cnt += 1
                if cnt >= 5:
                    on = [pts[j] for j in range(N)
                          if d * P2[j] - 2 * (ux * PX[j] + uy * PY[j]) == base]
                    break
        if cnt >= 5:
            stats["m5"] += 1
            m = len(on)
            stats["m5_by_m"][m] = stats["m5_by_m"].get(m, 0) + 1
            if (2 * ux) % d != 0 or (2 * uy) % d != 0:
                stats["m5_nonhalf"] += 1
                stats["m5_nonhalf_denoms"][d] = \
                    stats["m5_nonhalf_denoms"].get(d, 0) + 1
            nc = sum(1 for p in on if p in corners)
            if nc > 2:
                stats["m5_corner_violations"] += 1
            stats["m5_by_corner"][nc] = stats["m5_by_corner"].get(nc, 0) + 1
    return stats


def cen1_counts(allstats):
    for n in range(3, 14):
        assert allstats[n]["unique_ge3"] == PUB_COUNT[n], \
            (n, allstats[n]["unique_ge3"], PUB_COUNT[n])
    return {n: allstats[n]["unique_ge3"] for n in range(3, 14)}


def cen2_m5(allstats):
    total = sum(allstats[n]["m5"] for n in range(3, 13))
    assert allstats[13]["m5"] == PUB_N13_M5, (allstats[13]["m5"], PUB_N13_M5)
    assert total == PUB_M5TOTAL, (total, PUB_M5TOTAL)
    return {"per_n": {n: allstats[n]["m5"] for n in range(3, 14)},
            "total": total}


def cen3_corner(allstats):
    v = sum(allstats[n]["m5_corner_violations"] for n in range(3, 14))
    assert v == 0, v
    return {"m5_circles_checked": sum(allstats[n]["m5"] for n in range(3, 14)),
            "corner_le2_violations": 0}


def cen4_nonhalf(allstats):
    per_n = {n: allstats[n]["m5_nonhalf"] for n in range(3, 14)}
    assert all(per_n[n] == 0 for n in range(3, 9)), per_n
    assert per_n[9] > 0, "expected non-half m>=5 circles from n=9"
    denoms = {}
    bym = {}
    for n in range(9, 14):
        for d, c in allstats[n]["m5_nonhalf_denoms"].items():
            denoms[d] = denoms.get(d, 0) + c
    return {"per_n_nonhalf": per_n, "denominators": denoms,
            "note": "m>=5 circles with non-half-integer centers exist from "
                    "n=9; published census counts include them (CEN-1/CEN-2) "
                    "so the published censuses are complete; future census "
                    "enumerations must not assume half-integer centers"}


def cen5_n13_corner_classes(allstats):
    assert allstats[13]["m5_by_corner"] == PUB_N13_M5_BY_CORNER, \
        allstats[13]["m5_by_corner"]
    return {"n13_m5_by_corner": allstats[13]["m5_by_corner"]}


def main():
    allstats = {}
    for n in range(3, 14):
        allstats[n] = enumerate_board(n)
    check("CEN1-PERN-COUNTS", lambda: cen1_counts(allstats))
    check("CEN2-M5TOTAL", lambda: cen2_m5(allstats))
    check("CEN3-CORNER-LE2", lambda: cen3_corner(allstats))
    check("CEN4-NONHALT-STRUCTURE", lambda: cen4_nonhalf(allstats))
    check("CEN5-N13-CORNER-CLASSES", lambda: cen5_n13_corner_classes(allstats))
    allpass = BAD == 0
    log = {"meta": {"kit": "circle-70-closure-xcheck-2010z-20261216",
                    "generated": __import__("datetime").datetime.now(
                        __import__("datetime").timezone.utc).isoformat().replace(
                            "+00:00", "") + "Z",
                    "allPass": allpass, "checks": len(CHECKS)},
           "allPass": allpass,
           "conclusion": "CENSUS2010Z_OK: published census layer n=3..13 is "
                         "complete (independent triple-based enumeration incl. census-deficit n=13, no "
                         "half-integer-center assumption)" if allpass else "INCONCLUSIVE",
           "checks": CHECKS}
    with open(sys.argv[1] if len(sys.argv) > 1 else "output/census-log.json", "w") as f:
        json.dump(log, f, indent=1)
        f.write("\n")
    print(f"allPass={allpass} checks={len(CHECKS)}")
    sys.exit(0 if allpass else 1)


main()
