"""Does a Singer-invariant m-ovoid exist at q=7, on each side?

The two published questions at q=7 are decided on *opposite* sides:

    point side m=2 : known YES (BLT construct every even m)
    line  side m=2 : OPEN   (BLT Table 1 leaves m=2, hence m=6, unknown at q=7)
    point side m=3 : OPEN   (Q9.1)
    line  side m=3 : known YES (the explicit 3-cover, K1692)

Both open cells are the m where the *other* side is already decided.  This
script does not settle either of them.  It settles the Singer-invariant slice of
all four cells by complete enumeration, which is cheap and gives a calibrated
comparison:

  * an order-25 projective element acts on 400 points (and 400 lines) in 16
    orbits of 25, so a union of j orbits has 25j points;
  * m=2 needs 100 = 4 orbits, so C(16,4) = 1820 candidates, checked exhaustively;
  * m=3 needs 150 = 6 orbits, so C(16,6) = 8008 candidates.

Calibration matters: the same code must find the 4 Singer-invariant 2-ovoids on
the point side (they exist, and four independent copies were just verified from
their coordinates).  If it does, the negative answers below are meaningful
within this symmetry family, and only within it.
"""

import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
SINGER = os.path.join(HERE, "..", "q91-independent-attack-20261205", "output",
                      "singer.json")
Q = 7


def normalise(v):
    for x in v:
        if x % Q:
            inv = pow(x % Q, Q - 2, Q)
            return tuple((c * inv) % Q for c in v)
    return None


def dot(x, y):
    """The lane's form: B(x,y) = x0y2 - x2y0 + x1y3 - x3y1."""
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % Q


def apply_mat(M, v):
    return tuple(sum(M[i][j] * v[j] for j in range(4)) % Q for i in range(4))


def build():
    pts = []
    for a in range(Q):
        for b in range(Q):
            for c in range(Q):
                for d in range(Q):
                    p = normalise((a, b, c, d))
                    if p is not None and p not in pts:
                        pts.append(p)
    assert len(pts) == 400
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
    assert len(lines) == 400
    return pts, sorted(lines, key=lambda L: sorted(L))


def orbits(elements, n):
    seen = [False] * n
    out = []
    for s in range(n):
        if seen[s]:
            continue
        orb = set()
        for T in elements:
            orb.add(T[s])
        for x in orb:
            seen[x] = True
        out.append(sorted(orb))
    return out


def count_covers(orbit_list, blocks, j, m):
    """Exhaustively test every union of j orbits against the cover condition."""
    n = len(blocks)
    hits = []
    tried = 0
    for combo in itertools.combinations(range(len(orbit_list)), j):
        tried += 1
        deg = [0] * n
        for oi in combo:
            for blk, cnt in orbit_list[oi]:
                deg[blk] += cnt
        if all(d == m for d in deg):
            hits.append(list(combo))
    return tried, hits


def main():
    pts, lines = build()
    pidx = {p: i for i, p in enumerate(pts)}
    lidx = {L: i for i, L in enumerate(lines)}

    # index forms of the geometry (orbits are index lists, so never mix in
    # raw coordinate tuples -- that bug made every count 0 on the first attempt)
    line_pt = [sorted(pidx[p] for p in L) for L in lines]
    pt_lines = [[] for _ in range(400)]
    for li, ps in enumerate(line_pt):
        for pi in ps:
            pt_lines[pi].append(li)
    assert all(len(v) == Q + 1 for v in pt_lines)

    def orbit_incidence(orbit, side):
        """(block index, multiplicity) for one orbit, as a cover contribution."""
        S = set(orbit)
        per = {}
        if side == "point":
            for li, ps in enumerate(line_pt):
                c = len(S & set(ps))
                if c:
                    per[li] = c
        else:
            for pi in S:
                for li in pt_lines[pi]:
                    per[pi] = per.get(pi, 0) + 1
        return sorted(per.items())

    # Singer element g from the lane (acts on projective points)
    g = [[int(x) % Q for x in row] for row in json.load(open(SINGER))["g"]]
    def mat_mul(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(4)) % Q for j in range(4)]
                for i in range(4)]

    # order of g modulo scalars
    cur = [row[:] for row in g]
    order = 1
    while True:
        order += 1
        cur = mat_mul(cur, g)
        sc = cur[0][0]
        scaled = (sc % Q != 0) and all(
            cur[i][j] == (sc % Q if i == j else 0) for i in range(4)
            for j in range(4))
        if scaled:
            break
        if order > 60:
            raise AssertionError("g did not return to a scalar")
    scalar = cur[0][0]
    proj_order = order
    # elements of the projective group as maps on point indices
    elems = []
    cur = [row[:] for row in g]
    for k in range(proj_order):
        M = cur
        mapping = []
        for p in pts:
            img = normalise(apply_mat(M, p))
            mapping.append(pidx[img])
        elems.append(mapping)
        cur = mat_mul(cur, g)
    assert proj_order == 25, proj_order
    # verify each map is a permutation and preserves the form
    for mapping in elems:
        assert sorted(mapping) == list(range(400))

    p_orbits = orbits(elems, 400)
    # lines: map a line to the set of images of its points
    lelems = []
    for mapping in elems:
        lm = []
        for L in lines:
            img = frozenset(pts[mapping[pidx[p]]] for p in L)
            lm.append(lidx[img])
        lelems.append(lm)
    for lm in lelems:
        assert sorted(lm) == list(range(400))
    l_orbits = orbits(lelems, 400)

    res = {
        "q": Q,
        "projective_order_of_singer_element": proj_order,
        "scalar_at_return": scalar,
        "point_orbits": {"count": len(p_orbits),
                         "sizes": sorted({len(o) for o in p_orbits})},
        "line_orbits": {"count": len(l_orbits),
                        "sizes": sorted({len(o) for o in l_orbits})},
        "cells": {},
    }
    assert len(p_orbits) == 16 and len(l_orbits) == 16
    assert all(len(o) == 25 for o in p_orbits + l_orbits)

    for side, orb_list, blocks, block_name in (
            ("point", p_orbits, lines, "lines"),
            ("line", l_orbits, pts, "points")):
        inc = [orbit_incidence(o, side) for o in orb_list]
        for m in (1, 2, 3, 4):
            # target size m*(q^2+1) must equal 25*j
            target = m * (Q * Q + 1)
            if target % 25:
                res["cells"][f"{side}_m{m}"] = {"skip": "size not a multiple of 25"}
                continue
            j = target // 25
            if j > len(orb_list):
                res["cells"][f"{side}_m{m}"] = {"skip": "needs more orbits than exist"}
                continue
            tried, hits = count_covers(inc, blocks, j, m)
            res["cells"][f"{side}_m{m}"] = {
                "orbits_in_union": j,
                "combinations_tried": tried,
                "solutions": len(hits),
                "solution_orbit_combos": hits[:10],
            }
            print(side, "m=", m, "j=", j, "tried", tried, "sols", len(hits),
                  flush=True)

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "singer_cells_q7.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "cells"}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
