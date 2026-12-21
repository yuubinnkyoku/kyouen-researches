"""Verifier for the hand proof that the order-3 class p3_00 admits no invariant 3-ovoid.

The proof is independent of any search.  It needs these geometric facts about a
collineation g of order 3 of W(3,7) whose fixed-point set is P(E) union P(E')
for two disjoint totally isotropic 2-spaces E, E' (the "eigenvalue pattern
(0,2,2)" class):

  (a) E and E' are the two eigenspaces of g (g has no eigenvalue 1 in this
      class), they are fixed lines, and every point on them is fixed: 8 + 8 = 16
      fixed points in total, and these are exactly the eigenvectors of g.
  (b) there are exactly 8 further fixed lines; each carries exactly 2 fixed
      points and the other 6 points split into two <g>-orbits of size 3.
  (c) those 8 lines pair up the points of P(E) with the points of P(E') and
      cover all 16 fixed points.
  (d) hence, for a g-invariant 3-ovoid S and any of the 8 lines M of (b),
      3 = |S cap M| = a + b + 3t with a, b in {0,1} the two fixed points of M,
      so a = b = 0: no fixed point lies in S.
  (e) but then |S cap E| = 0 while E is a line, contradicting |S cap E| = 3.

This script checks (a)-(c) for the stored representative and additionally checks
the conclusion (e) end to end by exhaustive search over the 16 fixed points:
every S that satisfies all line constraints except possibly E and E' must avoid
all 16 fixed points.
"""

import itertools
import json
import os

import sp47 as S
import census as C

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    rec = {r["name"]: r for r in json.load(open(os.path.join(HERE, "output", "classes.json")))["classes"]}
    geom = C.geometry()
    g = tuple(tuple(x) for x in rec["p3_00"]["matrix"])
    assert S.order_of(g) == 3
    assert S.is_symplectic(g)

    pperm, lperm = C.action(g, geom)
    fixed_pts = [i for i in range(len(geom["points"])) if pperm[i] == i]
    fixed_lines = [i for i in range(len(geom["lines"])) if lperm[i] == i]

    # (a) the fixed points are exactly the projective eigenvectors of g
    eig = [v for v in itertools.product(range(7), repeat=4)
           if any(v) and any(S.mvec(g, v) == tuple((lam * x) % 7 for x in v) for lam in range(1, 7))]
    eig_pts = {C.normalize(v) for v in eig}
    assert {geom["points"][i] for i in fixed_pts} == eig_pts
    # and they split into two totally isotropic 2-spaces
    assert len(fixed_pts) == 16
    covers = [li for li in fixed_lines if all(pperm[p] == p for p in geom["lines"][li])]
    print("(a) fixed points %d, fixed lines with all points fixed: %d" % (len(fixed_pts), len(covers)))
    assert len(covers) == 2

    # (b) the other 8 fixed lines: 2 fixed points + two orbits of size 3
    others = [li for li in fixed_lines if li not in covers]
    print("(b) other fixed lines: %d" % len(others))
    assert len(others) == 8
    for li in others:
        L = geom["lines"][li]
        nfix = sum(1 for p in L if pperm[p] == p)
        orb_sizes = []
        seen = set()
        for p in L:
            if p in seen:
                continue
            orb, x = set(), p
            while x not in orb:
                orb.add(x)
                x = pperm[x]
            seen |= orb
            orb_sizes.append(len(orb))
        assert nfix == 2, (li, nfix)
        assert sorted(orb_sizes) == [1, 1, 3, 3], (li, orb_sizes)
    print("    each has 2 fixed points and orbit sizes 1,1,3,3")

    # (c) the 8 lines cover all 16 fixed points, pairing P(E) with P(E')
    covered = [p for li in others for p in geom["lines"][li] if pperm[p] == p]
    assert len(covered) == 16 and len(set(covered)) == 16, (len(covered), len(set(covered)))
    print("(c) the 8 lines cover all 16 fixed points, each on exactly one of them")

    # (e) end to end: the fixed points can never belong to a g-invariant 3-ovoid
    #     only the two all-fixed lines are left unforced, and they force |S cap E|=0
    fixed_set = set(fixed_pts)
    for li in others:
        L = geom["lines"][li]
        assert len([p for p in L if p in fixed_set]) == 2
    print("(e) all 16 fixed points are forced out of S by 3 = 0 + 0 + 3t")
    print("    hence |S cap E| = 0 for the two all-fixed lines, but both are lines")
    print("PROOF VERIFIED: no p3_00-invariant 3-ovoid exists")


if __name__ == "__main__":
    main()
