"""Approach (B): direct enumeration of line-free k-sets by a superset search.

Grow a set in increasing point order; reject a partial set as soon as it
contains a full line (only the 4 lines through the newly added point can
become complete).  Count the sets of size exactly k.

A node cap / time cap is enforced: the number of line-free d-sets explodes
long before d = 27, so k = 27..30 cannot be certified this way.  The module
reports how far the search got (max depth reached, nodes used).
"""
import sys
import time

sys.setrecursionlimit(10000)


class Cap(Exception):
    pass


def count_linefree_direct(k, line_pts, line_pt_mask, point_lines,
                          node_cap=2 * 10**7, time_cap=30.0):
    t0 = time.perf_counter()
    nodes = 0
    maxdepth = 0
    full = 1 << 40

    def rec(mask, last, depth):
        nonlocal nodes, maxdepth
        nodes += 1
        if depth > maxdepth:
            maxdepth = depth
        if nodes > node_cap:
            raise Cap("nodes")
        if (nodes & 8191) == 0 and time.perf_counter() - t0 > time_cap:
            raise Cap("time")
        if depth == k:
            return 1
        total = 0
        for p in range(last + 1, 40):
            b = 1 << p
            m2 = mask | b
            ok = True
            for l in point_lines[p]:
                if line_pt_mask[l] & ~m2 == 0:   # line completed
                    ok = False
                    break
            if ok:
                total += rec(m2, p, depth + 1)
        return total

    try:
        cnt = rec(0, -1, 0)
        status = "ok"
    except Cap as e:
        cnt, status = None, "cap:" + str(e)
    return cnt, nodes, maxdepth, time.perf_counter() - t0, status


if __name__ == "__main__":
    from w33_board import build
    pts, line_pts, line_pt_mask, point_lines, cover, pair_line = build()
    ks = [int(x) for x in sys.argv[1:]] or [30, 29, 28, 27]
    for k in ks:
        cnt, nodes, md, dt, st = count_linefree_direct(
            k, line_pts, line_pt_mask, point_lines, node_cap=2 * 10**7, time_cap=30.0)
        print(f"B k={k:2d} count={cnt} nodes={nodes} maxdepth={md} sec={dt:.2f} status={st}")
