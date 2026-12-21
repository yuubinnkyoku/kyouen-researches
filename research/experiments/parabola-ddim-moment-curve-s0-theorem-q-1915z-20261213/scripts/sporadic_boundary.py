#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sporadic boundary inventory for Theorem Q' (cap 14m-14), m in [33,49].

Theorem Q' claims reachable == S54 for m >= 50. This script verifies the
sharpness of that threshold: for every m in [33,49] the BFS reachable set
at cap 14m-14 is S54 plus an explicit finite set of sporadic states,
predicted in closed form:

  D(i, m-8)  (remove {A+i, A+m-8}, add {A-(8-i), H}), inc = 16(m-i),
             present iff m <= 8i - 7   (i = 5, 6, 7 within this range)
  G(1,2,5)   inc = 16m - 84, present iff m <= 35

so the sporadic set shrinks stepwise: 4 states at m=33, 3 at m in [34,35],
2 at m in [36,41], 1 at m in [42,49], 0 for m >= 50 (Theorem Q').
"""
import sys
sys.path.insert(0, ".")
from s0_minnorm_theorem import norm_of
from s41_patterns import state_of, W_of, inc_of
from theorem_q_verify import patterns54
from d2m_deep_census import blocks_of


def bfs(m, cap):
    W = W_of(m)
    mu1 = norm_of(W)
    seen = {W}
    frontier = [W]
    while frontier:
        nxt = []
        for w in frontier:
            bs = blocks_of(w)
            bottoms = sorted(set(a for a, _ in bs))
            tops = sorted(set(b for _, b in bs))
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
                    nxt.append(X)
        frontier = nxt
    return seen


def predicted_sporadic_values(m):
    vals = []
    for i in (5, 6, 7):
        if m <= 8 * i - 7:
            vals.append(16 * (m - i))
    if m <= 35:
        vals.append(16 * m - 84)
    return sorted(vals)


def main():
    bad = 0
    for m in range(33, 50):
        cap = 14 * m - 14
        seen = bfs(m, cap)
        S54 = {}
        for tag, R, P in patterns54():
            st = state_of(m, R, P)
            if st is None:
                continue
            if tag != "W" and inc_of(m, st) > cap:
                continue
            S54[tag] = st
        mu1 = norm_of(W_of(m))
        extras = sorted(norm_of(s) - mu1 for s in seen - set(S54.values()))
        missing = sorted(set(S54.values()) - seen)
        pred = predicted_sporadic_values(m)
        ok = extras == pred and not missing and len(S54) == 54
        if not ok:
            bad += 1
        print(f"m={m}: bfs={len(seen)} S54={len(S54)} sporadic={extras} "
              f"predicted={pred} missing={len(missing)} -> {'OK' if ok else 'MISMATCH'}")
    print(f"SPORADIC BOUNDARY {'PASS: extras == closed-form prediction at every m in [33,49]' if bad == 0 else f'FAIL ({bad})'}")


if __name__ == "__main__":
    main()
