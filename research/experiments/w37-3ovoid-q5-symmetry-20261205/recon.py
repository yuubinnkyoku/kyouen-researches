"""Reconstruct the stored W(3,5) 3-ovoid in a locally built geometry.

The stored witness ships as 78 point INDICES plus point0 = [1,0,0,0]; it does
not ship coordinates.  So the ordering has to be guessed, and the guess is
validated by the thing that matters: a correct reconstruction must satisfy the
3-ovoid condition on every line.  A wrong ordering cannot satisfy it by
accident, so a passing reconstruction identifies the ordering.
"""
import json
import os
from itertools import product

WITNESS = "research/experiments/w35-movoid-class-20261201/independent_intersect/result.json"
Q = 5


def canon(v, q=Q):
    for c in v:
        if c % q:
            inv = pow(c, -1, q)
            return tuple((d * inv) % q for d in v)
    raise ValueError


def orderings(q=Q):
    piv = []            # pivot-major, then lexicographic on the free coordinates
    for p in range(4):
        for rest in product(range(q), repeat=3):
            v = [0, 0, 0, 0]
            v[p] = 1
            k = 0
            for j in range(4):
                if j != p:
                    v[j] = rest[k]
                    k += 1
            piv.append(tuple(v))
    plain = sorted({canon(v, q) for v in product(range(q), repeat=4) if any(v)})
    firstseen = []
    seen = set()
    for v in product(range(q), repeat=4):
        if not any(v):
            continue
        c = canon(v, q)
        if c not in seen:
            seen.add(c)
            firstseen.append(c)
    return {"pivot_major": piv, "sorted": plain, "first_seen": firstseen}


def geometry(q=Q):
    def B(x, y):
        return (x[0]*y[1] - x[1]*y[0] + x[2]*y[3] - x[3]*y[2]) % q
    pts = sorted({canon(v, q) for v in product(range(q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for p in pts:
        seen = set()
        for r in pts:
            if r == p or B(p, r):
                continue
            coset = frozenset(canon(tuple((r[i] + lam*p[i]) % q for i in range(4)), q)
                              for lam in range(q))
            if coset in seen:
                continue
            seen.add(coset)
            lines.add(frozenset(coset | {p}))
    return pts, idx, lines, B


if __name__ == "__main__":
    root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
    with open(os.path.join(root, WITNESS)) as f:
        S3 = json.load(f)["S3_source"]["S3_points"]
    print("stored indices:", len(S3))

    pts, idx, lines, _ = geometry()
    print(f"local W(3,5): {len(pts)} points, {len(lines)} lines")
    orders = orderings()
    for name, order in orders.items():
        if len(order) != len(pts):
            print(f"  {name}: size {len(order)} != {len(pts)}, skip")
            continue
        S = {order[i] for i in S3}
        hist = {}
        for L in lines:
            k = len(S & L)
            hist[k] = hist.get(k, 0) + 1
        print(f"  {name}: point0={order[0]} line-intersection histogram={hist}")
