#!/usr/bin/env python3
"""Exact Grundy computation on cone-above positions at q=16 (impl A, memo DFS).

Finds an odd complete cap T (terminal, G=0) containing F, then for S = T minus
one point computes G(S) exactly over the full subtree and compares with the
K1408 parity-collapse claim G(S) = |S| mod 2. Deterministic seed."""
import random, json
from ag2 import Plane, greedy_complete, verify_complete

pl = Plane(4)
q = pl.q
N = q * q
pairline = {}
def get_pairline(i, j):
    key = (i, j) if i < j else (j, i)
    v = pairline.get(key)
    if v is None:
        lid = pl.pair_line(i, j)
        m = 0
        for p in pl.LP[lid]:
            m |= 1 << p
        v = m
        pairline[key] = v
    return v

def addable(m):
    pts = []
    mm = m
    while mm:
        b = (mm & -mm).bit_length() - 1
        pts.append(b)
        mm &= mm - 1
    cand = (1 << N) - 1 & ~m
    for a in range(len(pts)):
        for b in range(a + 1, len(pts)):
            cand &= ~get_pairline(pts[a], pts[b])
    return cand

memo = {}
term_count = [0]
def G(m):
    r = memo.get(m)
    if r is not None:
        return r
    cand = addable(m)
    if cand == 0:
        term_count[0] += 1
        memo[m] = 0
        return 0
    vals = set()
    cm = cand
    while cm:
        p = (cm & -cm).bit_length() - 1
        cm &= cm - 1
        vals.add(G(m | (1 << p)))
    g = 0
    while g in vals:
        g += 1
    memo[m] = g
    return g

def mask_of(ids):
    m = 0
    for p in ids:
        m |= 1 << p
    return m

if __name__ == "__main__":
    rng = random.Random(424242)
    Fids = [0, 1, q]
    T = None
    for t in range(100000):
        S = greedy_complete(pl, rng, start=Fids)
        if len(S) % 2 == 1:
            v = verify_complete(pl, sorted(S))
            assert v["complete"]
            T = sorted(S)
            break
    assert T and all(f in T for f in Fids)
    print("odd terminal T size", len(T))
    free = [p for p in T if p not in Fids]
    results = []
    for p in free:
        Sids = [x for x in T if x != p]
        S = mask_of(Sids)
        k = len(Sids)
        memo.clear()
        term_count[0] = 0
        g = G(S)
        states = len(memo)
        coll = k % 2
        results.append({"removed_id": p, "removed_xy": [p % q, p // q],
                       "S_ids": Sids, "S_xy": [[x % q, x // q] for x in Sids],
                       "k": k, "G": g, "k_mod2": coll,
                       "collapse_holds": g == coll,
                       "states": states, "terminals": term_count[0]})
        print(f"remove {p}: k={k} G={g} k%2={coll} collapse={'OK' if g == coll else 'BREAK'} states={states} terminals={term_count[0]}")
        if g != coll:
            break
    json.dump({"T_ids": T, "T_xy": [[p % q, p // q] for p in T], "F_ids": Fids,
               "results": results}, open("out/coneG_q16.json", "w"), indent=1)
    print("wrote out/coneG_q16.json")
