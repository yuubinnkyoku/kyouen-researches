#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""V-family rigorous checks:
R1: inc formula numeric verification for every valid V(i,j;b,c) state
    (i,j in [1,4], b in [0,8], c in [0,8]) with inc <= cap, all samples.
R2: V-state BFS reachability: is the exact V state in the census `seen` set?
"""
import sys
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of


def blocks_of(T):
    bs = []
    a = T[0]; prev = T[0]
    for t in T[1:]:
        if t == prev + 1:
            prev = t
        else:
            bs.append((a, prev)); a = t; prev = t
    bs.append((a, prev))
    return bs


def v_state_and_inc(m, i, j, b, c):
    """Return (state tuple, formula inc) for V(i,j;b,c) or None if invalid."""
    a = b + c + j - i
    if a < 0 or a > 4 * m or m - b < 0 or m - b > 4 * m:
        return None
    if 4 * m - c < 0 or 4 * m - c > 4 * m:
        return None
    holes = {a, m - b, 4 * m - c}
    if len(holes) != 3:
        return None
    if i < 1 or j < 1:
        return None
    # absolute coords: A = -2m
    A = -2 * m
    pts = set()
    for t in range(A, A + 4 * m + 1):
        if (t - A) not in holes:
            pts.add(t)
    pts.add(A - i)
    pts.add(A + 4 * m + j)
    if len(pts) != 4 * m:
        return None
    X = tuple(sorted(pts))
    inc = (8 * j + 2 * b + 8 * c) * m + (i * i + j * j - a * a - b * b - c * c)
    return X, inc


def census_seen(m, cap, targets):
    """BFS; return (seen set restricted to targets hit, nstates)."""
    d = 2 * m
    k = m
    s0 = (d - k) % (2 * d)
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    seen = {W}
    frontier = [W]
    tset = set(targets)
    hits = set()
    while frontier:
        nxt = []
        for w in frontier:
            bs = blocks_of(w)
            bottoms = sorted(set(x for x, _ in bs))
            tops = sorted(set(y for _, y in bs))
            for x in bottoms:
                for y in tops:
                    if x == y or x - 1 == y + 1:
                        continue
                    X = tuple(sorted([t for t in w if t != x and t != y] + [x - 1, y + 1]))
                    if len(set(X)) != len(w):
                        continue
                    inc = norm_of(X) - mu1
                    if inc > cap or X in seen:
                        continue
                    seen.add(X)
                    if X in tset:
                        hits.add(X)
                    nxt.append(X)
        frontier = nxt
    return hits, len(seen)


def main():
    samples = [33, 50, 58, 64, 100]
    total_bad = 0
    total_unreach = 0
    for m in samples:
        cap = 20 * m
        vs = []
        for i in range(1, 5):
            for j in range(1, 5):
                for b in range(0, 9):
                    for c in range(0, 9):
                        r = v_state_and_inc(m, i, j, b, c)
                        if r is None:
                            continue
                        X, inc = r
                        if inc > cap or inc <= 0:
                            continue
                        vs.append((i, j, b, c, X, inc))
        # R1: formula check
        d = 2 * m
        s0 = (d - m) % (2 * d)
        W = tuple(candidate(d, s0))
        mu1 = norm_of(W)
        bad = []
        for i, j, b, c, X, inc in vs:
            actual = norm_of(X) - mu1
            if actual != inc:
                bad.append((i, j, b, c, inc, actual))
        # sum preservation check
        sumbad = [v for v in vs if sum(v[4]) != s0]
        # R2: reachability
        hits, nstates = census_seen(m, cap, [v[4] for v in vs])
        unreach = [(i, j, b, c, inc) for i, j, b, c, X, inc in vs if X not in hits]
        total_bad += len(bad) + len(sumbad)
        total_unreach += len(unreach)
        print(f"m={m}: V-states={len(vs)} formula_bad={len(bad)} sum_bad={len(sumbad)} "
              f"bfs_states={nstates} unreachable={unreach[:6]}"
              f"{' ...' if len(unreach) > 6 else ''} ({len(unreach)})")
        if bad:
            print(f"   bad detail: {bad[:3]}")
    print(f"R1 formula+sum violations total: {total_bad}")
    print(f"R2 unreachable V-states total: {total_unreach}")
    print("V REACH CHECK DONE")


if __name__ == "__main__":
    main()
