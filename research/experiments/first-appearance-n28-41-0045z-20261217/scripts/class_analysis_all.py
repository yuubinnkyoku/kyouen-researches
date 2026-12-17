#!/usr/bin/env python3
"""Class analysis for the refined board-fit law.

For each q0 with minM = minq(q0) (K2544 complete table), enumerate all
representations z of minM (brute force), group into residue classes mod q0,
keep primitive classes (gcd(rho,q0)=1) with >=5 points, and compute:
  - nfull(class):  full-class bbox span (all class points) -> board size
  - ncut5(class):  minimal board size holding >=5 of the class points
                   (min over 5-subsets of max span)
Then:
  nfull*(q0) = min over classes nfull(class)   [K2547 audit invariant]
  ncut5*(q0) = min over classes ncut5(class)   [new invariant of this kit]
Output JSON: per q0 rows with classes, nfull_star, ncut5_star, and the
comparison against the observed first(q0) values (enumeration, this kit +
published censuses n<=27).
"""
import json, sys
from math import isqrt
from itertools import combinations

# minM from the K2544 complete table (nfull-audit.json, fetched from repo)
MINM = {
    3: 325, 4: 325, 5: 2873, 6: 650, 7: 4225, 8: 4225, 9: 27625, 10: 5746,
    11: 27625, 12: 71825, 13: 61625, 14: 8450, 16: 69745, 17: 105625,
    18: 55250, 19: 160225, 22: 55250, 26: 123250, 34: 211250, 38: 320450,
    46: 772850, 62: 2101250,
}
# observed first(q0): published censuses n<=27 (K2546/K2547) + this kit n=28..41
FIRST = {
    3: 12, 4: 9, 5: 22, 6: 9, 7: 19, 8: 17, 10: 15, 14: 13,
    18: 25, 22: 22, 26: 26, 34: 25, 38: 28,
    11: 28, 16: 33, 9: 34, 13: 34, 46: 36, 19: 38, 17: 39, 12: 41, 62: 41,
}
# K2547 audit nfull_star (for cross-check of this independent reimplementation)
NFULL_STAR = {
    3: 13, 4: 10, 5: 22, 6: 9, 7: 19, 8: 17, 9: 35, 10: 16, 11: 30, 12: 41,
    13: 34, 14: 13, 16: 34, 17: 39, 18: 25, 19: 38, 22: 22, 26: 26,
    34: 25, 38: 28, 46: 37, 62: 41,
}


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def reps(M):
    r = isqrt(M)
    out = []
    for x in range(-r, r + 1):
        y2 = M - x * x
        if y2 < 0:
            continue
        y = isqrt(y2)
        if y * y == y2:
            out.append((x, y))
            if y != 0:
                out.append((x, -y))
    return sorted(set(out))


def class_rows(q0, M):
    allz = reps(M)
    classes = {}
    for z in allz:
        r = (z[0] % q0, z[1] % q0)
        classes.setdefault(r, []).append(z)
    rows = []
    for r in sorted(classes):
        if gcd(gcd(r[0], r[1]), q0) != 1:
            continue  # non-primitive -> smaller reduced denominator
        zs = classes[r]
        if len(zs) < 5:
            continue
        w0 = ((-r[0]) % q0, (-r[1]) % q0)
        pts = [((z[0] + w0[0]) // q0, (z[1] + w0[1]) // q0) for z in zs]
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        spanx = max(xs) - min(xs) + 1; spany = max(ys) - min(ys) + 1
        nfull = max(spanx, spany)
        ncut5 = 10 ** 9
        for T in combinations(range(len(pts)), 5):
            tx = [pts[i][0] for i in T]; ty = [pts[i][1] for i in T]
            s = max(max(tx) - min(tx), max(ty) - min(ty)) + 1
            if s < ncut5:
                ncut5 = s
        rows.append({"rho": list(r), "size": len(zs), "nfull": nfull,
                     "span": [spanx, spany], "ncut5": ncut5, "points": pts})
    return rows, len(allz)


def main():
    out = {"rows": {}, "law": []}
    for q0 in sorted(MINM):
        M = MINM[q0]
        rows, nreps = class_rows(q0, M)
        nfull_star = min((r["nfull"] for r in rows), default=None)
        ncut5_star = min((r["ncut5"] for r in rows), default=None)
        sizes = sorted(r["size"] for r in rows)
        ok_audit = nfull_star == NFULL_STAR[q0]
        first = FIRST.get(q0)
        entry = {
            "q0": q0, "minM": M, "r2": nreps, "n_classes": len(rows),
            "sizes": sizes, "nfull_star": nfull_star, "ncut5_star": ncut5_star,
            "nfull_star_matches_audit": ok_audit,
            "first_observed": first,
            "first_eq_ncut5star": (first == ncut5_star) if first else None,
            "first_eq_nfullstar_window": (first in (nfull_star, nfull_star - 1)) if first else None,
            "classes": rows,
        }
        out["rows"][q0] = entry
        print(f"q0={q0:3d} minM={M:9d} classes={len(rows):3d} sizes={sizes} "
              f"nfull*={nfull_star} (audit {'OK' if ok_audit else 'MISMATCH'}) "
              f"ncut5*={ncut5_star} first={first} "
              f"law_old={'OK' if (first in (nfull_star, nfull_star-1)) else 'VIOLATED'} "
              f"law_new={'OK' if first == ncut5_star else 'MISMATCH'}")
    viol = [q0 for q0 in sorted(MINM) if FIRST.get(q0) and not out["rows"][q0]["first_eq_nfullstar_window"]]
    newok = [q0 for q0 in sorted(MINM) if FIRST.get(q0) and out["rows"][q0]["first_eq_ncut5star"]]
    print(f"\nold window law: {len(MINM) - len([q for q in MINM if FIRST.get(q0)])} undefined; "
          f"violations: {viol}")
    print(f"new law first==ncut5*: {len(newok)}/{len([q for q in MINM if FIRST.get(q0)])} OK")
    json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else "class-analysis.json", "w"), indent=1)


if __name__ == "__main__":
    main()
