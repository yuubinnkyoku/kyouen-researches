"""pyref.py -- slow, obviously-correct reference enumerator, deliberately using a
DIFFERENT search tree from search.c:

  * branching is on the lowest-indexed unassigned POINT (IN then OUT), not on a line;
  * propagation is a full rescan to a fixpoint, not an incremental queue;
  * everything is plain Python with sets, no bit tricks.

Used only to validate search.c on small geometries (W(3,3) and W(3,5)).

Usage: python pyref.py data/w3_3.inc 2 [--max-sol N] [--time S]
"""

import argparse
import sys
import time


def load(fn):
    tok = open(fn).read().split()
    NP, NL, LSZ = int(tok[0]), int(tok[1]), int(tok[2])
    v = list(map(int, tok[3:]))
    lines = [v[i * LSZ:(i + 1) * LSZ] for i in range(NL)]
    plines = [[] for _ in range(NP)]
    for li, L in enumerate(lines):
        for p in L:
            plines[li] = plines[li]
            plines[p].append(li)
    return NP, NL, LSZ, lines, plines


def solve(NP, lines, plines, M, maxsol, tlimit):
    NL = len(lines)
    val = [-1] * NP
    sols = []
    nodes = 0
    t0 = time.time()

    def propagate():
        changed = True
        while changed:
            changed = False
            for L in lines:
                ic = 0
                free = []
                for q in L:
                    if val[q] == 1:
                        ic += 1
                    elif val[q] < 0:
                        free.append(q)
                if ic > M or len(free) < M - ic:
                    return False
                if M - ic == 0 and free:
                    for q in free:
                        val[q] = 0
                    changed = True
                elif len(free) == M - ic and free:
                    for q in free:
                        val[q] = 1
                    changed = True
                if changed:
                    break            # rescan from scratch: simple + safe
        return True

    def dfs():
        nonlocal nodes
        nodes += 1
        if time.time() - t0 > tlimit:
            raise TimeoutError
        if not propagate():
            return
        if all(val[p] >= 0 for p in range(NP)):
            if sum(1 for p in range(NP) if val[p] == 1) == M * (NP // len(lines[0])):
                sols.append(tuple(p for p in range(NP) if val[p] == 1))
            return
        p = next(p for p in range(NP) if val[p] < 0)
        for v in (1, 0):
            saved = val[:]
            val[p] = v
            dfs()
            val[:] = saved
            if maxsol and len(sols) >= maxsol:
                return

    try:
        dfs()
        complete = True
    except TimeoutError:
        complete = False
    return sols, nodes, complete


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("geom")
    ap.add_argument("M", type=int)
    ap.add_argument("--max-sol", type=int, default=0)
    ap.add_argument("--time", type=float, default=3600.0)
    a = ap.parse_args()
    NP, NL, LSZ, lines, plines = load(a.geom)
    t0 = time.time()
    sols, nodes, complete = solve(NP, lines, plines, a.M, a.max_sol, a.time)
    print(f"pyref: NP={NP} NL={NL} LSZ={LSZ} M={a.M} nodes={nodes} "
          f"solutions={len(sols)} complete={complete} seconds={time.time()-t0:.2f}")
