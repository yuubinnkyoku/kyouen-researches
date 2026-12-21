"""Deterministic verification of every certificate stored in output/.

The certificates themselves were produced by a MILP solver, which is not a
proof.  This script is the proof step: it rebuilds the geometry, re-derives the
Singer orbits, and re-checks every stored vector in exact integer arithmetic.
Run it after any change; it is the only thing that should be trusted.
"""

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SIB = os.path.normpath(os.path.join(HERE, "..", "w37-line-side-factor-dictionary-20261205"))
QDIR = os.path.normpath(os.path.join(HERE, "..", "w37-quotient-exact-20261206"))
R43 = os.path.normpath(os.path.join(HERE, "..", "w37-movoid-boolean-algebra-20261206"))
sys.path.insert(0, SIB)
sys.path.insert(0, QDIR)
sys.path.insert(0, R43)

import boolean_algebra as BA  # noqa: E402
import quotient as Q  # noqa: E402
from dump_system import load_reps  # noqa: E402
from geom import Geometry  # noqa: E402

FAIL = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        FAIL.append(name)


def incidences(geo):
    N = np.zeros((400, 400), dtype=np.int64)     # N[x][L]
    for lid, L in enumerate(geo.lines):
        for x in L:
            N[x, lid] = 1
    return N


def singer_orbits(geo):
    mat, perm = BA.find_element(geo, [25] * 16)
    porb = BA.orbits(perm, geo.n)
    lperm = [geo._line_of_points[frozenset(perm[p] for p in L)] for L in geo.lines]
    lorb = BA.orbits(lperm, len(geo.lines))
    return porb, lorb


def main():
    geo = Geometry()
    N = incidences(geo)
    porb, lorb = singer_orbits(geo)
    check("16 point orbits of 25", len(porb) == 16 and all(len(o) == 25 for o in porb))
    check("16 line orbits of 25", len(lorb) == 16 and all(len(o) == 25 for o in lorb))

    with open(os.path.join(HERE, "output", "integral_certificates.json"), encoding="utf-8") as f:
        cert = json.load(f)

    for side, orbits in (("point_side", porb), ("line_side", lorb)):
        a = cert[side]["certificate"]["a"]
        check("%s certificate length 16" % side, len(a) == 16)
        u = np.zeros(400, dtype=np.int64)
        for i, o in enumerate(orbits):
            for p in o:
                u[p] = a[i]
        if side == "point_side":
            sums = np.array([sum(int(u[p]) for p in L) for L in geo.lines])
        else:
            sums = N @ u
        check("%s all 400 sums equal 1" % side, bool((sums == 1).all()),
              "distinct sums %s" % sorted(set(sums.tolist())))
        check("%s support is {-1,0,1}" % side,
              set(np.unique(u).tolist()) <= {-1, 0, 1}, str(sorted(set(u.tolist()))))
        check("%s sum(u) = 50" % side, int(u.sum()) == 50, str(int(u.sum())))
        # m*u solves the system for m*1 for every m: check m = 2..8 explicitly
        ok = all(bool(((N.T @ (m * u)) == m).all()) for m in range(1, 9)) if side == "point_side" \
            else all(bool(((N @ (m * u)) == m).all()) for m in range(1, 9))
        check("%s m*u solves m*1 for m=1..8" % side, ok)

    with open(os.path.join(HERE, "output", "cell_anatomy.json"), encoding="utf-8") as f:
        anat = json.load(f)
    reps = load_reps()
    for name, variants in sorted(anat["cells"].items()):
        for tag, rec in sorted(variants.items()):
            force = (tag == "forced")
            mod, _info, _ctx = Q.model_for(name, reps[name], q=7, m=3, verbose=False,
                                           force=force, side="points")
            A = np.zeros((len(mod.cons), mod.nvars), dtype=np.int64)
            c = np.zeros(len(mod.cons), dtype=np.int64)
            for i, (rhs, terms) in enumerate(mod.cons):
                c[i] = rhs
                for v, w in terms:
                    A[i, v] = w
            if rec["status"] == "boolean_only":
                x = np.array(rec["certificate"], dtype=np.int64)
                check("%s/%s integer certificate" % (name, tag),
                      x.shape[0] == A.shape[1] and bool((A @ x == c).all()),
                      "nvars %d" % A.shape[1])
            elif rec["status"] == "arithmetic":
                p = rec["witness_prime"]
                import cell_anatomy as CA  # reuse the same rank routine
                r = CA.rank_mod_p(A, p)
                ra = CA.rank_mod_p(np.column_stack([A, c]), p)
                check("%s/%s rank gap at p=%d" % (name, tag, p), ra > r,
                      "rank %d -> %d" % (r, ra))
            else:
                check("%s/%s status %s" % (name, tag, rec["status"]), False)

    print()
    if FAIL:
        print("FAILURES:", len(FAIL), FAIL)
        sys.exit(1)
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
