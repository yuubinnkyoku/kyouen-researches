"""W(3,q): self-contained coordinate model (independent copy for theory4).

Points : 1-dim subspaces of F_q^4, canonical rep = first nonzero coord 1.
Lines  : totally isotropic 2-spaces (q+1 points, q+1 lines per point).
Form   : B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod q).

Returns (pts, lines, B) with pts a sorted list of canonical tuples and lines a
list of tuples of point indices, sorted lexicographically, duplicates removed.
"""
from __future__ import annotations

import itertools


def build(q):
    def canon(v):
        for x in v:
            if x % q:
                inv = pow(x, -1, q)
                return tuple((inv * y) % q for y in v)
        raise ValueError("zero vector")

    def B(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q

    pts = sorted({canon(v) for v in itertools.product(range(q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)
    lines = set()
    for i in range(n):
        pi = pts[i]
        for j in range(i + 1, n):
            pj = pts[j]
            if B(pi, pj) != 0:
                continue
            span = [i, j]
            for a in range(1, q):                       # a*pi + pj,  a != 0
                w = canon(tuple((a * pi[k] + pj[k]) % q for k in range(4)))
                span.append(idx[w])
            # the 2-space also contains the a*pi + 0*pj point pi, and pj: all
            # nonzero vectors in span(pi,pj) up to scalar are a*pi+b*pj; we
            # covered b != 0 above and b = 0 gives pi.  Add pi itself.
            span.append(i)
            assert len(set(span)) == q + 1, (len(set(span)), q + 1)
            lines.add(tuple(sorted(set(span))))
    lines = sorted(lines)
    return pts, lines, B


def adjacency(pts, lines, B, q):
    """collinearity graph adjacency lists of W(3,q) (distinct collinear points)."""
    n = len(pts)
    adj = [set() for _ in range(n)]
    for L in lines:
        for i in L:
            for j in L:
                if i != j:
                    adj[i].add(j)
    return [sorted(a) for a in adj]


if __name__ == "__main__":
    for q in (3, 5, 7):                      # prime q only (canon needs a field)
        pts, lines, B = build(q)
        adj = adjacency(pts, lines, B, q)
        print(f"q={q}: points={len(pts)} lines={len(lines)} "
              f"points/line={len(lines[0])} lines/point={len(lines)*len(lines[0])//len(pts)} "
              f"degree={set(len(a) for a in adj)} "
              f"expected {(q*q+1)*(q+1)} pts")
