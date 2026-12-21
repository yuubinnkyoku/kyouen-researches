"""Heuristic maximum independent set for a level-union (fast lower bounds).

Randomised greedy + plateau/tabu swaps.  Used to see quickly whether an independent
set of the cap size 8|A| exists, before/independently of the exact ILP.
"""
import sys
import random
import time
from lvl4lib import HGraph


def greedy_mis(sub_adj, order):
    n = len(sub_adj)
    blocked = 0
    chosen = []
    for v in order:
        if not ((blocked >> v) & 1):
            chosen.append(v)
            blocked |= (1 << v) | sub_adj[v]
    return chosen


def local_search(sub_adj, seconds=20.0, seed=0, target=None):
    n = len(sub_adj)
    rng = random.Random(seed)
    best, best_set = 0, []
    t_end = time.time() + seconds
    while time.time() < t_end:
        order = list(range(n))
        rng.shuffle(order)
        S = set(greedy_mis(sub_adj, order))
        improved = True
        while improved and time.time() < t_end:
            improved = False
            # try (2,1): add two vertices that together block exactly one member
            for _ in range(4 * n):
                v = rng.randrange(n)
                if v in S:
                    continue
                conf = [u for u in S if (sub_adj[v] >> u) & 1]
                if not conf:
                    S.add(v)
                    improved = True
                elif len(conf) == 1:
                    S.discard(conf[0])
                    S.add(v)
                    improved = True
                else:
                    # try to add v and w if their joint conflicts are small
                    w = rng.randrange(n)
                    if w in S or w == v or ((sub_adj[v] >> w) & 1):
                        continue
                    conf2 = set(conf)
                    conf2 |= {u for u in S if (sub_adj[w] >> u) & 1}
                    if len(conf2) <= 1:
                        for u in conf2:
                            S.discard(u)
                        S.add(v)
                        S.add(w)
                        improved = True
                if len(S) > best:
                    best, best_set = len(S), sorted(S)
                    if target is not None and best >= target:
                        return best, best_set
    return best, best_set


if __name__ == "__main__":
    A = tuple(int(x) for x in sys.argv[1].split(","))
    secs = float(sys.argv[2]) if len(sys.argv) > 2 else 20.0
    H = HGraph(7)
    keep, sub_adj = H.sub(A)
    target = 8 * len(A)
    t0 = time.time()
    best, S = local_search(sub_adj, seconds=secs, seed=12345, target=target)
    ok = all(not ((sub_adj[S[a]] >> S[b]) & 1)
             for a in range(len(S)) for b in range(a + 1, len(S)))
    lv = {}
    for k in S:
        t = H.vs[keep[k]][0]
        lv[t] = lv.get(t, 0) + 1
    print(f"A={A} heuristic MIS size={best} (cap {target}) independent={ok} "
          f"per-level={lv} {time.time()-t0:.1f}s")
