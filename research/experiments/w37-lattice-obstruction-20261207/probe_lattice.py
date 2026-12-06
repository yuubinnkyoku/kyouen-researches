"""First probe: is m*1 in the image of the point-line incidence matrix?

For a point set S of W(3,7) put v = 1_S in {0,1}^400.  Then

    S is an m-ovoid  <=>  (N^T v)(L) = sum_{x in L} v(x) = m   for every one of
                          the 400 isotropic lines L,

where N is the 400x400 point-line incidence matrix (N[x][L] = 1 iff x in L).
So "an m-ovoid exists" implies the linear system

    N^T u = m * 1          (P_m)

has a solution in {0,1}^400, hence in Z^400, hence modulo every prime power.
The point of this probe is that the converse fails but the implication is
enough: if (P_m) has no solution modulo some prime power, then W(3,7) has no
m-ovoid.  The same system with N transposed,

    N t = m * 1            (L_m)

is the *line* side, i.e. a set of m-cover lines, i.e. by the W(3,q)/Q(4,q)
duality an m-ovoid of Q(4,7).  So the two sides are different linear systems
and a failure on one side only is a genuine point/line asymmetry.

Calibration (K1739): (L_3) has 140 solutions in {0,1}^400, so (L_3) must be
solvable modulo every prime power.  (P_2) and (P_4) likewise (K1653/K1750).
Anything that fails one of those is a bug in this script, not a theorem.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SIB = os.path.normpath(os.path.join(HERE, "..", "w37-line-side-factor-dictionary-20261205"))
sys.path.insert(0, SIB)

from geom import Geometry  # noqa: E402

Q = 7
NPT = 400
NLN = 400


def build():
    """Return (line_rows, point_rows) as 400-entry lists of bitmasks.

    line_rows[L]  = mask of points on line L      (equations of (P_m))
    point_rows[x] = mask of lines through point x (equations of (L_m))
    """
    geo = Geometry()
    pts, lns = geo.points, geo.lines
    assert len(pts) == NPT and len(lns) == NLN, (len(pts), len(lns))
    line_rows = [0] * NLN
    point_rows = [0] * NPT
    for lid, L in enumerate(lns):
        assert len(L) == Q + 1, len(L)
        m = 0
        for x in L:
            m |= 1 << x
            point_rows[x] |= 1 << lid
        line_rows[lid] = m
    # sanity: every point on q+1 = 8 lines, every line 8 points
    assert all(bin(r).count("1") == Q + 1 for r in line_rows)
    assert all(bin(r).count("1") == Q + 1 for r in point_rows)
    return line_rows, point_rows


def solve_mod2(rows, nvars):
    """Gaussian elimination over F_2 with certificate tracking.

    rows: list of (mask, rhs).  Returns dict with rank, consistency and, when
    inconsistent, a combination mask over the *equations* that yields 0 = 1.
    """
    piv = {}          # pivot column -> (mask, rhs, combo)
    rank = 0
    for i, (mask, rhs) in enumerate(rows):
        combo = 1 << i
        while mask:
            p = mask.bit_length() - 1
            if p in piv:
                pm, pr, pc = piv[p]
                mask ^= pm
                rhs ^= pr
                combo ^= pc
            else:
                piv[p] = (mask, rhs, combo)
                rank += 1
                break
        else:
            if rhs:
                return {"consistent": False, "rank": rank,
                        "certificate_mask": combo,
                        "certificate_weight": bin(combo).count("1")}
    return {"consistent": True, "rank": rank, "certificate_mask": None,
            "certificate_weight": None}


def main():
    line_rows, point_rows = build()
    out = {"n_points": NPT, "n_lines": NLN, "systems": {}}

    for label, rows, side in (("P", line_rows, "points-as-unknowns"),
                              ("L", point_rows, "lines-as-unknowns")):
        for m in range(0, 9):
            r = solve_mod2([(mask, m & 1) for mask in rows], 400)
            out["systems"]["%s_m%d" % (label, m)] = {
                "side": side, "m": m, "modulus": 2,
                "solvable": r["consistent"], "rank": r["rank"],
                "certificate_weight": r["certificate_weight"],
            }
            print("%s_m%d  rhs=%d  solvable=%s rank=%d cert_wt=%s" % (
                label, m, m & 1, r["consistent"], r["rank"],
                r["certificate_weight"]))

    # certificate detail for any failure with odd m
    for label, rows in (("P", line_rows), ("L", point_rows)):
        for m in (1, 3, 5, 7):
            r = solve_mod2([(mask, 1) for mask in rows], 400)
            if not r["consistent"]:
                cm = r["certificate_mask"]
                idx = [i for i in range(400) if cm >> i & 1]
                out["systems"]["%s_m%d" % (label, m)]["certificate_indices"] = idx
                print("  certificate for %s_m%d: %d equations %s" % (
                    label, m, len(idx), idx[:20]))

    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "probe_mod2.json"), "w",
              newline="\n") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    print("wrote output/probe_mod2.json")


if __name__ == "__main__":
    main()
