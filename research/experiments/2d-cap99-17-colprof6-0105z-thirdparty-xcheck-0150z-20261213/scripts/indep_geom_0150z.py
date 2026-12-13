#!/usr/bin/env python3
# indep_geom_0150z.py — independent third-party witness checker for 2D
# capacity claims (0150z lane). Zero code sharing with the engine family
# (ablib.js Ptolemy/rational predicates) and with the published
# verify_witness.py (cofactor determinant): this checker uses a fraction-free
# Bareiss 4x4 determinant and an explicit collinearity cross-product test,
# both in pure Python integers.
#
# Forbidden quad: 4 distinct points that are collinear OR concyclic.
# Concyclic (non-collinear) iff det[[x^2+y^2, x, y, 1]] == 0 (rows = points).
#
# Usage:
#   indep_geom_0150z.py <a> <b> <cells>     cells = comma-separated indices
#   indep_geom_0150z.py <a> <b> --file f.json   (reads .witness array)
# Grid convention: index i -> (i // b, i % b) (row-major), matching the
# published kits' witness decoding.
import itertools
import json
import sys


def det4(m):
    # exact integer 4x4 determinant, fraction-free Bareiss
    m = [row[:] for row in m]
    sign = 1
    prev = 1
    for k in range(3):
        if m[k][k] == 0:
            for r in range(k + 1, 4):
                if m[r][k] != 0:
                    m[k], m[r] = m[r], m[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, 4):
            for j in range(k + 1, 4):
                m[i][j] = (m[k][k] * m[i][j] - m[i][k] * m[k][j]) // prev
        prev = m[k][k]
    return sign * m[3][3]


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def main():
    a, b = int(sys.argv[1]), int(sys.argv[2])
    if sys.argv[3] == '--file':
        with open(sys.argv[4]) as f:
            w = json.load(f)['witness']
    else:
        w = [int(t) for t in sys.argv[3].split(',')]
    pts = [(i // b, i % b) for i in w]
    assert len(set(pts)) == len(pts), "duplicate points"
    assert all(0 <= x < a and 0 <= y < b for x, y in pts), "off-grid"
    n_col = n_circ = n_quads = 0
    for quad in itertools.combinations(range(len(pts)), 4):
        n_quads += 1
        p, q, r, s = (pts[i] for i in quad)
        if cross(p, q, r) == 0 and cross(p, q, s) == 0:
            n_col += 1
            print("COLLINEAR:", [pts[i] for i in quad])
            continue
        if det4([[x * x + y * y, x, y, 1] for x, y in (p, q, r, s)]) == 0:
            n_circ += 1
            print("CONCYCLIC:", [pts[i] for i in quad])
    res = {"a": a, "b": b, "T": len(pts), "nPoints": len(pts), "nQuads": n_quads,
           "collinear4": n_col, "concyclic4_noncol": n_circ,
           "forbiddenQuads": n_col + n_circ,
           "verdict": "WITNESS-OK" if (n_col + n_circ) == 0 else "WITNESS-FAIL"}
    print(json.dumps(res))
    sys.exit(0 if (n_col + n_circ) == 0 else 1)


if __name__ == '__main__':
    main()
