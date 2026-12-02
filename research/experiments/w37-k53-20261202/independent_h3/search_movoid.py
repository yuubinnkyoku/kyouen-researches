"""Min-conflicts / annealing search for an m-ovoid (each line exactly m points).

usage: python search_movoid.py q m seconds seed
Writes cache/movoid_q{q}_m{m}_s{seed}.npy (bool mask) and prints the best cost.
"""
import sys
import time

import numpy as np

import model


def search(q, m, seconds, seed, tries_max=100000):
    pts, lines, A = model.build(q)
    v = A.shape[1]
    K = m * (q * q + 1)
    rng = np.random.default_rng(seed)
    Af = A.astype(np.float64)
    best_global = None
    t0 = time.time()
    it = 0
    while time.time() - t0 < seconds:
        S = np.zeros(v, dtype=bool)
        S[rng.choice(v, K, replace=False)] = True
        k = Af[:, S].sum(1)
        cost = float(((k - m) ** 2).sum())
        T0, T1 = 3.0, 0.05
        for step in range(4000):
            if cost == 0:
                break
            p = np.flatnonzero(S)[rng.integers(K)]
            r = np.flatnonzero(~S)[rng.integers(v - K)]
            d = Af[:, r] - Af[:, p]
            cur = k - m
            dc = 2.0 * float(cur @ d) + float(d @ d)
            T = T0 * (T1 / T0) ** (step / 4000.0)
            if dc <= 0 or rng.random() < np.exp(-dc / T):
                S[p], S[r] = False, True
                k = k + d
                cost += dc
                it += 1
            if cost == 0:
                break
        if best_global is None or cost < best_global[0]:
            best_global = (cost, S.copy())
        if cost == 0:
            break
    cost, S = best_global
    np.save(f"cache/movoid_q{q}_m{m}_s{seed}.npy", S)
    print(f"q={q} m={m} seed={seed} best_cost={cost:g} found={cost==0} iters={it} "
          f"time={time.time()-t0:.1f}s")
    return cost == 0


if __name__ == "__main__":
    q, m, secs, seed = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    search(q, m, secs, seed)
