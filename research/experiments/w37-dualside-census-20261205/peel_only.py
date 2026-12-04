"""spread 分割（互いに素な spread を剥がす）だけを測る。ノード上限つき。"""
import sys
import time

import geom


def find_spread(P, line_sets, avail, budget):
    st = {"nodes": 0}

    def rec(rem_pts, cand):
        st["nodes"] += 1
        if st["nodes"] > budget:
            raise TimeoutError
        if not rem_pts:
            return []
        best_c = None
        for p in rem_pts:
            c = [l for l in cand if p in line_sets[l]]
            if not c:
                return None
            if best_c is None or len(c) < len(best_c):
                best_c = c
        for l in best_c:
            nr = rem_pts - line_sets[l]
            keep = frozenset(x for x in cand if line_sets[x] <= nr)
            r = rec(nr, keep)
            if r is not None:
                return [l] + r
        return None

    try:
        s = rec(frozenset(range(P)), frozenset(avail))
        return s, st["nodes"], False
    except TimeoutError:
        return None, st["nodes"], True


def main(q, budget=200000):
    pts, lines, A = geom.incidence(q)
    P, L = len(pts), len(lines)
    line_sets = [frozenset(p for p in range(P) if A[i][p]) for i in range(L)]
    avail = frozenset(range(L))
    spreads = []
    while True:
        t = time.time()
        s, nodes, hit = find_spread(P, line_sets, avail, budget)
        print(
            f"  peel {len(spreads)}: found={s is not None} nodes={nodes} "
            f"budget_hit={hit} {time.time()-t:.1f}s",
            flush=True,
        )
        if s is None:
            break
        spreads.append(sorted(s))
        avail -= frozenset(s)
    print(f"q={q}: disjoint spreads = {len(spreads)} / {q+1}", flush=True)
    # 各 m について union が m-cover か検証
    At = [list(c) for c in zip(*A)]
    for m in range(1, len(spreads) + 1):
        y = [0] * L
        for s in spreads[:m]:
            for l in s:
                y[l] = 1
        ok = all(sum(At[p][l] * y[l] for l in range(L)) == m for p in range(P))
        print(f"  union of {m}: weight {sum(y)} verified_cover={ok}", flush=True)
    return spreads


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 200000)
