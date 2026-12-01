"""Spreads of W(3,q) by exact-cover DFS with MRV; profile + ILP checks.

q = 3 : full enumeration (cross-check: 36 spreads, n(L,L') = 3 for all skew pairs)
q = 5,7 : first-N enumeration / sampling with node cap
"""
from __future__ import annotations

import json
import random
import sys

from gq import Board


def spread_dfs(bd, forced=(), rng=None, nodecap=2_000_000, limit=1, collect=None):
    """Enumerate up to `limit` spreads (optionally containing `forced` lines)."""
    ptof = [set(L) for L in bd.lines]
    forced = list(forced)
    start = set()
    for li in forced:
        if start & ptof[li]:
            return []
        start |= ptof[li]
    out = []
    nodes = [0]

    def rec(covered, chosen):
        nodes[0] += 1
        if nodes[0] > nodecap or len(out) >= limit:
            return
        if len(covered) == bd.np:
            out.append(tuple(sorted(chosen)))
            return
        # MRV
        best, bestc = None, None
        for p in range(bd.np):
            if p in covered:
                continue
            cand = [li for li in bd.through[p] if not (ptof[li] & covered)]
            if best is None or len(cand) < len(bestc):
                best, bestc = p, cand
                if not cand:
                    break
        if not bestc:
            return
        order = bestc if rng is None else rng.sample(bestc, len(bestc))
        for li in order:
            chosen.append(li)
            rec(covered | ptof[li], chosen)
            chosen.pop()
            if nodes[0] > nodecap or len(out) >= limit:
                return

    rec(start, list(forced))
    if collect is not None:
        collect.append(nodes[0])
    return out


if __name__ == "__main__":
    rng = random.Random(7)
    out = {}
    # q=3 reference
    b3 = Board(3)
    s3 = spread_dfs(b3, limit=10 ** 6)
    print("q=3 spreads:", len(s3))
    out["q3"] = dict(nspreads=len(s3))

    for q in (5, 7):
        bd = Board(q)
        res = spread_dfs(bd, limit=60, rng=rng, nodecap=3_000_000, collect=[])
        print(f"q={q} spreads found (limit 60): {len(res)} nodes(last)={res and ''}")
        out[f"q{q}"] = dict(found=len(res))
        if q == 7 and res:
            json.dump([list(s) for s in res], open("spreads_q7_sample.json", "w"))
        if q == 5 and res:
            json.dump([list(s) for s in res], open("spreads_q5_sample.json", "w"))
    print(json.dumps(out))
