"""Min-conflicts local search for m-ovoids / m-covers (heuristic, witness-only).

cost(S) = sum over groups g | |S cap contents(g)| - m |   (0 iff S is an m-ovoid)

At every step a *violated* group is chosen at random; if it has too many chosen
objects one is removed, if too few one is added (random walk with probability
`walk`).  No weight constraint is imposed: |S| = m(q^2+1) follows automatically
from a zero-cost state.  A success is a self-certifying witness (it is always
re-verified against the incidence matrix); a failure proves nothing.
"""
from __future__ import annotations
import random
import time


def min_conflicts(contents, chosen_groups, m, steps=2_000_000, restarts=10,
                  seed=0, walk=0.05):
    """contents[g]      = chosen objects in group g
       chosen_groups[k] = groups containing object k"""
    rng = random.Random(seed)
    nobj = len(chosen_groups)
    ng = len(contents)
    t_start = time.perf_counter()
    best_cost = None
    best = None
    for r in range(restarts):
        x = [0] * nobj
        cnt = [0] * ng
        # random start: pick one object per group at random-ish, then scramble
        S = []
        for g in range(ng):
            if rng.random() < m / max(1, len(contents[g])):
                p = rng.choice(contents[g])
                if not x[p]:
                    x[p] = 1
                    S.append(p)
                    for h in chosen_groups[p]:
                        cnt[h] += 1
        for p in S:
            cnt_p = chosen_groups[p]
        cost = sum(abs(c - m) for c in cnt)
        for step in range(steps):
            if cost == 0:
                return {"found": True, "support": sorted(i for i in range(nobj) if x[i]),
                        "seconds": time.perf_counter() - t_start, "restart": r}
            bad = [g for g in range(ng) if cnt[g] != m]
            if not bad:
                break
            if rng.random() < walk or not bad:
                g = rng.randrange(ng)
            else:
                g = rng.choice(bad)
            if cnt[g] > m:
                cand = [p for p in contents[g] if x[p]]
                if not cand:
                    continue
                p = rng.choice(cand)
                x[p] = 0
                for h in chosen_groups[p]:
                    cnt[h] -= 1
            elif cnt[g] < m:
                cand = [p for p in contents[g] if not x[p]]
                if not cand:
                    continue
                p = rng.choice(cand)
                x[p] = 1
                for h in chosen_groups[p]:
                    cnt[h] += 1
            else:
                continue
            cost = sum(abs(c - m) for c in cnt)
            if best_cost is None or cost < best_cost:
                best_cost, best = cost, sorted(i for i in range(nobj) if x[i])
    return {"found": False, "best_cost": best_cost, "best_partial": best,
            "seconds": time.perf_counter() - t_start}
