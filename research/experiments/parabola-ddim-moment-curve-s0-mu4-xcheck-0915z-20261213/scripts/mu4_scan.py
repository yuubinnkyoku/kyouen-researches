#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""μ4 scan: 4th distinct spectrum value via complete enumeration (ground truth)
+ structural BFS (outward exchange closure) for cross-check.

Key completeness argument (recorded for the K item):
  - K2255 (unique attractor): every feasible set T has an inward norm-decreasing
    exchange chain to W1. Reversing gives an outward chain W1 -> ... -> T with
    strictly increasing norms, and each outward step increases norm by >= 4
    (Δ = 2(y-x)+2, y-x >= 1). The exchange relation is symmetric
    (exchanges_of(T) contains (X,Δ) iff exchanges_of(X) contains (T,-Δ)).
  - Hence: BFS from W1 over outward exchanges, pruned to norm <= mu1+cap and
    depth <= cap//4, visits EXACTLY all feasible sets with norm <= mu1+cap.
  - If the 4th distinct norm v found satisfies v <= cap, then mu4 = mu1+v exactly.
"""
import sys
from s0_minnorm_theorem import candidate, norm_of, blocks_of, all_sets_norm_le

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

def bfs_spectrum(d, s0, cap):
    """All feasible sets with norm <= mu1+cap via outward BFS (complete)."""
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    limit = mu1 + cap
    seen = {W: 0}  # set -> min depth (norm strictly increases so first visit is min-norm... not nec. min depth, but depth bound handled below)
    frontier = [W]
    depth = 0
    maxdepth = cap // 4
    norms = {mu1}
    while frontier and depth < maxdepth:
        nxt = []
        for T in frontier:
            for X, inc in exchanges_of(T):
                if inc <= 0:
                    continue
                nrm = norm_of(T) + inc
                if nrm > limit:
                    continue
                if X in seen:
                    continue
                seen[X] = depth + 1
                norms.add(nrm)
                nxt.append(X)
        frontier = nxt
        depth += 1
    return mu1, seen, norms

def enum_spectrum(d, s0, cap):
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    spec = {}
    for nrm, T in all_sets_norm_le(d, s0, mu1 + cap):
        spec.setdefault(nrm, set()).add(tuple(T))
    return mu1, spec

def main():
    import time
    t0 = time.time()
    print("d k mu1 mu2- mu3- mu4- (gaps) | bfs==enum | #sets(bfs/enum) time")
    fails = 0
    for d in range(2, 9):
        for r in range(0, 2*d):
            k = (d - r) % (2*d)
            s0 = r
            cap = 4*d + 40
            mu1, seen, bnorms = bfs_spectrum(d, s0, cap)
            mu1e, spec = enum_spectrum(d, s0, cap)
            en = sorted(spec)
            bn = sorted(bnorms)
            assert mu1 == mu1e
            # compare up to cap
            ok = (bn == en)
            gaps = [v - mu1 for v in en[:5]]
            g4 = en[3] - mu1 if len(en) > 3 else None
            status = "OK" if ok else "MISMATCH"
            if not ok:
                fails += 1
            print(f"{d} {k} {mu1} gaps={gaps} {status} sets={len(seen)}/{sum(len(v) for v in spec.values())} {time.time()-t0:.0f}s")
            if not ok:
                print("  bfs:", bn[:8]); print("  enum:", en[:8])
    print(f"fails={fails}")

if __name__ == "__main__":
    main()
