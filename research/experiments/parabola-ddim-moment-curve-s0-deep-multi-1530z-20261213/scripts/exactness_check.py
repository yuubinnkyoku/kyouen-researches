#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Exact merged-spectrum check at extended samples.

For m in SAMPLES, cap = min(model mu30, 16m-1):
  X1: extras (BFS values not in pool/model) are all family values.
  X2: no value-level phantoms: every family value >mu14, <=cap, not in pool
      is observed in the BFS.
  X3: canonical witness-state reachability: for every family value <=cap
      not in pool, the canonical witness state is in the BFS seen set.
  X4: full merged equality: BFS values = (pool ∪ model ∪ family) below cap.

Also: G(1,2,2) witness-state reachability at m=13,15 (pool-dup values).
"""
import sys
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_model import model_values
from d2m_deep_census import census_states, blocks_of
from family_coverage import family_values, g_val, g2_val, h_val


def canonical_witness(m, tag):
    d, k = 2 * m, m
    s0 = (d - k) % (2 * d)
    Wc = set(candidate(d, s0))
    A = min(Wc); H = A + k; B = A + 2 * d
    if tag.startswith("G2("):
        _, ps = tag.split("(")
        pq, xx = ps[:-1].split(";")
        p, q = map(int, pq.split(","))
        x1, x2 = map(int, xx.split(","))
        return tuple(sorted((Wc - {A + x1, A + x2, H - x1 - x2 - p - q}) | {A - p, A - q, H}))
    if tag.startswith("G("):
        _, ps = tag.split("(")
        p, q, x = map(int, ps[:-1].split(","))
        return tuple(sorted((Wc - {A, A + x, H - x - p - q}) | {A - p, A - q, H}))
    if tag.startswith("H("):
        _, ps = tag.split("(")
        p, x1 = map(int, ps[:-1].split(";"))
        return tuple(sorted((Wc - {A + x1, A + k + 1 - p - x1, B}) | {A - p, H, B + 1}))
    raise ValueError(tag)


def seen_set(m, cap):
    """BFS with full seen-set return."""
    d = 2 * m
    k = m
    s0 = (d - k) % (2 * d)
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    seen = {W}
    frontier = [W]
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
                    nxt.append(X)
        frontier = nxt
    return seen


def check(m, verbose=True):
    vals, M, E = model_values(m, cap=16 * m)
    cap = min(vals[28], 16 * m - 1)
    W, valstates, cap2, nstates = census_states(m, cap)
    fv = family_values(m, cap)
    bfs_vals = set(v for v in valstates if 0 < v <= cap)
    model_below = set(v for v in (E | set(M.keys())) if 0 < v <= cap)
    fam_below = set(v for v in fv if 0 < v <= cap)
    extras = sorted(v for v in bfs_vals if v not in model_below)
    x1_bad = [v for v in extras if v not in fam_below]
    x2_bad = sorted(v for v in fam_below if v > 10 * m - 40 and v not in E and v not in bfs_vals)
    # X3: canonical witness reachability for non-pool family values
    x3_bad = []
    seen = seen_set(m, cap)
    for v, tags in fv.items():
        if not (10 * m - 40 < v <= cap) or v in E:
            continue
        if canonical_witness(m, tags[0]) not in seen:
            x3_bad.append((v, tags[0]))
    x4_ok = bfs_vals == (model_below | fam_below) & bfs_vals or bfs_vals <= (model_below | fam_below) and fam_below <= (bfs_vals | E)
    if verbose:
        print(f"  m={m} cap={cap} states={nstates} extras={len(extras)}: "
              f"X1={'PASS' if not x1_bad else 'FAIL '+str(x1_bad[:5])} "
              f"X2={'PASS' if not x2_bad else 'FAIL '+str(x2_bad[:8])} "
              f"X3={'PASS' if not x3_bad else 'FAIL '+str(x3_bad[:5])}")
    return (not x1_bad) and (not x2_bad) and (not x3_bad), extras


def main():
    samples = [int(x) for x in sys.argv[1:]] or [13, 15, 19, 21, 25, 30, 33, 40, 50, 58, 64]
    print("== merged-spectrum exactness checks (X1 extras in family, X2 no phantoms, X3 witness reachability)")
    allok = True
    for m in samples:
        try:
            ok, extras = check(m)
            allok = allok and ok
        except Exception as e:
            print(f"  m={m}: ERROR {e}")
            allok = False
    print(f"ALL {'PASS' if allok else 'FAIL'}")
    print("== G(1,2,2) witness-state reachability at pool-dup m=13,15")
    for m in [13, 15]:
        seen = seen_set(m, 12 * m)
        X = canonical_witness(m, "G(1,2,2)")
        print(f"  m={m}: canonical G(1,2,2) witness reachable = {X in seen}")


if __name__ == "__main__":
    main()
