"""Independent construction of W(3,q), q prime, from scratch.

Nothing here is borrowed: finite field F_q as Z/q, points = 1-dim subspaces of
F_q^4, lines = totally isotropic 2-dim subspaces for the alternating form

    B(x,y) = x0*y2 - x2*y0 + x1*y3 - x3*y1        (symplectic, hyperbolic basis)

Canonical representative of a projective point: first non-zero coordinate = 1.

Exports for each q:
    points  : list of 4-tuples (canonical reps, sorted lexicographically)
    lines   : list of 8-tuples of point ids (sorted tuple of ids, list sorted)
    p_lines : list of 8-tuples of line ids through each point

Usage:  python w37.py            -> writes data/w{3,5,7}.txt
"""

import itertools
import json
import os
import sys

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


# ---------------------------------------------------------------- F_q vectors
def normalize(v, q):
    """Canonical representative of the projective point <v>, or None if v == 0."""
    for c in v:
        if c % q:
            inv = pow(c, q - 2, q)  # q prime
            return tuple((x * inv) % q for x in v)
    return None


def span2(u, v, q):
    """The 2-dim subspace <u,v> as a frozenset of projective points (canonical reps)."""
    pts = set()
    for a in range(q):
        for b in range(q):
            if a == 0 and b == 0:
                continue
            w = tuple((a * u[i] + b * v[i]) % q for i in range(4))
            pts.add(normalize(w, q))
    return frozenset(pts)


def B(x, y, q):
    """Alternating form; returns value in Z/q."""
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % q


def build(q):
    assert q in (3, 5, 7), q
    # ---- points -------------------------------------------------------------
    pts = []
    for v in itertools.product(range(q), repeat=4):
        r = normalize(v, q)
        if r is not None:
            pts.append(r)
    pts = sorted(set(pts))
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)
    assert n == (q ** 4 - 1) // (q - 1), (q, n)

    # ---- lines: all totally isotropic 2-spaces ------------------------------
    # B alternating  =>  B vanishes on <u,v>  <=>  B(u,v) == 0.
    lines_set = set()
    for i in range(n):
        for j in range(i + 1, n):
            u, v = pts[i], pts[j]
            if B(u, v, q) == 0:
                s = span2(u, v, q)
                assert len(s) == q + 1
                lines_set.add(s)
    lines = sorted(tuple(sorted(idx[p] for p in s)) for s in lines_set)
    lines = sorted(set(lines))
    assert len(lines) == (q ** 4 - 1) // (q - 1), (q, len(lines))

    # ---- consistency --------------------------------------------------------
    plines = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        assert len(L) == q + 1
        for p in L:
            plines[li].append(p)
            plines[p].append(li)
    # transpose bug guard: rebuild cleanly
    plines = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            plines[p].append(li)
    for p in range(n):
        assert len(plines[p]) == q + 1, (q, p, len(plines[p]))
    # any two points on at most one line
    pair = {}
    for li, L in enumerate(lines):
        for a, b in itertools.combinations(L, 2):
            assert (a, b) not in pair, ("two lines on a pair", q, a, b)
            pair[(a, b)] = li
    # every point pair that is collinear has exactly one line
    return dict(q=q, points=pts, lines=lines, p_lines=[tuple(sorted(x)) for x in plines])


def incidence(q, data=None):
    """0/1 matrix A[p][l] = 1 iff point p on line l (numpy int32)."""
    import numpy as np
    d = data or build(q)
    A = np.zeros((len(d["points"]), len(d["lines"])), dtype=np.int32)
    for li, L in enumerate(d["lines"]):
        for p in L:
            A[p, li] = 1
    return A


def write_txt(d):
    os.makedirs(DATA, exist_ok=True)
    q = d["q"]
    with open(os.path.join(DATA, f"w3_{q}.txt"), "w") as f:
        f.write(f"# W(3,{q})  points={len(d['points'])} lines={len(d['lines'])}\n")
        f.write("P\n")
        for p in d["points"]:
            f.write(" ".join(map(str, p)) + "\n")
        f.write("L\n")
        for L in d["lines"]:
            f.write(" ".join(map(str, L)) + "\n")
    with open(os.path.join(DATA, f"w3_{q}.json"), "w") as f:
        json.dump(dict(q=q, points=[list(p) for p in d["points"]],
                       lines=[list(L) for L in d["lines"]]), f)


if __name__ == "__main__":
    for q in (3, 5, 7):
        d = build(q)
        write_txt(d)
        print(f"q={q}: points={len(d['points'])} lines={len(d['lines'])} "
              f"pts/line={len(d['lines'][0])} lines/pt={len(d['p_lines'][0])}")
