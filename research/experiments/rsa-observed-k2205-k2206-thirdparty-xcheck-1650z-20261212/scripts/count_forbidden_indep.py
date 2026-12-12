"""Independent forbidden-quad counter for the Eisenstein board B_n (xcheck axis X3).

Fully independent of research/experiments/eisenstein-lattice-20261212/geom.py:
all-integer Bareiss determinant on the scaled row M = [2i+j, j, i^2+ij+j^2, 1].

Derivation: point (i, j) embeds at x = i + j/2, y = (sqrt(3)/2) j, so
r^2 = x^2 + y^2 = i^2 + i j + j^2 (integer).  The cocircularity determinant
det[[x, y, r^2, 1]] equals (sqrt(3)/4) * det M up to a nonzero rational factor,
hence it vanishes iff det M == 0.  A triple (a,b,c) is collinear iff
(M1b-M1a)(M2c-M2a) - (M1c-M1a)(M2b-M2a) == 0 (the sqrt(3) coefficient of the
3x3 area determinant).  A quad is forbidden iff all four points are collinear
or det M == 0 (genuine circle).

Usage: python3 count_forbidden_indep.py [n_min] [n_max]   (default 4 8)
"""

import sys
from itertools import combinations


def det4_bareiss(rows):
    a = [list(r) for r in rows]
    sign = 1
    prev = 1
    for k in range(3):
        if a[k][k] == 0:
            for r in range(k + 1, 4):
                if a[r][k] != 0:
                    a[k], a[r] = a[r], a[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, 4):
            for j in range(k + 1, 4):
                a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) // prev
        prev = a[k][k]
    return sign * a[3][3]


def triple_collinear(M, a, b, c):
    return (M[b][0] - M[a][0]) * (M[c][1] - M[a][1]) - (M[c][0] - M[a][0]) * (M[b][1] - M[a][1]) == 0


def count_forbidden(n):
    pts = [(i, j) for i in range(n) for j in range(n)]
    M = {p: (2 * p[0] + p[1], p[1], p[0] * p[0] + p[0] * p[1] + p[1] * p[1], 1) for p in pts}
    collinear = 0
    cocircular = 0
    for quad in combinations(pts, 4):
        rows = [M[p] for p in quad]
        if (triple_collinear(rows, 0, 1, 2) and triple_collinear(rows, 0, 1, 3)
                and triple_collinear(rows, 0, 2, 3) and triple_collinear(rows, 1, 2, 3)):
            collinear += 1
            continue
        if det4_bareiss(rows) == 0:
            cocircular += 1
    return {"n": n, "points": n * n, "forbidden": collinear + cocircular,
            "collinear_quads": collinear, "cocircular_quads": cocircular}


def main():
    lo = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    hi = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    for n in range(lo, hi + 1):
        r = count_forbidden(n)
        print(f"n={r['n']} forbidden={r['forbidden']} "
              f"(collinear={r['collinear_quads']} cocircular={r['cocircular_quads']})")


if __name__ == "__main__":
    main()
