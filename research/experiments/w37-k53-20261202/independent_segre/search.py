"""Min-conflicts search for an m-ovoid of W(3,q).

State: a set S of size m(q^2+1).  Cost:  sum_L |c_L - m|  (0 iff S is an m-ovoid).
Moves: swap one point out / one point in (min-conflicts + random walk).
"""
from __future__ import annotations

import json
import random
import sys
import time

from gq import Board


def search(q, m, seconds=60.0, seed=0, verbose=True):
    rng = random.Random(seed)
    b = Board(q)
    N = m * (q * q + 1)
    assert N <= b.np
    through = b.through
    nl = b.nl

    def cost(c):
        return sum(abs(x - m) for x in c)

    best = None
    best_cost = 10 ** 9
    t0 = time.time()
    restarts = 0
    while time.time() - t0 < seconds:
        restarts += 1
        S = set(rng.sample(range(b.np), N))
        c = [0] * nl
        for p in S:
            for li in through[p]:
                c[li] += 1
        cur = cost(c)
        stall = 0
        while cur > 0 and time.time() - t0 < seconds:
            # pick a violated line
            bad = [li for li in range(nl) if c[li] != m]
            li = rng.choice(bad)
            L = b.lines[li]
            if c[li] > m:
                # remove a point of S on L
                outs = [p for p in L if p in S]
                if rng.random() < 0.15:
                    p = rng.choice(list(S))
                else:
                    p = rng.choice(outs)
                ins_pool = [p for p in range(b.np) if p not in S]
                if rng.random() < 0.15:
                    Q = rng.choice(ins_pool)
                else:
                    # prefer a point on a line with count < m
                    low = [j for j in range(nl) if c[j] < m]
                    cand = set()
                    for j in low[: max(1, len(low))]:
                        cand |= set(b.lines[j])
                    cand = [p for p in cand if p not in S]
                    Q = rng.choice(cand) if cand else rng.choice(ins_pool)
            else:
                # add a point of L not in S, drop one elsewhere
                ins = [p for p in L if p not in S]
                Q = rng.choice(ins)
                high = [j for j in range(nl) if c[j] > m]
                cand = set()
                for j in high:
                    cand |= {p for p in b.lines[j] if p in S}
                cand = list(cand)
                if cand and rng.random() > 0.15:
                    p = rng.choice(cand)
                else:
                    p = rng.choice(list(S))
            if p == Q:
                continue
            d = 0
            for j in through[p]:
                d += abs(c[j] - 1 - m) - abs(c[j] - m)
            for j in through[p]:
                c[j] -= 1
            for j in through[Q]:
                d += abs(c[j] + 1 - m) - abs(c[j] - m)
            for j in through[Q]:
                c[j] += 1
            S.discard(p)
            S.add(Q)
            cur += d
            if cur < best_cost:
                best_cost, best = cur, sorted(S)
                stall = 0
            else:
                stall += 1
            if verbose and restarts == 1 and stall % 20000 == 0:
                print(f"  q={q} m={m} cost={cur} best={best_cost} t={time.time()-t0:.1f}", flush=True)
        if best_cost == 0:
            ok = b.is_movoid(best, m)
            assert ok, "internal error"
            return {"q": q, "m": m, "size": len(best), "restarts": restarts,
                    "seconds": round(time.time() - t0, 2), "points": best}
    return {"q": q, "m": m, "size": None, "restarts": restarts,
            "seconds": round(time.time() - t0, 2), "best_cost": best_cost,
            "points": best}


if __name__ == "__main__":
    q = int(sys.argv[1])
    m = int(sys.argv[2])
    secs = float(sys.argv[3]) if len(sys.argv) > 3 else 60.0
    out = sys.argv[4] if len(sys.argv) > 4 else None
    res = search(q, m, secs)
    print(json.dumps({k: v for k, v in res.items() if k != "points"}))
    if out:
        with open(out, "w") as f:
            json.dump(res, f)
        print("wrote", out)
