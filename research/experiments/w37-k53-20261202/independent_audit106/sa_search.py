"""Fast simulated-annealing search for m-ovoids (pure python inner loop)."""
import random


def sa_m_ovoid(w, m, iters=400000, seed=0, T0=2.0, T1=0.02):
    rng = random.Random(seed)
    q = w.q
    n = w.n
    nlines = len(w.lines)
    lines_at = w.lines_at
    target = m * (q * q + 1)
    T = set(rng.sample(range(n), target))
    Tb = [False] * n
    for p in T:
        Tb[p] = True
    cnt = [0] * nlines
    for p in T:
        for L in lines_at[p]:
            cnt[L] += 1
    cost = sum((c - m) ** 2 for c in cnt)
    best = (set(T), cost)
    for it in range(iters):
        if cost == 0:
            return sorted(T), 0
        temp = T0 * (T1 / T0) ** (it / iters)
        # pick a violating line, then a point on it (guided), else random
        if rng.random() < 0.7:
            L0 = rng.randrange(nlines)
            if cnt[L0] == m:
                L0 = rng.randrange(nlines)
            Lpts = w.lines[L0]
            p = Lpts[rng.randrange(len(Lpts))]
        else:
            p = rng.randrange(n)
        if Tb[p]:
            # remove p, add another random q not in T
            q = rng.randrange(n)
            if Tb[q]:
                continue
        else:
            q = p
            p = None
            # choose an element of T to remove
            lst = list(T)
            p = lst[rng.randrange(len(lst))]
        lp = lines_at[p]
        lq = lines_at[q]
        sp = set(lp)
        sq = set(lq)
        delta = 0
        for L in lp:
            if L in sq:
                continue
            c = cnt[L]
            delta += (c - 1 - m) ** 2 - (c - m) ** 2
        for L in lq:
            if L in sp:
                continue
            c = cnt[L]
            delta += (c + 1 - m) ** 2 - (c - m) ** 2
        if delta <= 0 or rng.random() < pow(2.718281828, -delta / temp):
            Tb[p] = False
            Tb[q] = True
            T.discard(p)
            T.add(q)
            for L in lp:
                if L in sq:
                    continue
                cnt[L] -= 1
            for L in lq:
                if L in sp:
                    continue
                cnt[L] += 1
            cost += delta
            if cost < best[1]:
                best = (set(T), cost)
    return sorted(best[0]), best[1]
