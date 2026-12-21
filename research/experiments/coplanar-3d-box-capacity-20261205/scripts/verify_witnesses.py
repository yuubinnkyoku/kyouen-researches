#!/usr/bin/env python3
"""verify_witnesses.py -- independent geometric verification of safe witnesses.

Game (3D box coplanar-4): stones on {0..a-1} x {0..b-1} x {0..c-1}; a placement is
safe iff no 4 stones lie on a common plane (det=0), which for >=4 stones is
equivalent to: no 3 collinear AND no 4 coplanar.

This script checks each witness directly with exact integer arithmetic
(Leibniz 4x4 determinant): (1) points in box and distinct,
(2) no collinear triple, (3) no coplanar quadruple.
It shares no code with the JS searchers (independent implementation).

Usage: python3 verify_witnesses.py [out.json]
"""
import json
import sys

WITNESSES = {
    "(3,4,4) T=9": {
        "box": [3, 4, 4],
        "points": [(0,0,0),(0,0,1),(0,1,2),(1,1,0),(1,2,3),(1,3,1),(2,0,3),(2,1,3),(2,3,1)],
    },
    "(4,4,4) T=10 rep (z-pattern 3,3,3,1)": {
        "box": [4, 4, 4],
        "points": [(0,0,0),(1,0,0),(3,3,0),(3,1,1),(0,2,1),(3,3,1),(2,0,2),(0,1,2),(1,3,2),(2,1,3)],
    },
    "(4,4,4) T=10 w2 (z-pattern 3,3,1,3)": {
        "box": [4, 4, 4],
        "points": [(0,0,0),(1,0,0),(2,2,0),(3,1,1),(0,2,1),(2,3,1),(0,1,2),(3,0,3),(3,1,3),(1,2,3)],
    },
    "(4,4,4) T=10 w3 (z-pattern 3,3,2,2)": {
        "box": [4, 4, 4],
        "points": [(0,0,0),(1,0,0),(3,1,0),(3,0,1),(0,2,1),(1,3,1),(3,1,2),(2,3,2),(2,1,3),(1,2,3)],
    },
    "(4,4,4) T=10 w4 (z-pattern 3,2,3,2)": {
        "box": [4, 4, 4],
        "points": [(0,0,0),(2,0,0),(3,1,0),(0,2,1),(2,3,1),(3,0,2),(0,1,2),(1,3,2),(1,1,3),(1,3,3)],
    },
    "(3,4,4) T=9 w2 (capZ11 p2313)": {
        "box": [3, 4, 4],
        "points": [(0,0,0),(2,0,0),(0,1,1),(2,2,1),(1,3,1),(1,3,2),(1,0,3),(2,1,3),(0,2,3)],
    },
    "(4,4,5) T=11": {
        "box": [4, 4, 5],
        "points": [(0,0,1),(0,1,2),(0,2,0),(1,0,3),(1,2,4),(1,3,4),(2,1,3),(2,3,0),(3,1,0),(3,2,4),(3,3,3)],
    },
    "(3,3,5) T=9": {
        "box": [3, 3, 5],
        "points": [(0,0,1),(0,1,0),(0,2,0),(1,0,1),(1,1,2),(1,2,4),(2,0,0),(2,1,3),(2,2,1)],
    },
    "(4,4,6) T=12": {
        "box": [4, 4, 6],
        "points": [(0,0,4),(0,1,0),(0,2,0),(1,2,5),(1,3,2),(1,3,4),(2,0,1),(2,1,5),(2,3,2),(3,0,0),(3,1,1),(3,2,4)],
    },
    "(4,4,6) T=12 w2 (capZ11 p322032)": {
        "box": [4, 4, 6],
        "points": [(0,0,0),(3,1,0),(3,2,0),(1,0,1),(0,1,1),(1,3,2),(2,3,2),(3,0,4),(0,2,4),(2,3,4),(1,1,5),(2,2,5)],
    },
    "(4,5,5) T=12": {
        "box": [4, 5, 5],
        "points": [(0,0,4),(0,1,0),(0,1,2),(1,1,1),(1,3,0),(1,4,3),(2,0,4),(2,2,1),(2,4,1),(3,0,0),(3,2,3),(3,4,4)],
    },
    "(4,5,6) T=12": {
        "box": [4, 5, 6],
        "points": [(0,0,0),(0,0,1),(0,1,0),(1,0,4),(1,3,5),(1,4,3),(2,1,3),(2,3,0),(2,4,2),(3,1,4),(3,2,1),(3,3,5)],
    },
    "(3,5,5) T=9 (capCubeG)": {
        "box": [3, 5, 5],
        "points": [(0,0,0),(0,0,1),(0,1,0),(1,0,0),(1,1,3),(1,3,4),(2,1,4),(2,3,1),(2,4,2)],
    },
    "(2,2,2) T=5": {
        "box": [2, 2, 2],
        "points": [(0,0,0),(0,0,1),(0,1,0),(1,0,0),(1,1,1)],
    },
}


def det3(u, v, w):
    return (u[0]*(v[1]*w[2]-v[2]*w[1])
            - u[1]*(v[0]*w[2]-v[2]*w[0])
            + u[2]*(v[0]*w[1]-v[1]*w[0]))


def verify(name, box, pts):
    a, b, c = box
    errs = []
    if len(set(pts)) != len(pts):
        errs.append("duplicate point")
    for p in pts:
        if not (0 <= p[0] < a and 0 <= p[1] < b and 0 <= p[2] < c):
            errs.append(f"point {p} outside box")
    n = len(pts)
    coll = 0
    copl = 0
    for i in range(n):
        for j in range(i+1, n):
            u = tuple(pts[j][k]-pts[i][k] for k in range(3))
            for k in range(j+1, n):
                v = tuple(pts[k][k2]-pts[i][k2] for k2 in range(3))
                w3 = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
                if w3 == (0, 0, 0):
                    coll += 1
                    errs.append(f"collinear triple {pts[i]},{pts[j]},{pts[k]}")
                    continue
                for l in range(k+1, n):
                    t = tuple(pts[l][k2]-pts[i][k2] for k2 in range(3))
                    if (w3[0]*t[0] + w3[1]*t[1] + w3[2]*t[2]) == 0:
                        copl += 1
                        errs.append(f"coplanar quad {pts[i]},{pts[j]},{pts[k]},{pts[l]}")
    ok = not errs
    return {"name": name, "box": box, "size": n, "safe": ok,
            "collinear_triples": coll, "coplanar_quads": copl,
            "errors": errs}


def main():
    results = []
    for name, spec in WITNESSES.items():
        r = verify(name, spec["box"], spec["points"])
        r["points"] = spec["points"]
        results.append(r)
        print(f"{'PASS' if r['safe'] else 'FAIL'}  {name}  size={r['size']}")
    out = {"witnesses": results,
           "all_safe": all(r["safe"] for r in results)}
    path = sys.argv[1] if len(sys.argv) > 1 else "verify_witnesses.out.json"
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print("all_safe:", out["all_safe"], "->", path)


if __name__ == "__main__":
    main()

