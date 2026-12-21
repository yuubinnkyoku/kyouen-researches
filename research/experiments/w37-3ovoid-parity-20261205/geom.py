"""Minimal W(3,q): points and totally isotropic lines.

Lines through p are the q+1 points of PG(p^perp / <p>), so we never enumerate
pairs of points.  Everything is canonicalised so that equal subspaces compare
equal by tuple identity.
"""
from itertools import product


def make(q):
    def B(x, y):
        return (x[0]*y[1] - x[1]*y[0] + x[2]*y[3] - x[3]*y[2]) % q

    def canon(v):
        for c in v:
            if c % q:
                inv = pow(c, -1, q)
                return tuple((d * inv) % q for d in v)
        raise ValueError("zero vector")

    pts = sorted({canon(v) for v in product(range(q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}

    def perp(p):
        return [r for r in pts if B(p, r) == 0]

    lines = set()
    for p in pts:
        # coset representatives of p^perp / <p>
        seen = set()
        for r in perp(p):
            if r == p:
                continue
            coset = frozenset(canon(tuple((r[i] + lam*p[i]) % q for i in range(4)))
                              for lam in range(q))
            if coset in seen:
                continue
            seen.add(coset)
            lines.add(frozenset(coset | {p}))
    lines = sorted(lines, key=lambda L: sorted(idx[x] for x in L))
    return pts, idx, lines, B
