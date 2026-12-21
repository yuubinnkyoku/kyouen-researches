"""Fresh local search for m-ovoids / balanced partitions of W(3,q). Exact delta bookkeeping."""
import random
import numpy as np


def find_m_ovoid(G, m, iters=2_000_000, seed=0, T0=4.0, T1=0.02, verbose=False, x0=None):
    """x in {0,1}^n with |S cap L| = m for every line L  (|S| = m*(q^2+1))."""
    rng = random.Random(seed)
    n = G.n
    plines = G.inc()
    lines = G.lines
    target = m
    size = m * (G.q * G.q + 1)
    x = [False] * n
    if x0 is None:
        for p in rng.sample(range(n), size):
            x[p] = True
    else:
        for p in range(n):
            x[p] = bool(x0[p])
    cnt = [0] * len(lines)
    for L, mem in enumerate(lines):
        cnt[L] = sum(1 for p in mem if x[p])
    cost = sum((c - target) ** 2 for c in cnt)
    ones = [p for p in range(n) if x[p]]
    zeros = [p for p in range(n) if not x[p]]
    pos1 = {p: i for i, p in enumerate(ones)}
    pos0 = {p: i for i, p in enumerate(zeros)}
    for it in range(iters):
        if cost == 0:
            break
        T = T0 * (T1 / T0) ** (it / iters)
        p = ones[rng.randrange(len(ones))]
        r = zeros[rng.randrange(len(zeros))]
        d = 0
        for L in set(plines[p]) | set(plines[r]):
            c = cnt[L]
            c2 = c - (1 if x[p] and p in lines[L] else 0) + (1 if r in lines[L] else 0)
            d += (c2 - target) ** 2 - (c - target) ** 2
        if d <= 0 or rng.random() < pow(2.718281828, -d / T):
            for L in plines[p]:
                cnt[L] -= 1
            for L in plines[r]:
                cnt[L] += 1
            x[p] = False
            x[r] = True
            ones[pos1[p]] = r
            zeros[pos0[r]] = p
            pos1[r] = pos1.pop(p)
            pos0[p] = pos0.pop(r)
            cost += d
        if verbose and it % 500000 == 0 and it:
            print("  it", it, "cost", cost, flush=True)
    return (np.array(x, dtype=np.int64) if cost == 0 else None), cost


def find_partition(G, per_line, k, iters=2_000_000, seed=0, T0=6.0, T1=0.02,
                   labels0=None):
    """Label points 0..k-1 so that every line has exactly per_line of each label."""
    rng = random.Random(seed)
    n = G.n
    plines = G.inc()
    labels = ([int(v) for v in labels0] if labels0 is not None
              else [rng.randrange(k) for _ in range(n)])
    cnt = [[0] * k for _ in G.lines]
    for p in range(n):
        lab = labels[p]
        for L in plines[p]:
            cnt[L][lab] += 1
    cost = sum((c - per_line) ** 2 for row in cnt for c in row)
    for it in range(iters):
        if cost == 0:
            break
        T = T0 * (T1 / T0) ** (it / iters)
        p = rng.randrange(n)
        old = labels[p]
        new = rng.randrange(k - 1)
        if new >= old:
            new += 1
        d = 0
        for L in plines[p]:
            row = cnt[L]
            a, b = row[old], row[new]
            d += (a - 1 - per_line) ** 2 - (a - per_line) ** 2
            d += (b + 1 - per_line) ** 2 - (b - per_line) ** 2
        if d <= 0 or rng.random() < pow(2.718281828, -d / T):
            for L in plines[p]:
                cnt[L][old] -= 1
                cnt[L][new] += 1
            labels[p] = new
            cost += d
    return (np.array(labels, dtype=np.int64) if cost == 0 else None), cost
