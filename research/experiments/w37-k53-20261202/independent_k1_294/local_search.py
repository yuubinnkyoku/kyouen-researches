"""Local search for a large independent set of H' (294 points) / H'' (252).

The decision question is whether alpha(H') is 31 or 32; a 32-element independent
set of H' would give 33 chart points and a 34-point partial ovoid of W(3,7)
(K(1) >= 34), so it is worth attacking with a heuristic that is not tree search.

Method: bitmask greedy construction + iterated destroy-and-repair.
  * destroy: remove a few vertices of the current set (and, with probability
    1/2, the blockers of a random outside vertex; that is the plateau move);
  * repair: recompute the set of admissible vertices and add greedy candidates,
    cheapest (fewest admissible neighbours) first;
  * accept if the set does not shrink, keep the global best, restart from a
    fresh greedy set after `stall` non-improving rounds.
"""
from __future__ import annotations

import json
import random
import sys
import time


def load(path):
    """`path` holds the COMPLEMENT of H; return H's adjacency bitmasks."""
    with open(path, encoding="utf-8") as f:
        n, m = map(int, f.readline().split())
        ed = [tuple(int(x) for x in ln.split()) for ln in f if ln.strip()]
    assert len(ed) == m
    eset = set(ed)
    hadj = [0] * n
    for a in range(n):
        for b in range(a + 1, n):
            if (a, b) not in eset:
                hadj[a] |= 1 << b
                hadj[b] |= 1 << a
    return n, hadj


def blocked(S, hadj):
    b = 0
    m = S
    while m:
        v = (m & -m).bit_length() - 1
        m &= m - 1
        b |= hadj[v]
    return b


def greedy(n, hadj, rng, mode):
    mask = (1 << n) - 1
    idx = list(range(n))
    if mode == "deg":
        idx.sort(key=lambda v: hadj[v].bit_count())
    else:
        rng.shuffle(idx)
    S = 0
    for v in idx:
        if not ((S | blocked(S, hadj)) >> v) & 1:
            S |= 1 << v
    return S


def repair(S, hadj, n, rng):
    mask = (1 << n) - 1
    while True:
        free = mask & ~S & ~blocked(S, hadj)
        if not free:
            return S
        bestv, bestc = -1, 1 << 30
        m = free
        while m:
            v = (m & -m).bit_length() - 1
            m &= m - 1
            c = (hadj[v] & free).bit_count()
            if c < bestc:
                bestv, bestc = v, c
        if bestv < 0:
            return S
        S |= 1 << bestv


def local_search(n, hadj, secs, seed=0, target=None):
    rng = random.Random(seed)
    best, rounds = 0, 0
    t0 = time.time()
    while time.time() - t0 < secs:
        rounds += 1
        cur = greedy(n, hadj, rng, "deg" if rounds % 2 else "rand")
        stall = 0
        while time.time() - t0 < secs:
            k = cur.bit_count()
            if k > best:
                best = k
                print(json.dumps({"event": "improve", "size": k,
                                  "seconds": round(time.time() - t0, 2),
                                  "set": [i for i in range(n) if (cur >> i) & 1]}), flush=True)
                if target and best >= target:
                    return best, cur, rounds
            members = [i for i in range(n) if (cur >> i) & 1]
            rng.shuffle(members)
            newS = cur
            for v in members[: rng.choice((1, 1, 2, 2, 3, 4))]:
                newS &= ~(1 << v)
            if rng.random() < 0.5:
                outside = [i for i in range(n) if not ((cur >> i) & 1)]
                u = rng.choice(outside)
                newS &= ~hadj[u]                      # plateau move
            newS = repair(newS, hadj, n, rng)
            k2 = newS.bit_count()
            if k2 >= k:
                stall = 0 if k2 > k else stall + 1
                cur = newS
            else:
                stall += 1
            if stall > 300:
                break
    return best, 0, rounds


def main():
    graph = sys.argv[1] if len(sys.argv) > 1 else "G294q7.txt"
    secs = float(sys.argv[2]) if len(sys.argv) > 2 else 600.0
    target = int(sys.argv[3]) if len(sys.argv) > 3 else 32
    n, hadj = load(graph)
    print(json.dumps({"graph": graph, "n": n, "target": target}), flush=True)
    best, S, rounds = local_search(n, hadj, secs, seed=12345, target=target)
    print(json.dumps({"event": "final", "graph": graph, "best": best,
                      "rounds": rounds}), flush=True)


if __name__ == "__main__":
    main()
