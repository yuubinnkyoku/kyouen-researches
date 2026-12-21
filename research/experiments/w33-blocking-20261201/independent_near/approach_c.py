"""Approach (C): independent exact recount of blocking sets of size s.

Different search tree from (A): binary DPLL on POINTS (include / exclude),
with unit propagation on uncovered lines and the same cardinality bounds.
Used as an independent cross-check of the counts produced by (A).
"""
import sys
import time
from math import comb

sys.setrecursionlimit(10000)
FULL = (1 << 40) - 1


class Cap(Exception):
    pass


def count_blocking_sets_binary(s, line_pts, line_pt_mask, cover,
                               node_cap=10**8, time_cap=120.0, collect=False):
    t0 = time.perf_counter()
    nodes = 0
    sets = [] if collect else None
    line_pt = line_pt_mask

    def rec(true_mask, false_mask, uncovered, ntrue):
        nonlocal nodes
        nodes += 1
        if nodes > node_cap:
            raise Cap("nodes")
        if (nodes & 4095) == 0 and time.perf_counter() - t0 > time_cap:
            raise Cap("time")

        budget = s - ntrue
        undecided = FULL & ~(true_mask | false_mask)
        if uncovered == 0:
            und = undecided.bit_count()
            if budget < 0 or budget > und:
                return 0
            return comb(und, budget)
        if budget <= 0:
            return 0
        if uncovered.bit_count() > 4 * budget:
            return 0
        if undecided.bit_count() < budget:
            return 0

        # pick the uncovered line with fewest undecided points
        best = 5
        bund = 0
        m = uncovered
        while m:
            b = m & -m
            li = b.bit_length() - 1
            m ^= b
            u = line_pt[li] & undecided
            c = u.bit_count()
            if c == 0:
                return 0
            if c < best:
                best = c
                bund = u
                if c == 1:
                    break
        # branch on one point of that line: smallest undecided point
        pb = bund & -bund
        pi = pb.bit_length() - 1
        # include
        total = rec(true_mask | pb, false_mask, uncovered & ~cover[pi], ntrue + 1)
        # exclude
        total += rec(true_mask, false_mask | pb, uncovered, ntrue)
        return total

    try:
        cnt = rec(0, 0, (1 << 40) - 1, 0)
        status = "ok"
    except Cap as e:
        cnt, status = None, "cap:" + str(e)
    return cnt, nodes, time.perf_counter() - t0, status, sets


if __name__ == "__main__":
    from w33_board import build
    pts, line_pts, line_pt_mask, point_lines, cover, pair_line = build()
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    cap = int(sys.argv[2]) if len(sys.argv) > 2 else 10**8
    tcap = float(sys.argv[3]) if len(sys.argv) > 3 else 120.0
    cnt, nodes, dt, status, _ = count_blocking_sets_binary(
        n, line_pts, line_pt_mask, cover, node_cap=cap, time_cap=tcap)
    print(f"C s={n} count={cnt} nodes={nodes} sec={dt:.2f} status={status}")
