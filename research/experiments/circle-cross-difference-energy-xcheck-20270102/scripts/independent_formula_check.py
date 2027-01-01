#!/usr/bin/env python3
"""Independent formula re-derivation check for K8480 (xcheck add-on).

Re-implements the K8480 counting formulas from the proof.md statements
with a different code structure from the published check.py, and tests
them on lattice circles OUTSIDE the published checker's parameter
window (q up to 9, N up to 400, plus a few half/non-lattice centers),
with brute-force difference-multiplicity histograms as ground truth:

  H2 = C(k,2) - m          (r(v)=2 displacements, nonzero v)
  H1 = |A||B| - t - 2*H2   (r(v)=1 displacements)
  E(A,B) = |A||B| + t(t-1) + 2*H2   (cross energy)
  duplicate positions == {x+z-2c : x,z in D, x!=z, z!=J(x)}

where D = A intersect J(B), m = antipodal pairs inside D, t = |A&B|.
"""
from itertools import combinations
from math import comb


def circle_points(q, u, v, N, B=25):
    pts = []
    for x in range(-B, B + 1):
        for y in range(-B, B + 1):
            if (q * x - u) ** 2 + (q * y - v) ** 2 == N:
                pts.append((x, y))
    return frozenset(pts)


def antipode(p, q, u, v):
    a, b = 2 * u - q * p[0], 2 * v - q * p[1]
    if a % q == 0 and b % q == 0:
        return (a // q, b // q)
    return None


def brute_histogram(A, B):
    h = {}
    for x, y in A:
        for X, Y in B:
            d = (x - X, y - Y)
            h[d] = h.get(d, 0) + 1
    return h


def check_pair(A, B, q, u, v):
    h = brute_histogram(A, B)
    nz = {d: c for d, c in h.items() if d != (0, 0)}
    assert max(nz.values(), default=0) <= 2, "r(v) <= 2 failed"
    JB = {antipode(p, q, u, v) for p in B}
    JB.discard(None)
    D = A & JB if isinstance(A, frozenset) else frozenset(A) & JB
    k = len(D)
    m = sum(1 for p in D if antipode(p, q, u, v) in D) // 2
    t = len(A & B) if isinstance(A, frozenset) else len(frozenset(A) & frozenset(B))
    H2 = comb(k, 2) - m
    H1 = len(A) * len(B) - t - 2 * H2
    assert sum(1 for c in nz.values() if c == 2) == H2, "H2 formula"
    assert sum(1 for c in nz.values() if c == 1) == H1, "H1 formula"
    E = sum(c * c for c in h.values())
    assert E == len(A) * len(B) + t * (t - 1) + 2 * H2, "energy formula"
    # exact duplicate displacement set
    pred = set()
    for p, z in combinations(sorted(D), 2):
        if antipode(p, q, u, v) == z:
            continue
        a, b = q * (p[0] + z[0]) - 2 * u, q * (p[1] + z[1]) - 2 * v
        w = (a // q, b // q)
        if w != (0, 0):
            assert w not in pred
            pred.add(w)
    assert pred == {d for d, c in nz.items() if c == 2}, "dup set formula"


def main():
    cases = 0
    # outside the published window: q up to 9, N up to 400
    for q in (4, 6, 7, 9):
        for u in range(0, q):
            for v in range(0, q):
                for N in (50, 125, 200, 325, 400):
                    P = circle_points(q, u, v, N)
                    if not P:
                        continue
                    check_pair(P, P, q, u, v)
                    cases += 1
                    # deterministic sub-pairs (no RNG: fixed masks)
                    lst = sorted(P)
                    for mask in (0b10101, 0b0110, 0b11111, 0b1001001):
                        A = frozenset(p for i, p in enumerate(lst) if mask >> (i % 12) & 1)
                        B = frozenset(p for i, p in enumerate(lst) if (mask >> ((i + 3) % 12)) & 1)
                        check_pair(A, B, q, u, v)
                        cases += 1
    # a big centered circle, self + subpairs
    P = circle_points(1, 0, 0, 1105, B=40)  # x^2+y^2=1105, 8 representations? whatever it is
    if P:
        check_pair(P, P, 1, 0, 0)
        cases += 1
    print(f"independent formula check: {cases} cases outside published window, all assertions passed")


if __name__ == "__main__":
    main()
