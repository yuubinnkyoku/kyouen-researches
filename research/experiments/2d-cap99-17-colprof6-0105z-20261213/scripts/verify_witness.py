#!/usr/bin/env python3
# verify_witness.py — independent witness checker for 2D capacity claims.
# Predicate: a 4-set is forbidden iff det[[x^2+y^2, x, y, 1]] (rows = the 4
# points) vanishes, which holds iff the points are concyclic or collinear.
# This is mathematically independent of the engine's Ptolemy-equality
# predicate (ablib.js), giving a cross-family verification.
# Usage: verify_witness.py a b T witness_json   (witness_json = [idx,...])
#        or  verify_witness.py a b T --file out.json  (reads .witness)
import json, sys
from itertools import combinations


def det4(m):
    # exact integer 4x4 determinant, cofactor expansion on the last column
    def det3(a, b, c):
        return (a[0] * (b[1] * c[2] - b[2] * c[1])
                - a[1] * (b[0] * c[2] - b[2] * c[0])
                + a[2] * (b[0] * c[1] - b[1] * c[0]))
    s = 0
    for r in range(4):
        # minor removing row r and column 3
        minor = [[m[i][c] for c in range(3)] for i in range(4) if i != r]
        s += ((-1) ** (r + 3)) * m[r][3] * det3(minor[0], minor[1], minor[2])
    return s


def forbidden(p, q, r, s):
    rows = [[p[0] * p[0] + p[1] * p[1], p[0], p[1], 1],
            [q[0] * q[0] + q[1] * q[1], q[0], q[1], 1],
            [r[0] * r[0] + r[1] * r[1], r[0], r[1], 1],
            [s[0] * s[0] + s[1] * s[1], s[0], s[1], 1]]
    return det4(rows) == 0


def main():
    a, b, T = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    if sys.argv[4] == '--file':
        with open(sys.argv[5]) as f:
            doc = json.load(f)
        w = doc['witness']
    else:
        w = json.loads(sys.argv[4])
    assert len(w) == T, f"witness has {len(w)} points, expected {T}"
    pts = []
    for idx in w:
        x, y = divmod(int(idx), b)
        assert 0 <= x < a and 0 <= y < b, f"index {idx} out of board"
        pts.append((x, y))
    assert len(set(w)) == T, "duplicate indices"
    bad = 0
    for quad in combinations(range(T), 4):
        if forbidden(*(pts[i] for i in quad)):
            bad += 1
            if bad <= 5:
                print("FORBIDDEN quad:", [pts[i] for i in quad], file=sys.stderr)
    print(json.dumps({"a": a, "b": b, "T": T, "nPoints": len(w),
                      "forbiddenQuads": bad,
                      "verdict": "WITNESS-OK" if bad == 0 else "WITNESS-INVALID"}))


if __name__ == '__main__':
    main()
