"""Replication of the parent's DFS (scripts/cis_ranks.py, solve_exact_t) on W(3,5).

Purpose: the item K1473 states two process numbers (t=1: 1,253 nodes / 0 solutions;
t=2: 375,389 nodes / 1 solution, ~114 s) that are recorded in NO artifact.  This
script re-runs the parent's own algorithm, with the parent's own board construction
and block/point ordering, and reports the node count at the first solution, so the
audit can say whether the quoted numbers are reproducible.

The algorithm below is a transcription of solve_exact_t / board_sp4 from
research/experiments/cis-constant-intersection-20261201/scripts/cis_ranks.py
(read-only use; copied here so that nothing outside this directory is touched).
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "dfs_replication.json"


def solve_exact_t(v, blocks, t, limit=200000, stop_after=None):
    nb = len(blocks)
    through = [[] for _ in range(v)]
    for bi, B in enumerate(blocks):
        for p in B:
            through[p].append(bi)
    sols = []
    nodes = 0

    def propagate(state, cnt):
        changed = True
        while changed:
            changed = False
            for bi, B in enumerate(blocks):
                c = cnt[bi]
                unknown = [p for p in B if state[p] < 0]
                if c > t or c + len(unknown) < t:
                    return False
                if c == t and unknown:
                    for p in unknown:
                        state[p] = 0
                    changed = True
                elif c + len(unknown) == t and unknown:
                    for p in unknown:
                        state[p] = 1
                        for bj in through[p]:
                            cnt[bj] += 1
                    changed = True
        return True

    def rec(state, cnt):
        nonlocal nodes
        nodes += 1
        if len(sols) >= limit:
            return
        if not propagate(state, cnt):
            return
        best, best_free = None, None
        for bi, B in enumerate(blocks):
            if cnt[bi] == t:
                continue
            free = [p for p in B if state[p] < 0]
            if not free:
                return
            if best_free is None or len(free) < len(best_free):
                best, best_free = bi, free
        if best is None:
            sols.append(tuple(p for p in range(v) if state[p] == 1))
            return
        import itertools

        for combo in itertools.combinations(best_free, t - cnt[best]):
            ns = state[:]
            nc = cnt[:]
            for p in combo:
                ns[p] = 1
                for bj in through[p]:
                    nc[bj] += 1
            rec(ns, nc)
            if len(sols) >= limit or (stop_after is not None and len(sols) >= stop_after):
                return

    rec([-1] * v, [0] * nb)
    return sols, nodes


def board_sp4(p):
    def B(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % p

    def canon(v):
        for x in v:
            if x % p:
                inv = pow(x, -1, p)
                return tuple((inv * y) % p for y in v)
        raise ValueError

    vecs = [
        (a, b, c, d)
        for a in range(p)
        for b in range(p)
        for c in range(p)
        for d in range(p)
        if (a, b, c, d) != (0, 0, 0, 0)
    ]
    pts = sorted({canon(v) for v in vecs})
    idx = {q: k for k, q in enumerate(pts)}
    blocks = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            if B(pts[i], pts[j]) != 0:
                continue
            span = set()
            for a in range(p):
                for b in range(p):
                    if (a, b) == (0, 0):
                        continue
                    span.add(canon(tuple((a * x + b * y) % p for x, y in zip(pts[i], pts[j]))))
            blocks.add(tuple(sorted(idx[q] for q in span)))
    return len(pts), sorted(blocks)


def main():
    t0 = time.time()
    v, blocks = board_sp4(5)
    build_s = time.time() - t0
    print(f"board built: v={v} b={len(blocks)} in {build_s:.1f}s", flush=True)
    out = {"v": v, "b": len(blocks), "build_seconds": round(build_s, 2)}
    for t, stop in ((1, None), (2, 1)):
        t1 = time.time()
        sols, nodes = solve_exact_t(v, blocks, t, limit=200000, stop_after=stop)
        dt = time.time() - t1
        out[f"t{t}"] = {"solutions_found": len(sols), "nodes": nodes, "seconds": round(dt, 2),
                        "stop_after": stop}
        print(f"t={t}: solutions={len(sols)} nodes={nodes} {dt:.1f}s", flush=True)
    out["total_seconds"] = round(time.time() - t0, 2)
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf8")
    print("wrote", OUT)


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
