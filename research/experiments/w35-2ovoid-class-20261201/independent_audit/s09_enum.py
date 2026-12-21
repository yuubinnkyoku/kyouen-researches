"""Simple, self-evidently correct constant-intersection enumerator.

State = partial assignment (1 = in S, 0 = out of S, -1 = undecided).  At every
node the line counts are recomputed from scratch, a still-unsatisfied line with
the fewest undecided points is selected, and every possible choice of the
`t - count` points needed to complete that line is tried.  Each solution is
produced exactly once because the branch fixes the whole intersection of the
chosen line with S.

Used by s13_verify_counts.py; validated against brute force (doily, rook, cube,
PG(2,2), AG(2,2)) and against the GF(2)-kernel method (W(3,3) t=2 = 432).
"""
from __future__ import annotations

import itertools
import time


def enumerate_sets(npoints, blocks, t, size, budget_s=600.0):
    assign = [-1] * npoints
    nb = len(blocks)
    sols: list[list[int]] = []
    nodes = 0
    t0 = time.time()
    timed = False

    def counts():
        cin = [0] * nb
        cfree = [0] * nb
        for li in range(nb):
            for p in blocks[li]:
                a = assign[p]
                if a == 1:
                    cin[li] += 1
                elif a == -1:
                    cfree[li] += 1
        return cin, cfree

    def rec():
        nonlocal nodes, timed
        nodes += 1
        if nodes % 500 == 0 and time.time() - t0 > budget_s:
            timed = True
            return
        cin, cfree = counts()
        ones = 0
        frees = 0
        for a in assign:
            if a == 1:
                ones += 1
            elif a == -1:
                frees += 1
        if ones > size or ones + frees < size:
            return
        best = -1
        bestf = 10 ** 9
        for li in range(nb):
            if cin[li] > t:
                return
            need = t - cin[li]
            if need == 0:
                continue
            if cfree[li] < need:
                return
            if cfree[li] < bestf:
                bestf = cfree[li]
                best = li
        if best < 0:
            sols.append([i for i in range(npoints) if assign[i] == 1])
            return
        need = t - cin[best]
        free_pts = [p for p in blocks[best] if assign[p] == -1]
        for combo in itertools.combinations(free_pts, need):
            cs = set(combo)
            for p in free_pts:
                assign[p] = 1 if p in cs else 0
            rec()
            for p in free_pts:
                assign[p] = -1
            if timed:
                return

    rec()
    return sols, nodes, timed


def spectrum(npoints, k, blocks, budget_s=600.0):
    out = {}
    for t in range(0, k + 1):
        if (t * npoints) % k != 0:
            out[str(t)] = {"count": 0, "complete": True,
                           "reason": "size t*v/k not integral"}
            continue
        size = t * npoints // k
        sols, nodes, timed = enumerate_sets(npoints, blocks, t, size, budget_s)
        out[str(t)] = {
            "count": len(sols),
            "size": size,
            "nodes": nodes,
            "complete": not timed,
            "sizes_ok": all(len(s) == size for s in sols),
            "example": sols[0] if sols else None,
        }
    return out
