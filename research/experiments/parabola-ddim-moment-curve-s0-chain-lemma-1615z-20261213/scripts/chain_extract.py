#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extract BFS parent chains to canonical family witnesses; check uniformity
across m (relative offsets independent of m)."""
import sys
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_census import blocks_of
from family_coverage import family_values
from d2m_deep_model import model_values


def bfs_parents(m, cap):
    d = 2 * m
    k = m
    s0 = (d - k) % (2 * d)
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    parent = {W: None}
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
                    if inc > cap or X in parent:
                        continue
                    parent[X] = w
                    nxt.append(X)
        frontier = nxt
    return W, parent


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


def chain(m, tag, cap_mult=16):
    W, parent = bfs_parents(m, cap_mult * m)
    X = canonical_witness(m, tag)
    if X not in parent:
        return None
    ch = [X]
    while parent[ch[-1]] is not None:
        ch.append(parent[ch[-1]])
    ch.reverse()
    # relative to A: subtract A=min(W)
    A = min(W)
    rel = [tuple(sorted(t - A for t in st)) for st in ch]
    return rel


def main():
    tags = ["G(1,2,2)", "G(1,2,3)", "G2(1,2;1,2)", "G(1,3,2)", "H(1;2)", "H(2;1)", "H(3;0)", "G(2,3,2)"]
    for tag in tags:
        rels = {}
        for m in [58, 64, 100]:
            r = chain(m, tag)
            rels[m] = r
        uniform = rels[58] is not None and rels[58] == rels[64] == rels[100]
        if rels[58]:
            L = len(rels[58]) - 1
            print(f"{tag}: chain length {L}, uniform across m=58,64,100: {uniform}")
            if not uniform:
                for m in [58, 64, 100]:
                    print(f"   m={m}: len {len(rels[m])-1 if rels[m] else None}")
            # print the step diffs (unit swaps) in relative coords
            r = rels[58]
            steps = []
            for i in range(1, len(r)):
                add = sorted(set(r[i]) - set(r[i - 1]))
                rem = sorted(set(r[i - 1]) - set(r[i]))
                steps.append((rem, add))
            print(f"   steps (relative to A): {steps}")
        else:
            print(f"{tag}: NOT REACHABLE at m=58 (cap 16m)")


if __name__ == "__main__":
    main()
