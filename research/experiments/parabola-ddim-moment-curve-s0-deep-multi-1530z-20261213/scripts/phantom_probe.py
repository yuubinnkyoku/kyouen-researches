#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Value-level phantom analysis + reachable-witness shape extraction.

P1: value-level phantoms at m in {13,15,19}: family values in (mu14, cap]
    that are neither in the pool (E-hat) nor in the census true spectrum.
P2: reachable witness STATES for chosen values; diff vs canonical family
    witnesses; block-shape report.
"""
import sys
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_model import model_values
from d2m_deep_census import blocks_of
from family_coverage import family_values, g_val, g2_val, h_val


def census_states(m, cap):
    """BFS enumeration with value -> example state map."""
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


def p1_phantoms():
    print("== P1: value-level phantoms (constructible, not in pool, not observed)")
    for m in [13, 15, 19, 21]:
        vals, M, E = model_values(m, cap=16 * m)
        cap = min(vals[28], 16 * m - 1)
        W, valstates, cap, nstates = census_states(m, cap)
        fv = family_values(m, cap)
        fam_above = {v: t for v, t in fv.items() if v > 10 * m - 40}
        phantoms = sorted(v for v in fam_above if v not in E and v not in valstates)
        observed = sorted(v for v in fam_above if v in valstates)
        print(f"  m={m} cap={cap} states={nstates}: family values >mu14: {len(fam_above)}")
        print(f"    observed (incl pool): {observed}")
        print(f"    PHANTOM values: {phantoms}")


def p2_shapes():
    print("== P2: reachable witness states vs canonical family witnesses")
    jobs = [(13, [116, 122, 128, 138, 142, 146, 148, 150]),
            (14, [116]), (16, [136]), (17, [146]),
            (19, [166]), (30, [354, 366])]
    for m, vs in jobs:
        W, valstates, cap, nstates = census_states(m, 16 * m)
        fv = family_values(m, 16 * m)
        for v in vs:
            if v not in valstates:
                print(f"  m={m} v={v}: NOT REACHABLE (cap {16*m})")
                continue
            X = valstates[v]
            tags = fv.get(v, [])
            canon_matches = [t for t in tags if canonical_witness(m, t) == X]
            print(f"  m={m} v={v}: reachable; canonical matches: {canon_matches} (all tags: {tags[:4]})")
            if not canon_matches:
                # find which canonical witnesses have the same VALUE
                print(f"    state blocks: {blocks_of(X)}")
                # diff against first canonical
                if tags:
                    Xc = canonical_witness(m, tags[0])
                    print(f"    vs {tags[0]}: add {sorted(set(X)-set(Xc))} rem {sorted(set(Xc)-set(X))}")


if __name__ == "__main__":
    p1_phantoms()
    p2_shapes()
