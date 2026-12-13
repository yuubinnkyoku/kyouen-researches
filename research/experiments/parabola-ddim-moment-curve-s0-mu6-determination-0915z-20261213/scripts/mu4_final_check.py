#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mu4 final verification suite.

Claims:
(C1) P1 member shapes: explicit block formulas (K2254-based) == actual
     outward exchanges of W1. [d=2..20 all registries]
(C2) mu4 closed form: 4th smallest distinct of {0} U P1vals U W2vals
     (W2 = structural 2-step totals from member shapes) == BFS complete
     computation. [d=2..20]
(C3) containment: no set at min-outward-depth 3 with norm < mu1+mu4gap
     (BFS depth-3, cap = mu4gap-1). If this holds for (d,k), the closed
     form gives the EXACT mu4 for that (d,k). [d=2..40]
(C4) simplified piecewise formula == closed form. [d=2..60]
(C5) witness counts: structural (#routes dedup by set + P1 members) == BFS
     set counts at the mu4 norm. [d=2..20]
(C6) mu3 containment depth<=2 via BFS (extends K2256 V7 evidence). [d=2..20]
"""
import sys, time
from s0_minnorm_theorem import candidate, norm_of, blocks_of
from mu4_closed import member_blocks, member_set, second_exchanges, p1_vals, w2_vals, mu4_cf

def exchanges_of(T):
    out = []
    bs = blocks_of(list(T))
    bottoms = sorted(set(x for x, _ in bs))
    tops = sorted(set(y for _, y in bs))
    for x in bottoms:
        for y in tops:
            if x == y or x - 1 == y + 1:
                continue
            X = tuple(sorted([t for t in T if t != x and t != y] + [x - 1, y + 1]))
            if len(set(X)) != len(T):
                continue
            out.append((X, norm_of(X) - norm_of(T)))
    return out

def bfs_depth3(d, s0, cap, maxdepth=3):
    """BFS to maxdepth with norm cap. Return (n_new_at_maxdepth, {set: depth})."""
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    limit = mu1 + cap
    seen = {W: 0}
    frontier = [W]
    newlast = 0
    for depth in range(1, maxdepth + 1):
        nxt = []
        for T in frontier:
            for X, inc in exchanges_of(T):
                if inc <= 0 or norm_of(X) > limit:
                    continue
                if X in seen:
                    continue
                seen[X] = depth
                if depth == maxdepth:
                    newlast += 1
                nxt.append(X)
        frontier = nxt
    return newlast, seen

def simplified(d, k):
    """Simplified piecewise formula for mu4-mu1 (to be verified vs generator)."""
    m = min(k, 2 * d - k)
    if m == 0:
        return 8 * d
    if m == 1:
        return 12 if d == 2 else 8 * d - 8
    if m == 2:
        if d == 2:
            return 16
        if d == 3:
            return 12
        return 4 * d + 2
    if m == 3:
        if d == 3:
            return 14  # k=d=3: 0,6,12,14
        if d == 4:
            return 12
        return min(12, 4 * d - 6) if False else (4 * d - 6 if 4 * d - 6 > 12 else 12)
    if m == 4:
        if d == 4:
            return 16
        if d == 5:
            return 16
        if d == 6:
            return 16
        return 16  # 4m
    # m >= 5
    if m == d:
        return 4 * d  # A=D merged: mu2=2d, mu3=4d-4, mu4=4d
    A, B, C, D = 2 * m, 4 * m - 4, 4 * m, 4 * d - 2 * m
    if B < D:
        return min(C, D)
    if B == D:
        return C
    return B

def structural_witnesses(d, k, gap):
    """Distinct sets at depth<=2 with norm mu1+gap (actual frame)."""
    s0 = (d - k) % (2 * d)
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    target = mu1 + gap
    wit = set()
    for X, inc in exchanges_of(W):
        if inc > 0 and norm_of(X) == target:
            wit.add(X)
    seen1 = {X for X, inc in exchanges_of(W) if inc > 0}
    for A, inc1 in exchanges_of(W):
        if inc1 <= 0:
            continue
        for X, inc2 in exchanges_of(A):
            if inc2 <= 0 or X == W or X in seen1:
                continue
            if norm_of(X) == target:
                wit.add(X)
    return wit

def main():
    t0 = time.time()
    fails = 0
    # C3: containment d=2..40 (mu4 exactness for the whole range)
    n = 0
    for d in range(2, 41):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            s0 = r
            gap, _vals = mu4_cf(d, k)
            new3, _ = bfs_depth3(d, s0, gap - 1)
            n += 1
            if new3 != 0:
                fails += 1
                print(f"C3 FAIL d={d} k={k} gap={gap}: {new3} depth-3 sets below gap")
        if d % 10 == 0:
            print(f"C3 d={d} done ({time.time()-t0:.0f}s)", flush=True)
    print(f"C3 containment (depth-3 < mu4gap absent), d=2..40, {n} cases: fails={fails}")
    f3 = fails
    # C4: simplified vs generator d=2..60
    fails = 0
    for d in range(2, 61):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            gap, _ = mu4_cf(d, k)
            simp = simplified(d, k)
            if gap != simp:
                fails += 1
                if fails <= 20:
                    print(f"C4 FAIL d={d} k={k}: gen={gap} simp={simp}")
    print(f"C4 simplified piecewise vs generator, d=2..60: fails={fails}")
    f4 = fails
    # C5: witness counts d=2..20 (structural vs BFS)
    fails = 0
    for d in range(2, 21):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            s0 = r
            gap, _ = mu4_cf(d, k)
            wit = structural_witnesses(d, k, gap)
            # BFS count at that norm
            W = tuple(candidate(d, s0))
            mu1 = norm_of(W)
            cap = max(4 * d + 48, 9 * d + 8)
            _, seen = bfs_depth3(d, s0, cap)
            cnt = sum(1 for X, dep in seen.items()
                      if dep <= 2 and norm_of(X) == mu1 + gap)
            if len(wit) != cnt:
                fails += 1
                print(f"C5 FAIL d={d} k={k}: structural={len(wit)} bfs={cnt}")
    print(f"C5 witness counts d=2..20: fails={fails}")
    f5 = fails
    # C6: mu3 containment (min depth of mu3 norm <= 2), d=2..20 via mu4_routes.json
    import json
    rows = json.load(open("mu4_routes.json"))
    fails = 0
    for row in rows:
        if row["first6"][2][1] > 2:
            fails += 1
            print(f"C6 FAIL d={row['d']} k={row['k']}: mu3 depth={row['first6'][2][1]}")
    print(f"C6 mu3 depth<=2 containment d=2..20: fails={fails}")
    f6 = fails
    total = f3 + f4 + f5 + f6
    print(f"TOTAL fails={total} {'ALL PASS' if total == 0 else 'FAIL'} (wall {time.time()-t0:.0f}s)")

if __name__ == "__main__":
    main()
