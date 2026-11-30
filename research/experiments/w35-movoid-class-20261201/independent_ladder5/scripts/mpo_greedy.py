"""Randomised construction of large partial ovoids of W(3,5) (lower bounds).

A partial ovoid is a set of points with B(x,y) != 0 for all distinct pairs,
equivalently a clique of the non-collinearity graph.  Randomised greedy with
min-degree ("fail first") vertex choice plus 2-swap local search.
"""
import itertools
import json
import os
import random
import sys

q = 5
HERE = os.path.dirname(os.path.abspath(__file__))


def norm(v):
    for x in v:
        if x % q:
            inv = pow(x, q - 2, q)
            return tuple((y * inv) % q for y in v)
    return None


pts = sorted({norm(v) for v in itertools.product(range(q), repeat=4) if any(v)})
NP = len(pts)


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


nbr = [set() for _ in range(NP)]      # non-collinear ("allowed together")
for i in range(NP):
    for j in range(i + 1, NP):
        if B(pts[i], pts[j]) != 0:
            nbr[i].add(j)
            nbr[j].add(i)
assert all(len(s) == 125 for s in nbr)

best = []


def build(rng, greedy_random):
    cand = set(range(NP))
    chosen = []
    while cand:
        if greedy_random:
            v = rng.choice(sorted(cand))
        else:
            v = min(cand, key=lambda u: (len(nbr[u] & cand), rng.random()))
        chosen.append(v)
        cand &= nbr[v]
    return chosen


def two_swap(S, rng, tries=400):
    """Try to grow S: remove one point, refill greedily."""
    S = list(S)
    improved = True
    while improved:
        improved = False
        for _ in range(tries):
            if len(S) < 2:
                break
            drop = rng.randrange(len(S))
            base = [x for k, x in enumerate(S) if k != drop]
            cand = set(range(NP))
            for x in base:
                cand &= nbr[x]
            cand -= set(base)
            add = build_set(cand, rng)
            T = base + add
            if len(T) > len(S):
                S = T
                improved = True
                break
    return S


def build_set(cand, rng):
    out = []
    cand = set(cand)
    while cand:
        v = min(cand, key=lambda u: (len(nbr[u] & cand), rng.random()))
        out.append(v)
        cand &= nbr[v]
    return out


def main():
    rng = random.Random(20261201)
    global best
    best = []
    iters = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    for it in range(iters):
        if it % 3 == 0:
            S = build(rng, True)
        else:
            S = build(rng, False)
        S = two_swap(S, rng, tries=60)
        if len(S) > len(best):
            best = S
            print(f"iter {it} best {len(best)}", flush=True)
    print("final_best", len(best))
    print("witness", " ".join(map(str, sorted(best))))
    with open(os.path.join(HERE, "mpo_witness.json"), "w") as f:
        json.dump({"size": len(best), "points": sorted(best)}, f)


if __name__ == "__main__":
    main()
