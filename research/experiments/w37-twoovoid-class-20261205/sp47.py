"""Shared layer: build W(3,7), build the PSp(4,7) permutation group, and give
exact orbit / stabiliser / conjugacy machinery for 100-point sets.

All group-theoretic facts used here are recomputed by this lane:
  * the chain order is checked against |Sp(4,7)|/2 = |PSp(4,7)| = 138297600
    (the scalar -I acts trivially on points, so the point action is PSp(4,7)),
  * the chain is verified by the deterministic Schreier test (`BSGS.verify`),
  * every stabiliser/orbit claim is produced by an exhaustive DFS whose pruning
    is provably necessary, and the DFS is validated against brute force on
    small groups (test_group47.py).
"""
import json
import os
import pickle
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import group47 as G
from geom37 import Design37

SP_ORDER = 7**4 * (7**2 - 1) * (7**4 - 1)        # 276595200
PSP_ORDER = SP_ORDER // 2                        # 138297600

GEN_VECTORS = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
               (1, 0, 1, 0), (0, 1, 0, 1), (1, 0, 0, 1), (0, 1, 1, 0)]


def generator_matrices():
    mats = [G.transvection(v) for v in GEN_VECTORS]
    mats.append(G.diag_sympl(2, 3))
    mats.append(G.diag_sympl(3, 2))
    mats.append(G.swap_blocks())
    return mats


def build(verbose=False):
    D = Design37()
    mats = generator_matrices()
    assert all(G.is_symplectic(M) for M in mats)
    perms = [G.matrix_perm(M, D.points) for M in mats]
    # every generator must preserve the isotropic line set
    lineset = {frozenset(L) for L in D.lines}
    for p in perms:
        assert all(frozenset(p[x] for x in L) in lineset for L in D.lines)
    bs = G.BSGS(len(D.points))
    for p in perms:
        bs.add_generator(p)
    ok, bad = bs.verify()
    assert ok, bad
    assert bs.order() == PSP_ORDER, bs.order()
    if verbose:
        print("chain: base", bs.base, "orbits", bs.orbit_sizes(), "order", bs.order())
    return D, bs, perms


def load_group(cache=None):
    if cache and os.path.exists(cache):
        with open(cache, "rb") as f:
            return pickle.load(f)
    D, bs, perms = build()
    if cache:
        with open(cache, "wb") as f:
            pickle.dump((D, bs, perms), f)
    return D, bs, perms


def stabiliser(bs, S, cap=200000):
    els = G.stabilizer_elements(bs, list(S), cap=cap)
    S = set(S)
    assert all(set(e[x] for x in S) == S for e in els)
    return els


def orbit_info(bs, S):
    els = stabiliser(bs, S)
    assert bs.order() % len(els) == 0, (bs.order(), len(els))
    return {"stabiliser_order": len(els), "orbit_size": bs.order() // len(els),
            "stabiliser_elements_sample": [list(e) for e in els[:3]]}


def same_orbit(bs, S, T):
    """(True, g) if set(S)^g == set(T), else (False, None).  Exhaustive."""
    w, nodes = G.find_element_mapping(bs, S, T)
    if w is None:
        return False, None, nodes
    assert set(w[x] for x in S) == set(T)
    return True, w, nodes


# ---------------------------------------------------------------- bitmasks

def mask_of(S):
    m = 0
    for p in S:
        m |= 1 << p
    return m


def set_of(m):
    return [i for i in range(m.bit_length()) if m >> i & 1]


def permute_mask(m, perm, nbits=400):
    r = 0
    for i in range(nbits):
        if m >> i & 1:
            r |= 1 << perm[i]
    return r


def bfs_orbit(perms, S, cap=10**9, report=None):
    """Breadth-first closure of the orbit of S under the given permutations.
    Returns (members_mask_list, closed_flag).  Stops at `cap` members."""
    m0 = mask_of(S)
    seen = {m0}
    frontier = [m0]
    while frontier:
        new = []
        for m in frontier:
            for p in perms:
                mm = permute_mask(m, p)
                if mm not in seen:
                    seen.add(mm)
                    new.append(mm)
                    if len(seen) >= cap:
                        return list(seen), False
        frontier = new
        if report:
            report(len(seen), len(frontier))
    return list(seen), True
