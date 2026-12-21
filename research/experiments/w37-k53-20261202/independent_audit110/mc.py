"""Min-conflicts search for m-ovoids / balanced partitions (faster than swap-SA)."""
import random
import numpy as np


def find_mc(G, m, iters=2_000_000, seed=0, noise=0.08, verbose=False):
    rng = random.Random(seed)
    n = G.n
    plines = G.inc()
    lines = G.lines
    target = m
    p = m / (G.q + 1.0)
    x = [rng.random() < p for _ in range(n)]
    cnt = [sum(1 for q_ in mem if x[q_]) for mem in lines]
    cost = sum((c - target) ** 2 for c in cnt)
    for it in range(iters):
        if cost == 0:
            break
        # random violated line
        for _try in range(200):
            L = rng.randrange(len(lines))
            if cnt[L] != target:
                break
        over = cnt[L] > target
        cand = [q_ for q_ in lines[L] if x[q_] == over]
        if not cand:
            continue
        best, bestd = None, None
        for q_ in cand:
            d = 0
            for M in plines[q_]:
                c = cnt[M]
                c2 = c - 1 if x[q_] else c + 1
                d += (c2 - target) ** 2 - (c - target) ** 2
            if bestd is None or d < bestd or (d == bestd and rng.random() < 0.5):
                best, bestd = q_, d
        if rng.random() < noise:
            best = cand[rng.randrange(len(cand))]
            bestd = 0
            for M in plines[best]:
                c = cnt[M]
                c2 = c - 1 if x[best] else c + 1
                bestd += (c2 - target) ** 2 - (c - target) ** 2
        for M in plines[best]:
            cnt[M] += -1 if x[best] else 1
        x[best] = not x[best]
        cost += bestd
        if verbose and it % 500000 == 0 and it:
            print("   it", it, "cost", cost, flush=True)
    return (np.array(x, dtype=np.int64) if cost == 0 else None), cost


def find_partition_mc(G, per_line, k, iters=2_000_000, seed=0, noise=0.08, verbose=False):
    rng = random.Random(seed)
    n = G.n
    plines = G.inc()
    labels = [rng.randrange(k) for _ in range(n)]
    cnt = [[0] * k for _ in G.lines]
    for p in range(n):
        lab = labels[p]
        for L in plines[p]:
            cnt[L][lab] += 1
    cost = sum((c - per_line) ** 2 for row in cnt for c in row)

    for it in range(iters):
        if cost == 0:
            break
        for _try in range(200):
            L = rng.randrange(len(G.lines))
            bad = [lab for lab in range(k) if cnt[L][lab] != per_line]
            if bad:
                break
        if not bad:
            continue
        lab = bad[rng.randrange(len(bad))]
        want = cnt[L][lab] > per_line
        cand = [p for p in G.lines[L] if (labels[p] == lab) == want and labels[p] != lab]
        if not cand:
            continue
        best, bestd = None, None
        for p in cand:
            old = labels[p]
            d = 0
            for M in plines[p]:
                row = cnt[M]
                a, b = row[old], row[lab]
                d += (a - 1 - per_line) ** 2 - (a - per_line) ** 2
                d += (b + 1 - per_line) ** 2 - (b - per_line) ** 2
            if bestd is None or d < bestd or (d == bestd and rng.random() < 0.5):
                best, bestd = p, d
        if rng.random() < noise:
            best = cand[rng.randrange(len(cand))]
            old = labels[best]
            bestd = 0
            for M in plines[best]:
                row = cnt[M]
                a, b = row[old], row[lab]
                bestd += (a - 1 - per_line) ** 2 - (a - per_line) ** 2
                bestd += (b + 1 - per_line) ** 2 - (b - per_line) ** 2
        old = labels[best]
        for M in plines[best]:
            cnt[M][old] -= 1
            cnt[M][lab] += 1
        labels[best] = lab
        cost += bestd
        if verbose and it % 500000 == 0 and it:
            print("   it", it, "cost", cost, flush=True)
    return (np.array(labels, dtype=np.int64) if cost == 0 else None), cost
