"""WalkSAT-style min-conflicts for m-ovoids (size is implied by the line constraints)."""
import random


def walksat_m_ovoid(w, m, iters=200000, seed=0, noise=0.25):
    rng = random.Random(seed)
    n = w.n
    nlines = len(w.lines)
    lines = w.lines
    lines_at = w.lines_at
    T = [False] * n
    cnt = [0] * nlines
    cost = 0
    for L in range(nlines):
        cost += m * m
    for it in range(iters):
        # collect violated lines cheaply: scan with wraparound
        L = rng.randrange(nlines)
        tries = 0
        while cnt[L] == m:
            L = rng.randrange(nlines)
            tries += 1
            if tries > 200:
                break
        if cnt[L] == m:
            # recompute exact cost; if zero we are done
            cost = sum((c - m) ** 2 for c in cnt)
            if cost == 0:
                return [i for i in range(n) if T[i]], 0
            continue
        pts = lines[L]
        if cnt[L] < m:
            cands = [p for p in pts if not T[p]]
            if not cands:
                continue
            if rng.random() < noise:
                p = cands[rng.randrange(len(cands))]
            else:
                best, bp = None, None
                for p in cands:
                    d = 0
                    for LL in lines_at[p]:
                        c = cnt[LL]
                        d += (c + 1 - m) ** 2 - (c - m) ** 2
                    if best is None or d < best:
                        best, bp = d, p
                p = bp
            T[p] = True
            for LL in lines_at[p]:
                cnt[LL] += 1
        else:
            cands = [p for p in pts if T[p]]
            if not cands:
                continue
            if rng.random() < noise:
                p = cands[rng.randrange(len(cands))]
            else:
                best, bp = None, None
                for p in cands:
                    d = 0
                    for LL in lines_at[p]:
                        c = cnt[LL]
                        d += (c - 1 - m) ** 2 - (c - m) ** 2
                    if best is None or d < best:
                        best, bp = d, p
                p = bp
            T[p] = False
            for LL in lines_at[p]:
                cnt[LL] -= 1
    cost = sum((c - m) ** 2 for c in cnt)
    return [i for i in range(n) if T[i]], cost
