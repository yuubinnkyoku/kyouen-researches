#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mu4 route-attributed table: for each (d,k), the first 6 distinct spectrum
values with the min outward-depth (steps from W1) that achieves each, plus
witness counts. BFS is complete (see mu4_scan.py docstring)."""
import json, time
from s0_minnorm_theorem import candidate, norm_of, blocks_of

def exchanges_of(T):
    out = []
    bs = blocks_of(list(T))
    bottoms = sorted(set(x for x, _ in bs))
    tops = sorted(set(y for _, y in bs))
    for x in bottoms:
        for y in tops:
            if x == y or x - 1 == y + 1:
                continue
            X = tuple(sorted([t for t in T if t != x and t != y] + [x - 1, y + 1]))
            if len(set(X)) != len(T):
                continue
            out.append((X, norm_of(X) - norm_of(T)))
    return out

def bfs_depths(d, s0, cap):
    """Return dict norm -> (min_depth, witness_count). Complete for norm<=mu1+cap."""
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    limit = mu1 + cap
    # BFS by depth; first time a norm is seen is its min depth (norms strictly increase along chains)
    best = {mu1: (0, 1)}  # norm -> (depth, count) ; count of sets at that norm (all sets, since BFS complete)
    seen = {W}
    frontier = [W]
    depth = 0
    maxdepth = cap // 4
    while frontier and depth < maxdepth:
        nxt = []
        for T in frontier:
            for X, inc in exchanges_of(T):
                if inc <= 0: continue
                nrm = norm_of(T) + inc
                if nrm > limit: continue
                if X in seen: continue
                seen.add(X)
                n0, c0 = best.get(nrm, (None, 0))
                if n0 is None:
                    best[nrm] = (depth + 1, 1)
                else:
                    # same norm can be reached at larger depth too (different sets)
                    best[nrm] = (n0, c0 + 1)
                nxt.append(X)
        frontier = nxt
        depth += 1
    return mu1, best, len(seen)

def main():
    t0 = time.time()
    rows = []
    for d in range(2, 21):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            s0 = r
            cap = max(4 * d + 48, 9 * d + 8)
            mu1, best, nsets = bfs_depths(d, s0, cap)
            norms = sorted(best)
            first6 = [(v - mu1, best[v][0], best[v][1]) for v in norms[:6]]
            rows.append(dict(d=d, k=k, m=min(k, 2*d-k), mu1=mu1,
                             first6=first6, nsets=nsets))
        if d % 5 == 0:
            print(f"d={d} done {time.time()-t0:.0f}s", flush=True)
    with open("mu4_routes.json", "w") as f:
        json.dump(rows, f)
    # print compact table of mu4 gap by (d, m)
    print("mu4-mu1 by (d,m):")
    for row in rows:
        if row["k"] <= row["d"]:
            g = row["first6"][3][0]
            dep = row["first6"][3][1]
            print(f"d={row['d']:3d} m={row['m']:3d} mu4gap={g:3d} depth={dep} wit={row['first6'][3][2]}")
    print(f"wall {time.time()-t0:.0f}s")

if __name__ == "__main__":
    main()
