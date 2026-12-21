"""直線側 m-cover（= Q(4,q) の m-ovoid）の局所探索。

y ∈ {0,1}^lines, 目標 Aᵀ y = m·1。コスト = Σ_p (d(p) − m)²。
swap（1 本抜いて 1 本入れる）で降下 + 焼きなまし + 再開始。
"""
import json
import random
import sys
import time

import numpy as np

import geom


def run(q, m, seconds=240.0, seed=0, target_cost=0):
    pts, lines, A = geom.incidence(q)
    P, L = len(pts), len(lines)
    inc = [[p for p in range(P) if A[i][p]] for i in range(L)]  # line -> points
    k = m * (q * q + 1)
    rng = random.Random(seed)
    best = None
    t0 = time.time()
    restarts = 0
    while time.time() - t0 < seconds:
        restarts += 1
        chosen = set(rng.sample(range(L), k))
        d = [0] * P
        for l in chosen:
            for p in inc[l]:
                d[p] += 1
        cost = sum((x - m) ** 2 for x in d)
        T = 2.0
        stall = 0
        while time.time() - t0 < seconds:
            out = rng.choice(tuple(chosen))
            inn = rng.randrange(L)
            if inn in chosen:
                continue
            delta = 0
            for p in inc[out]:
                delta += (d[p] - 1 - m) ** 2 - (d[p] - m) ** 2
            for p in inc[inn]:
                cur = d[p] - 1 if p in inc[out] else d[p]
                delta += (cur + 1 - m) ** 2 - (cur - m) ** 2
            if delta <= 0 or rng.random() < pow(2.718, -delta / T):
                chosen.discard(out)
                chosen.add(inn)
                for p in inc[out]:
                    d[p] -= 1
                for p in inc[inn]:
                    d[p] += 1
                cost += delta
                stall = 0 if delta < 0 else stall + 1
            else:
                stall += 1
            if cost <= target_cost:
                y = [1 if i in chosen else 0 for i in range(L)]
                ok = all(sum(A[i][p] * y[i] for i in range(L)) == m for p in range(P))
                return {
                    "q": q, "m": m, "found": True, "verified": bool(ok),
                    "weight": int(sum(y)), "seconds": round(time.time() - t0, 2),
                    "restarts": restarts, "y": y,
                }
            if best is None or cost < best[0]:
                best = (cost, sorted(chosen))
            T = max(0.05, T * 0.9999)
    y = [1 if i in set(best[1]) else 0 for i in range(L)]
    ok = all(sum(A[i][p] * y[i] for i in range(L)) == m for p in range(P))
    return {
        "q": q, "m": m, "found": False, "verified": bool(ok), "weight": int(sum(y)),
        "best_cost": best[0] if best else None, "seconds": round(time.time() - t0, 2),
        "restarts": restarts, "y": None,
    }


if __name__ == "__main__":
    q = int(sys.argv[1])
    m = int(sys.argv[2])
    secs = float(sys.argv[3]) if len(sys.argv) > 3 else 240.0
    out = [run(q, m, secs, seed=s) for s in range(3)]
    print(json.dumps([{k: v for k, v in o.items() if k != "y"} for o in out], indent=1))
    for o in out:
        if o["found"]:
            print("WITNESS", json.dumps(o))
            break
