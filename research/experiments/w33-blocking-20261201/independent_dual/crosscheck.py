#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Independent cross-checks of the dual-model computation:

(A) a second, structurally different custom search: branch on the *smallest*
    uncovered Q-point (instead of the most constrained one), candidates in
    descending index order, same duplicate-free canonical exclusion;
(B) exact enumeration of all size-11 covers by iterated scipy/HiGHS MILPs
    with no-good cuts (solution-pool style).

Both are compared with the main search's 360 sets.
"""

import time

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix

import dual_model_blocking as D


def main():
    points, line_points = D.build_quadric()
    n = 40
    assert len(points) == 40 and len(line_points) == 40
    full = (1 << n) - 1
    line_masks = []
    for lp in line_points:
        m = 0
        for p in lp:
            m |= 1 << p
        line_masks.append(m)
    point_line_masks = [0] * n
    for li, lp in enumerate(line_points):
        for p in lp:
            point_line_masks[p] |= 1 << li

    # ---------------- main search (reproduced for set comparison) ----------
    t0 = time.perf_counter()
    cs = D.CoverSearch(11, line_masks, point_line_masks,
                       D.make_adjacency(line_points, n), full)
    cs.rec(0, 0, 0)
    main_sets = sorted(set(cs.solutions))
    t_main = time.perf_counter() - t0
    print(f"main search: {len(main_sets)} sets, {cs.nodes} nodes, {t_main:.3f} s")

    # ---------------- (A) alternative custom DFS ---------------------------
    sols_a = []
    nodes_a = 0

    def dfs_a(chosen, forbidden, covered):
        nonlocal nodes_a
        nodes_a += 1
        if covered == full:
            if chosen.bit_count() == 11:
                sols_a.append(tuple(i for i in range(n) if (chosen >> i) & 1))
            return
        if chosen.bit_count() >= 11:
            return
        uncovered = full ^ covered
        # smallest uncovered Q-point, deterministic
        p = (uncovered & -uncovered).bit_length() - 1
        avail = point_line_masks[p] & ~forbidden
        if avail == 0:
            return
        if chosen.bit_count() + (uncovered.bit_count() + 3) // 4 > 11:
            return
        cands = []
        bits = avail
        while bits:
            lsb = bits & -bits
            cands.append(lsb.bit_length() - 1)
            bits ^= lsb
        cands.reverse()  # descending
        earlier = 0
        for li in cands:
            dfs_a(chosen | (1 << li),
                  forbidden | earlier | (1 << li),
                  covered | line_masks[li])
            earlier |= 1 << li

    t0 = time.perf_counter()
    dfs_a(0, 0, 0)
    t_a = time.perf_counter() - t0
    A_sets = sorted(set(sols_a))
    print(f"(A) smallest-point DFS: {len(A_sets)} sets, {nodes_a} nodes, {t_a:.3f} s")
    print("    sets equal to main:", A_sets == main_sets)

    # ---------------- (B) ILP solution-pool enumeration --------------------
    inc = [[] for _ in range(n)]
    for li, lp in enumerate(line_points):
        for p in lp:
            inc[p].append(li)

    # base constraint rows: coverage (40 rows), cardinality <= 11 (1 row)
    base_rows = []
    base_lb = []
    base_ub = []
    for p in range(n):
        row = np.zeros(n)
        row[inc[p]] = 1.0
        base_rows.append(row)
        base_lb.append(1.0)
        base_ub.append(np.inf)
    card = np.ones(n)
    base_rows.append(card)
    base_lb.append(-np.inf)
    base_ub.append(11.0)
    base_A = np.array(base_rows)
    base_lb = np.array(base_lb)
    base_ub = np.array(base_ub)

    cuts = []  # each is a 0/1 row with upper bound 10
    B_sets = []
    t0 = time.perf_counter()
    solve_times = []
    while True:
        M = np.vstack([base_A] + cuts) if cuts else base_A
        lb = np.concatenate([base_lb, np.full(len(cuts), -np.inf)])
        ub = np.concatenate([base_ub, np.full(len(cuts), 10.0)])
        ts = time.perf_counter()
        res = milp(c=np.ones(n),
                   constraints=LinearConstraint(csr_matrix(M), lb=lb, ub=ub),
                   integrality=np.ones(n), bounds=Bounds(0, 1))
        solve_times.append(time.perf_counter() - ts)
        if not res.success or res.x is None:
            break
        x = [int(round(v)) for v in res.x]
        S = tuple(i for i in range(n) if x[i] == 1)
        assert len(S) == 11, (len(S), S)
        # verify it is a cover
        cov = 0
        for li in S:
            cov |= line_masks[li]
        assert cov == full
        B_sets.append(S)
        cut = np.zeros(n)
        cut[list(S)] = 1.0
        cuts.append(cut)
        if len(B_sets) % 50 == 0:
            print(f"    ... {len(B_sets)} ILP solutions, "
                  f"{time.perf_counter() - t0:.1f} s")
        if len(B_sets) > 2000:
            print("    ILP enumeration exceeded 2000 solutions, aborting")
            break
    t_b = time.perf_counter() - t0
    B_sets = sorted(set(B_sets))
    print(f"(B) ILP pool enumeration: {len(B_sets)} sets, {len(cuts)} MILP solves, "
          f"{t_b:.3f} s total, mean solve {np.mean(solve_times):.4f} s")
    print("    sets equal to main:", B_sets == main_sets)
    print("    A == B:", A_sets == B_sets)


if __name__ == "__main__":
    main()
