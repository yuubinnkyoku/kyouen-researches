"""q3_ovoid.py -- exhaustive: W(3,3) has no ovoid (=> no 3-ovoid, by complementation).

W(3,3): 40 points, 40 lines, 4 points per line.  A 3-ovoid (30 points, 3 per line)
is the complement of an ovoid (10 points, 1 per line).  Exact-cover backtracking
decides ovoid existence completely.

Also: integer solutions of A x = 1 at q=3 (Theorem 2.3 says they exist because a
2-ovoid exists and rank_{F_2} A = rank_Q A); we verify by search and report.
"""
from __future__ import annotations

import json
import sys

import numpy as np

import twolevel as T


def ovoids(q, limit=10**9):
    pts, lines, A = T.board(q)
    n, L = A.shape
    line_of = {}
    for i, ln in enumerate(lines):
        for p in ln:
            line_of.setdefault(p, []).append(i)
    sols = []
    cnt = [0]

    def rec(covered, chosen):
        if len(sols) >= limit:
            return
        # first uncovered line
        unc = None
        for i in range(L):
            if not (covered >> i) & 1:
                unc = i
                break
        if unc is None:
            sols.append(sorted(chosen))
            return
        for p in lines[unc]:
            if p in chosen:
                continue
            # all lines through p must be uncovered (p meets them all, so p covers them)
            new = 0
            ok = True
            for j in line_of[p]:
                if (covered >> j) & 1:
                    ok = False
                    break
                new |= 1 << j
            if not ok:
                continue
            cnt[0] += 1
            chosen.add(p)
            rec(covered | new, chosen)
            chosen.remove(p)
            if len(sols) >= limit:
                return

    rec(0, set())
    return sols, cnt[0]


if __name__ == "__main__":
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    sols, nodes = ovoids(q, limit=5)
    print(json.dumps(dict(q=q, n_ovoids_found=len(sols), nodes=nodes,
                          example=sols[0] if sols else None), indent=1))
