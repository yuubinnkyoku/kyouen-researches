"""Extend the census to the second Sp(4,7)-class inside each unipotent Jordan type.

A GL(4,7) similarity class can split into two Sp(4,7)-classes when the invariant
form exists but the GL-centraliser is disconnected.  For odd q every unipotent
Jordan type that occurs in Sp does split.  This script takes one explicitly given
matrix per class (from the independent subagent run, re-verified here), checks it
is symplectic of order 7, and writes the same orbit-incidence data as census.py.

Matrices are re-verified from scratch: no number from that run is trusted.
"""

import json
import os

import sp47 as S
import census as C

Q = 7
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

EXTRA = {
    "q7_211a": [[1, 0, 6, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
    "q7_211b": [[1, 0, 4, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
    "q7_22a": [[1, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 0], [0, 0, 0, 1]],
    "q7_22b": [[1, 0, 1, 0], [0, 1, 0, 3], [0, 0, 1, 0], [0, 0, 0, 1]],
    "q7_4a": [[1, 0, 0, 0], [4, 1, 0, 1], [6, 1, 1, 4], [1, 0, 0, 1]],
    "q7_4b": [[1, 0, 0, 0], [1, 1, 0, 3], [1, 3, 1, 1], [3, 0, 0, 1]],
}


def main():
    geom = C.geometry()
    J = S.Jmatrix(Q)
    recs = []
    for name, rows in EXTRA.items():
        g = tuple(tuple(x % Q for x in r) for r in rows)
        assert S.mmul(S.mmul(S.mT(g), J, Q), g, Q) == J, name
        assert S.mpow(g, 7) == S.mident(4, Q) and g != S.mident(4, Q), name
        for pt in geom["points"]:
            for pt2 in geom["points"][:20]:
                assert S.Bform(S.mvec(g, pt), S.mvec(g, pt2)) == S.Bform(pt, pt2)
        pperm, lperm = C.action(g, geom)
        po, lo = C.orbits(pperm), C.orbits(lperm)
        rows_p = C.orbit_incidence(po, geom["p_lines"], len(geom["lines"]))
        rows_l = C.orbit_incidence(lo, geom["lines"], len(geom["points"]))
        for oi, orb in enumerate(po):
            want = set()
            for x in orb:
                want |= set(geom["p_lines"][x])
            assert {l for l, v in enumerate(rows_p[oi]) if v} == want
        for oi, orb in enumerate(lo):
            need = set()
            for x in orb:
                need |= set(geom["lines"][x])
            assert {l for l, v in enumerate(rows_l[oi]) if v} == need
        C.write_orbinc(os.path.join(OUT, f"orbinc_{name}_points.txt"), rows_p, len(geom["lines"]))
        C.write_orbinc(os.path.join(OUT, f"orbinc_{name}_lines.txt"), rows_l, len(geom["points"]))
        recs.append(dict(name=name, order=7, matrix=[list(r) for r in g],
                         point_orbits=len(po), point_orbit_sizes=sorted((len(o) for o in po), reverse=True),
                         line_orbits=len(lo), line_orbit_sizes=sorted((len(o) for o in lo), reverse=True)))
        print("%-8s order 7  point orbits %3d %s  line orbits %3d %s"
              % (name, len(po), sorted(set(len(o) for o in po)),
                 len(lo), sorted(set(len(o) for o in lo))))
    json.dump(recs, open(os.path.join(OUT, "extra_classes.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
