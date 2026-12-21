#!/usr/bin/env python3
# wcheck27.py — triple verification for b=9 witnesses (round26).
# 1. catalog-free Fraction safety (witness_check.py pipeline, all 4-subsets)
# 2. catalog cross-check (witness contains 0 catalog forbidden quads)
# 3. structure check (row sizes <= 3, Sum2 distinct, max <= 2m-3)
# Usage: python3 wcheck27.py <witness.json> [<witness.json> ...]  -> wcheck JSON to stdout
import json, sys
from fractions import Fraction
from itertools import combinations

def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
          - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
          + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))

def quad_forbidden(p):
    # exact copy of witness_check.py's implementation (published verifier):
    # rank(u) <= 1 => collinear; rank 3 => safe; rank 2 => concyclic iff all
    # 3x3 minors of the equation-profile matrix [x-col y-col z-col | s] vanish.
    p1, p2, p3, p4 = p
    u = [[Fraction(bb - aa) for aa, bb in zip(p1, q)] for q in (p2, p3, p4)]
    s = [Fraction(sum(x*x for x in q) - sum(x*x for x in p1)) for q in (p2, p3, p4)]
    def cross_zero(a, b):
        c = [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
        return all(v == 0 for v in c)
    nz = [x for x in u if any(v != 0 for v in x)]
    if not nz:
        return True
    if all(cross_zero(nz[0], x) for x in u):
        return True
    cols = [[u[0][k], u[1][k], u[2][k]] for k in range(3)] + [s]
    for drop in range(4):
        m = [[cols[c][r] for c in range(4) if c != drop] for r in range(3)]
        if det3(m) != 0:
            return False
    return True

def main():
    out = {"round": "round27 b=7 re-hunt + b=7 m=14..17 sweep + (2,6,10) (2026-12-08)", 
           "method": "catalog cross-check + structure on top of catalog-free Fraction checks (all 4-subsets)",
           "fraction_checks": {}, "checks": []}
    for path in sys.argv[1:]:
        doc = json.load(open(path))
        a, b, m = doc["box"]
        pts = []
        for p in sorted(doc["witness"]):
            x = p % 2; t = (p - x)//2; y = t % b; z = (t - y)//b
            pts.append((x, y, z))
        n = len(pts)
        assert n == len(set(pts)), "duplicate points in " + path
        bad = 0
        for quad in combinations(pts, 4):
            if quad_forbidden(quad): bad += 1
        out["fraction_checks"][path.split("/")[-1]] = {"quads_checked": len(list(combinations(range(n), 4))), "forbidden": bad, "safe": bad == 0}
        # catalog cross-check
        cat = json.load(open(f"cat_2_{b}_{m}.json"))
        wset = set(doc["witness"])
        contained = sum(1 for q in cat["quads"] if all(p in wset for p in q))
        # structure
        rows = {}
        for p in doc["witness"]:
            x = p % 2; t = (p - x)//2; y = t % b; z = (t - y)//b
            rows.setdefault((x, y), []).append(z)
        sizes = sorted((len(v) for v in rows.values()), reverse=True)
        sums = []
        for zs in rows.values():
            zs = sorted(zs)
            for i in range(len(zs)):
                for j in range(i+1, len(zs)):
                    sums.append(zs[i]+zs[j])
        ok_struct = (max(sizes) <= 3 if sizes else True) and len(sums) == len(set(sums)) and (max(sums) <= 2*m-3 if sums else True)
        out["checks"].append({
            "file": path.split("/")[-1], "size": n, "catalog_quads": len(cat["quads"]),
            "contained": contained, "row_sizes": ",".join(str(s) for s in sizes),
            "sum2": len(sums), "distinct": len(set(sums)), "max": max(sums) if sums else 0,
            "bound": 2*m-3, "verdict": "PASS" if (bad == 0 and contained == 0 and ok_struct) else "FAIL"})
    print(json.dumps(out, indent=1))

main()
