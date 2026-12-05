"""Completely independent re-verification.

Reads ONLY the point coordinates (data/w3_7.json, field "points") and a candidate
set S (a solution file written by the solver).  It does not import w37.py and it
does not read the solver's line list.  It rebuilds from scratch:

  1. the alternating form B(x,y) = x0 y2 - x2 y0 + x1 y3 - x3 y1  on F_7^4
  2. every 2-dimensional subspace of F_7^4 (there are 11400 = 400*399/14*... ), kept
     iff B vanishes on it  ->  must be exactly 400 subspaces, 8 projective points each
  3. the point set must be exactly all 400 one-dimensional subspaces
  4. the candidate S must be a set of 150 distinct points of that list
  5. histogram over the 400 lines of |S cap L| must be {3: 400}

Usage:
  python verify_solution.py --solution output/w37_m3_best.json
  python verify_solution.py --solution output/w37_m4.json --m 4
"""

import argparse
import collections
import itertools
import json
import os
import sys

Q = 7
HERE = os.path.dirname(os.path.abspath(__file__))


def canon(v):
    """Canonical rep of the projective point <v> over F_7 (first nonzero coord = 1)."""
    for c in v:
        if c % Q:
            inv = pow(c, Q - 2, Q)
            return tuple((x * inv) % Q for x in v)
    raise ValueError("zero vector")


def form(x, y):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % Q


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solution", required=True)
    ap.add_argument("--geometry", default=os.path.join(HERE, "data", "w3_7.json"))
    ap.add_argument("--m", type=int, default=3)
    args = ap.parse_args()

    geo = json.load(open(args.geometry))
    pts = [tuple(p) for p in geo["points"]]

    # ---- 1. the point set must be all 1-dim subspaces -----------------------
    allpts = set()
    for v in itertools.product(range(Q), repeat=4):
        if any(v):
            allpts.add(canon(v))
    assert allpts == set(pts), "point list is not the full projective point set"
    assert len(pts) == 400 and len(set(pts)) == 400
    P = {p: i for i, p in enumerate(pts)}

    # ---- 2. all isotropic 2-spaces, brute force over unordered pairs --------
    lines = set()
    for i, j in itertools.combinations(range(400), 2):
        u, v = pts[i], pts[j]
        if form(u, v) != 0:
            continue
        sub = set()
        for a in range(Q):
            for b in range(Q):
                if a or b:
                    sub.add(canon(tuple((a * u[k] + b * v[k]) % Q for k in range(4))))
        assert len(sub) == 8, "isotropic 2-space with %d points?" % len(sub)
        # B must vanish identically on the whole span
        for w in sub:
            for z in sub:
                assert form(w, z) == 0
        lines.add(frozenset(P[w] for w in sub))
    lines = sorted(tuple(sorted(L)) for L in lines)
    assert len(lines) == 400, len(lines)

    # ---- 3. local structure -------------------------------------------------
    per_point = collections.Counter()
    for L in lines:
        for p in L:
            per_point[p] += 1
    assert len(lines[0]) == 8
    assert set(per_point.values()) == {8} and len(per_point) == 400
    seen = set()
    for L in lines:
        for a, b in itertools.combinations(L, 2):
            assert (a, b) not in seen
            seen.add((a, b))

    # ---- 4. the candidate ---------------------------------------------------
    sol = json.load(open(args.solution))
    S = sol["points"] if isinstance(sol, dict) else sol
    S = sorted(int(x) for x in S)
    assert len(S) == len(set(S)), "repeated point in S"
    assert all(0 <= p < 400 for p in S)
    assert len(S) == args.m * (Q * Q + 1), (len(S), args.m * (Q * Q + 1))
    assert len(S) == args.m * 400 // 8
    for p in S:                      # coordinates must exist and be distinct
        assert tuple(sol["coordinates"][str(p)]) == pts[p]

    # ---- 5. the histogram ---------------------------------------------------
    hist = collections.Counter()
    for L in lines:
        hist[len(set(L) & set(S))] += 1
    print("|S| =", len(S))
    print("histogram of |S cap L| over the 400 lines:", dict(sorted(hist.items())))
    assert dict(hist) == {args.m: 400}, "FAIL: not an m-ovoid"
    print("OK: independent verification passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
