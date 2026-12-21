"""Independent verification of the q=7 two-ovoids from the exact-attack lane.

Reads ONLY the coordinates out of the lane's `w37_m2_singer*.json`, then rebuilds
everything here with my own GF(7): the 400 projective points of PG(3,7), the 400
totally isotropic lines for the lane's form

    B(x,y) = x0*y2 - x2*y0 + x1*y3 - x3*y1 ,

and the incidence.  A 2-ovoid is a set of 100 points meeting every line in
exactly 2.  This is the *point* side at q=7, which is the side where the answer
is known; the line side at m=2 is the published hole.
"""

import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
SRC = os.path.join(HERE, "..", "q91-independent-attack-20261205", "output")
Q = 7


def normalise(v):
    for x in v:
        if x % Q:
            inv = pow(x % Q, Q - 2, Q)
            return tuple((c * inv) % Q for c in v)
    return None


def dot(x, y):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % Q


def main():
    pts = []
    for a in range(Q):
        for b in range(Q):
            for c in range(Q):
                for d in range(Q):
                    p = normalise((a, b, c, d))
                    if p is not None and p not in pts:
                        pts.append(p)
    assert len(pts) == 400, len(pts)
    pset = set(pts)

    lines = set()
    for i, u in enumerate(pts):
        for v in pts[i + 1:]:
            if dot(u, v) != 0:
                continue
            span = set()
            for lam in range(Q):
                w = normalise(tuple((u[k] + lam * v[k]) % Q for k in range(4)))
                if w is not None:
                    span.add(w)
            span.add(normalise(v))
            if len(span) == Q + 1:
                lines.add(frozenset(span))
    assert len(lines) == 400, len(lines)
    for L in lines:
        for p in L:
            assert dot(p, p) == 0
    lines = list(lines)

    results = []
    for path in sorted(glob.glob(os.path.join(SRC, "w37_m2_singer*.json"))):
        d = json.load(open(path, encoding="utf-8"))
        coords = list(d["coordinates"].values())   # dict index -> vector
        S = {normalise(tuple(int(c) % Q for c in v)) for v in coords}
        assert len(S) == len(coords), (path, "duplicate points")
        missing = S - pset
        assert not missing, (path, "not points of PG(3,7)", list(missing)[:3])
        hist = {}
        for L in lines:
            k = len(S & L)
            hist[k] = hist.get(k, 0) + 1
        results.append({
            "file": os.path.basename(path),
            "size": len(S),
            "all_isotropic": all(dot(p, p) == 0 for p in S),
            "line_intersection_histogram": {str(k): v for k, v in sorted(hist.items())},
            "is_2_ovoid": hist == {2: 400},
            "spanning_or_rank": len(S),
        })

    res = {
        "q": Q,
        "points": len(pts),
        "lines": len(lines),
        "objects_checked": len(results),
        "all_are_2_ovoids": all(r["is_2_ovoid"] for r in results),
        "details": results,
    }
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "verify_two_ovoids.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "details"}, indent=1))
    for r in results:
        print(r["file"], r["size"], r["line_intersection_histogram"], r["is_2_ovoid"])
    return 0 if res["all_are_2_ovoids"] else 1


if __name__ == "__main__":
    sys.exit(main())
