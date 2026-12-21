"""Independent point-level re-verification of the claim-5 witnesses.

The aggregate system is checked through the 16x16 matrix N in verify_w37.py.  Here the
same witnesses are re-checked on the raw geometry: for every one of the 400 isotropic
lines L and every witness c one computes

    sum_{P in L} c[orbit(P)] / 25      (exact rational arithmetic)

which must equal m.  This bypasses N completely (it only uses the line/point incidence
and the 16 point orbits).
"""

import json
import os
import sys
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import gf7 as g
import singer as S
import w37geom as G

OUTDIR = os.path.abspath(os.path.join(HERE, "..", "output"))


def orbits_of(perm, n):
    seen = [False] * n
    out = []
    for i in range(n):
        if seen[i]:
            continue
        o = []
        j = i
        while not seen[j]:
            seen[j] = True
            o.append(j)
            j = perm[j]
        out.append(o)
    return out


def main():
    data = json.load(open(os.path.join(OUTDIR, "verify.json")))
    geo = G.build_geometry()
    pts, idx, lines = geo["points"], geo["index"], geo["lines"]
    X = S.build_singer()["X"]
    perm = [idx[G.normalise(g.matvec(X, p))] for p in pts]
    po = orbits_of(perm, len(pts))
    assert len(po) == 16 and all(len(o) == 25 for o in po)
    pt2orb = [0] * len(pts)
    for j, o in enumerate(po):
        for p in o:
            pt2orb[p] = j

    out = {"method": "sum_{P in L} c[orbit(P)]/25 over all 400 lines, exact Fractions "
                     "(no use of the orbit-level matrix N)",
           "m": {}}
    for m in range(9):
        rec = data["claim5"]["m_values"][str(m)]
        c = rec.get("c")
        if c is None:
            out["m"][str(m)] = {"c": None, "note": "no witness (infeasible)"}
            continue
        vals = set()
        for L in lines:
            s = Fraction(0)
            for p in L:
                s += Fraction(c[pt2orb[p]], 25)
            vals.add(s)
        out["m"][str(m)] = {
            "c": c,
            "sum_c": int(sum(c)),
            "per_line_fractional_counts": [str(v) for v in sorted(vals)],
            "uniform_and_equal_to_m": vals == {Fraction(m)},
            "bounds_ok": all(0 <= x <= 25 for x in c),
        }
    out["all_ok"] = all(v.get("uniform_and_equal_to_m", False) for v in out["m"].values())
    with open(os.path.join(OUTDIR, "witness_pointlevel.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
