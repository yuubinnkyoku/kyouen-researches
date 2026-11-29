#!/usr/bin/env python3
"""Transform the hyperoval-section witness into standard AG(2,q) coordinates.

The hyperoval section S = H (conic X^2=YZ plus nucleus, cut by the external
line L_inf=(1:1:b), b = least trace-1 element) lives in the affine chart
z' := X + Y + bZ != 0. We map this chart to standard AG coordinates by the
projective linear map (collineation) with matrix rows (1,0,0),(0,1,0),(1,1,b):
   (x', y', z'') = (X, Y, X + Y + bZ),   det = b != 0.
AG points are those with z'' != 0 (i.e. PG points off L_inf), with affine
coordinates (x'/z'', y'/z'') = (X/(X+Y+bZ), Y/(X+Y+bZ)).
Output: JSON {e, q, b, Linf, points_xy, ids} with ids in the gfcap convention
i = y*Q + x, ready for `gfcap census`. Deterministic.
"""
import json, sys
sys.path.insert(0, ".")
from verify_hyperoval import GF, canon_pt

def gen(e):
    f = GF(e); q = f.q
    b = next(bb for bb in range(1, q) if f.trace(bb) == 1)
    H = [canon_pt(f, (t, f.mul(t, t), 1)) for t in range(q)]
    H.append(canon_pt(f, (0, 1, 0))); H.append(canon_pt(f, (1, 0, 0)))
    assert len(set(H)) == q + 2
    pts = []
    for (X, Y, Z) in H:
        zp = f.add(f.add(X, Y), f.mul(b, Z))
        assert zp != 0, "H point on L_inf"
        x = f.mul(X, f.inv(zp)); y = f.mul(Y, f.inv(zp))
        pts.append((x, y))
    assert len(set(pts)) == q + 2, "collision in affine chart"
    ids = sorted(y * q + x for (x, y) in pts)
    return {"e": e, "q": q, "b": b, "Linf": [1, 1, b],
            "points_xy": [list(map(int, p)) for p in sorted(pts)],
            "ids": ids}

def main():
    out = []
    for e in range(2, 8):
        out.append(gen(e))
    json.dump(out, open("out/hyperoval_section_witnesses.json", "w"), indent=1)
    for r in out:
        print("q=%d b=%d k=%d ids_head=%s" % (r["q"], r["b"], len(r["ids"]), r["ids"][:6]))
    print("GEN-OK")

if __name__ == "__main__":
    main()
