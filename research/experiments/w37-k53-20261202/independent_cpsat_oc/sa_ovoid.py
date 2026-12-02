"""Spread-based simulated annealing / min-conflicts for m-ovoids of W(3,q).

A spread of W(3,q) is q^2+1 pairwise skew lines covering all points.  Every
m-ovoid meets each spread line in exactly m points, so a point set can be
encoded as (for each spread class) a choice of an m-subset of the q+1 points
on that spread line.  This keeps the spread lines automatically correct and
makes cost evaluation cheap: one move touches 2q lines.

Cost = sum over all lines of |m - |S cap L||.  Cost 0 <=> m-ovoid.
"""
import argparse
import json
import math
import random
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(q):
    d = json.loads((HERE / f"board_q{q}.json").read_text())
    return [tuple(p) for p in d["points"]], [tuple(L) for L in d["lines"]]


def greedy_spread(n, lines, rng=None, tries=1):
    """Exact-cover DFS for a spread (partition of the point set into skew
    lines).  Always take the first uncovered point and try each line through
    it: this is complete backtracking, so it always finds a spread (they exist
    for every q)."""
    pol = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for u in L:
            pol[u].append(li)
    covered = [False] * n
    chosen = []

    def rec():
        u = next((i for i in range(n) if not covered[i]), None)
        if u is None:
            return len(chosen) == n // (len(lines[0]))
        for li in pol[u]:
            L = lines[li]
            if any(covered[x] for x in L):
                continue
            for x in L:
                covered[x] = True
            chosen.append(L)
            if rec():
                return True
            chosen.pop()
            for x in L:
                covered[x] = False
        return False

    import sys
    sys.setrecursionlimit(10000)
    assert rec(), "no spread found"
    for a in range(len(chosen)):
        for b in range(a + 1, len(chosen)):
            assert not (set(chosen[a]) & set(chosen[b])), "not skew"
    return chosen


def run(q, m, seed, seconds, out, temp0=2.0, window=50000):
    pts, lines = load(q)
    n, nl = len(pts), len(lines)
    rng = random.Random(seed)
    spread = greedy_spread(n, lines, rng)
    assert len(spread) == q * q + 1, len(spread)
    pol = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for u in L:
            pol[u].append(li)
    assert all(len(v) == q + 1 for v in pol)
    classes = [list(L) for L in spread]
    sl_id = []
    for i, L in enumerate(spread):
        sl_id.append(lines.index(L))
    assert len(set(sl_id)) == len(sl_id)

    t_start = time.time()
    iters = 0
    attempt = 0
    best_seen = 10 ** 9
    while time.time() - t_start < seconds:
        attempt += 1
        chosen = [set(rng.sample(C, m)) for C in classes]
        cnt = [0] * nl
        for T in chosen:
            for u in T:
                for li in pol[u]:
                    cnt[li] += 1
        cost = sum(abs(m - c) for c in cnt)
        for it in range(10 ** 9):
            iters += 1
            if cost < best_seen:
                best_seen = cost
            if cost == 0:
                S = sorted(u for T in chosen for u in T)
                dt = time.time() - t_start
                res = {"q": q, "m": m, "seed": seed, "status": "FOUND",
                       "size": len(S), "points": S, "iters": iters,
                       "attempt": attempt, "seconds": dt}
                (HERE / out).write_text(json.dumps(res, indent=1))
                print(f"FOUND q={q} m={m} seed={seed} size={len(S)} "
                      f"attempt={attempt} iters={iters} {dt:.1f}s", flush=True)
                return res
            if it % 20000 == 0 and time.time() - t_start > seconds:
                break
            i = rng.randrange(len(classes))
            T = chosen[i]
            C = classes[i]
            a = rng.choice(list(T))
            b = C[rng.randrange(len(C))]
            while b in T:
                b = C[rng.randrange(len(C))]
            sl = sl_id[i]
            aff = [li for li in pol[a] if li != sl] + \
                  [li for li in pol[b] if li != sl]
            before = 0
            for li in aff:
                before += abs(m - cnt[li])
            for li in pol[a]:
                if li != sl:
                    cnt[li] -= 1
            for li in pol[b]:
                if li != sl:
                    cnt[li] += 1
            after = 0
            for li in aff:
                after += abs(m - cnt[li])
            delta = after - before
            temp = temp0 * (1.0 - (it % window) / window) + 1e-9
            if delta <= 0 or rng.random() < math.exp(-delta / temp):
                T.discard(a)
                T.add(b)
                cost += delta
            else:
                for li in pol[a]:
                    if li != sl:
                        cnt[li] += 1
                for li in pol[b]:
                    if li != sl:
                        cnt[li] -= 1
    res = {"q": q, "m": m, "seed": seed, "status": "NOT_FOUND",
           "iters": iters, "attempts": attempt, "best_cost": best_seen,
           "seconds": time.time() - t_start, "spread_size": len(spread)}
    (HERE / out).write_text(json.dumps(res, indent=1))
    print(f"NOT_FOUND q={q} m={m} seed={seed} iters={iters} "
          f"attempts={attempt} best_cost={best_seen}", flush=True)
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--m", type=int, default=3)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--seconds", type=float, default=600)
    ap.add_argument("--out", default="sa_result.json")
    ap.add_argument("--temp", type=float, default=2.0)
    a = ap.parse_args()
    run(a.q, a.m, a.seed, a.seconds, a.out, a.temp)
