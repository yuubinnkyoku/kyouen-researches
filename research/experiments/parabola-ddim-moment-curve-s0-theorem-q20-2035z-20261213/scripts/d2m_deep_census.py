#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""d=2m deep-window census: pruned BFS complete enumeration vs extended model.

For each sample m: BFS from the minimal witness W over unit exchanges
(x block-bottom -> x-1, y block-top -> y+1; sum-preserving, norm-increasing),
keeping every set with increment <= cap. This enumerates the full spectrum
below cap (K2255 unique-attractor + K2278/K2274 census protocol).

cap = model value at position mu30 (vals[28]) but clamped to < 16m (A-lemma
range). Model = parametric E-hat U F_left(p,q) U GA/GC/GB (d2m_deep_model).

Checks:
  X1: extra  = true values below cap not in model  (=> NEW multi families!)
  X2: missing = model values below cap not observed (=> construction gap)
  X3: witness discharge: F(p,q) endpoint sets + GA/GC/GB sets are BFS-reachable
      with the claimed increment.
"""
import sys
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_model import (type_A_values, type_BC_values, multi_names,
                            fpq_left, T_set, model_values)


def blocks_of(T):
    bs = []
    a = T[0]; prev = T[0]
    for t in T[1:]:
        if t == prev + 1:
            prev = t
        else:
            bs.append((a, prev)); a = t; prev = t
    bs.append((a, prev))
    return bs


def window_minus(L, R, holes):
    return tuple(t for t in range(L, R + 1) if t not in set(holes))


def census(m, cap):
    d = 2 * m
    k = m
    s0 = (d - k) % (2 * d)
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    A = W[0]; H = A + m; B = A + 2 * d
    # witnesses to discharge
    wit = {}
    for p in range(1, 40):
        for q in range(p + 1, 40):
            P = p + q + 1
            if m < P + 2:
                continue
            X = tuple(sorted((set(W) - {A, A + 1, H - P}) | {A - p, A - q, H}))
            wit[X] = (f"F({p},{q})", fpq_left(m, p, q))
    for tag, X, val in [
        ("GA_m", window_minus(-d - 1, d + 1, [-d + 1, -d + k - 1, d]), 4 * d + 2 * k),
        ("GC_m", window_minus(-d - 2, d + 1, [-d - 1, -d, -d + k - 1, d]), 4 * d + 2 * k + 4),
        ("GB_m", window_minus(-d - 2, d, [-d, -d + 1, -d + k - 4]), 8 * k - 12),
    ]:
        if len(set(X)) == 2 * d and sum(X) == s0:
            wit[tuple(sorted(X))] = (tag, val)
    seen = {W}
    frontier = [W]
    values = set()
    discharged = {}
    while frontier:
        nxt = []
        for w in frontier:
            bs = blocks_of(w)
            bottoms = sorted(set(a for a, _ in bs))
            tops = sorted(set(b for _, b in bs))
            for x in bottoms:
                for y in tops:
                    if x == y or x - 1 == y + 1:
                        continue
                    X = tuple(sorted([t for t in w if t != x and t != y] + [x - 1, y + 1]))
                    if len(set(X)) != len(w):
                        continue
                    inc = norm_of(X) - mu1
                    if inc > cap or X in seen:
                        continue
                    seen.add(X)
                    if inc > 0:
                        values.add(inc)
                    if X in wit:
                        discharged[X] = inc
                    nxt.append(X)
        frontier = nxt
    return W, values, cap, wit, discharged, len(seen)


def main():
    samples = [int(x) for x in sys.argv[1:]] or [13, 15, 19, 21, 25, 30]
    for m in samples:
        vals, M, E = model_values(m, cap=16 * m)
        # cap = mu30 (vals[28]) but keep < 16m
        cap = min(vals[28], 16 * m - 1)
        W, values, cap, wit, discharged, nstates = census(m, cap)
        model_below = set(v for v in (E | set(M.keys())) if 0 < v <= cap)
        extra = sorted(v for v in values if v not in model_below)
        missing = sorted(v for v in model_below if v not in values)
        # witness discharge
        wd_bad = []
        for X, (tag, val) in wit.items():
            if val > cap:
                continue
            if X not in discharged:
                wd_bad.append((tag, val, "NOT REACHED"))
            elif discharged[X] != val:
                wd_bad.append((tag, val, f"inc={discharged[X]}"))
        wd_total = sum(1 for _, val in wit.values() if val <= cap)
        status = "OK" if (not extra and not missing and not wd_bad) else "MISMATCH"
        print(f"  m={m} d={2*m}: cap={cap} states={nstates} values={len(values)} "
              f"model_below={len(model_below)} extra={extra} missing={missing} "
              f"witness={len([1 for _,v in wit.values() if v<=cap])}/{wd_total} "
              f"wd_bad={wd_bad[:3]} -> {status}")
    print("CENSUS DONE")


if __name__ == "__main__":
    main()


def census_states(m, cap):
    """BFS enumeration returning (W, valstates, cap, nstates) where
    valstates maps each observed inc value to an example reachable state."""
    d = 2 * m
    k = m
    s0 = (d - k) % (2 * d)
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    seen = {W}
    frontier = [W]
    valstates = {}
    while frontier:
        nxt = []
        for w in frontier:
            bs = blocks_of(w)
            bottoms = sorted(set(a for a, _ in bs))
            tops = sorted(set(b for _, b in bs))
            for x in bottoms:
                for y in tops:
                    if x == y or x - 1 == y + 1:
                        continue
                    X = tuple(sorted([t for t in w if t != x and t != y] + [x - 1, y + 1]))
                    if len(set(X)) != len(w):
                        continue
                    inc = norm_of(X) - mu1
                    if inc > cap or X in seen:
                        continue
                    seen.add(X)
                    if inc > 0 and inc not in valstates:
                        valstates[inc] = X
                    nxt.append(X)
        frontier = nxt
    return W, valstates, cap, len(seen)
