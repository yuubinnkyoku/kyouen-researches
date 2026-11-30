"""Approach (A): count blocking sets of exact size s by the standard
uncovered-line branching search (complement formulation).

A k-set is line-free  <=>  its complement (size 40-k) meets every line (blocking).

State:
  true_mask  : points already chosen for the blocking set
  false_mask : points already excluded
  uncovered  : 40-bit mask of the lines containing no chosen point
  nodes      : search nodes

Pruning / propagation:
  * uncovered > 4*budget  -> fail  (each new point covers at most 4 lines)
  * an uncovered line with 0 undecided points -> fail
  * an uncovered line with 1 undecided point  -> forced (unit propagation)
  * branch on an uncovered line L: case-split on the first undecided point of L
    that is chosen.  These cases partition the model space, so every blocking
    set is counted exactly once.
  * once all lines are covered, the remaining budget is free:
    C(#undecided, budget) completions.
This yields the exact number of blocking sets of size s.
"""
import sys
import time
from math import comb

sys.setrecursionlimit(10000)
FULL = (1 << 40) - 1


class Cap(Exception):
    pass


def count_blocking_sets(s, line_pts, line_pt_mask, cover,
                        node_cap=2 * 10**7, time_cap=120.0,
                        collect=False, choice="min"):
    """Exact number of blocking sets of size s.

    choice: "min" = scan uncovered lines, branch on the one with fewest
            undecided points; "first" = branch on the lowest-index uncovered line.
    Returns (count, nodes, seconds, sample_sets).
    """
    t0 = time.perf_counter()
    nodes = 0
    all_lines = (1 << 40) - 1
    line_pt = line_pt_mask
    sets = [] if collect else None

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
            if collect:
                # enumerate all completions (only used for small counts)
                pts = [p for p in range(40) if (undecided >> p) & 1]
                for c in _combos(pts, budget):
                    sets.append(true_mask | sum(1 << p for p in c))
            return comb(und, budget)

        if budget <= 0:
            return 0
        # cardinality bound
        if uncovered.bit_count() > 4 * budget:
            return 0
        if undecided.bit_count() < budget:
            return 0

        if choice == "min":
            best = 5
            bl = -1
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
                    bl = li
                    bund = u
                    if c == 1:
                        break
        else:
            b = uncovered & -uncovered
            bl = b.bit_length() - 1
            bund = line_pt[bl] & undecided
            if bund == 0:
                return 0

        if bund & (bund - 1) == 0:            # exactly one candidate: forced
            p = bund
            pi = p.bit_length() - 1
            return rec(true_mask | p, false_mask, uncovered & ~cover[pi], ntrue + 1)

        total = 0
        forbid = false_mask
        m = bund
        while m:
            pb = m & -m
            m ^= pb
            pi = pb.bit_length() - 1
            total += rec(true_mask | pb, forbid, uncovered & ~cover[pi], ntrue + 1)
            forbid |= pb
        return total

    # relabel: choose point 0..39; the search explores lines in index order
    try:
        cnt = rec(0, 0, all_lines, 0)
        status = "ok"
    except Cap as e:
        cnt = None
        status = "cap:" + str(e)
    dt = time.perf_counter() - t0
    return cnt, nodes, dt, status, sets


def _combos(xs, r):
    from itertools import combinations
    return combinations(xs, r)


if __name__ == "__main__":
    from w33_board import build
    pts, line_pts, line_pt_mask, point_lines, cover, pair_line = build()
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    cap = int(sys.argv[2]) if len(sys.argv) > 2 else 2 * 10**7
    tcap = float(sys.argv[3]) if len(sys.argv) > 3 else 120.0
    for ch in ("min", "first"):
        cnt, nodes, dt, status, _ = count_blocking_sets(
            n, line_pts, line_pt_mask, cover, node_cap=cap, time_cap=tcap, choice=ch)
        print(f"s={n} choice={ch:5s} count={cnt} nodes={nodes} sec={dt:.2f} status={status}")
