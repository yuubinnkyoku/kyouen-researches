#!/usr/bin/env python3
# k4map_shim.py — integer T4a point generation + exact W/D brute (from
# k4farey.py logic, self-contained; REPS orbit-canonical reduction is not
# needed for exact integer brute over all 8568 subsets).
from itertools import combinations

def pts_int(A, B):
    p = A*A + B*B
    c = A*A - B*B
    d = 2*A*B
    c2 = c*c; d2 = d*d
    x1 = p**3 * d
    H1 = p**3 * c
    x2 = p**2 * 2*c*d
    H2 = p**2 * abs(c2 - d2)
    x3 = p * abs(d*(3*c2 - d2))
    H3 = p * abs(c*(c2 - 3*d2))
    x4 = abs(4*c*d*(c2 - d2))
    H4 = abs(c*c*c2 - 6*c2*d2 + d2*d2)
    H0 = p**4
    xs = [abs(x1), abs(x2), abs(x3), abs(x4)]
    Hs = [abs(H0), abs(H1), abs(H2), abs(H3), abs(H4)]
    P = [(0, Hs[0]), (0, -Hs[0])]
    for i in range(4):
        x = xs[i]; H = Hs[i+1]
        P.append((x, H)); P.append((x, -H)); P.append((-x, H)); P.append((-x, -H))
    return P, xs, Hs

def WD_exact(P):
    def span(S):
        xs = [q[0] for q in S]; ys = [q[1] for q in S]
        return max(max(xs)-min(xs), max(ys)-min(ys))
    W = None; D = None
    Rr = [(a-b, a+b) for (a, b) in P]
    for idx in combinations(range(len(P)), 5):
        S = [P[i] for i in idx]
        v = span(S)
        if W is None or v < W: W = v
        S = [Rr[i] for i in idx]
        v = span(S)
        if D is None or v < D: D = v
    return W, D
