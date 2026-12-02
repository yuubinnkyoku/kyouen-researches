"""Task 1: verify the 3 union-of-two-2-ovoids 4-ovoids, compute invariants,
and decide whether they lie in one Sp(4,7)-orbit (orbit crawl + BFS closure)."""
import json
import random
import sys
import time

import numpy as np

sys.path.insert(0, '.')
from hemi_lib import Board, invariants, as_bool

PART = '../independent_m3_partitions/partition_2ovoids.txt'


def load_partition(path):
    sets, cur = {}, None
    for line in open(path):
        s = line.strip()
        if s.startswith('#'):
            cur = s[1:].split()[0]
            sets[cur] = []
        elif s and cur:
            sets[cur] = [int(x) for x in s.split()]
    return sets


def main():
    out = {}
    t00 = time.time()
    board = Board(7, cache='board_cache.json')
    if board.spread is None:
        board.save_cache('board_cache.json', random.Random(20261202))
        board = Board(7, cache='board_cache.json')
    out["board"] = board.sanity()
    out["spread_size"] = len(board.spread)

    P = load_partition(PART)
    out["partition_sizes"] = {k: len(v) for k, v in P.items()}
    # 1a. each Pi is a 2-ovoid
    Pv = {}
    for k, S in P.items():
        ok = board.is_movoid(S, 2)
        Pv[k] = {"is_2ovoid": bool(ok), "hist": {str(a): b for a, b in board.hist(S).items()}}
    out["partition_check"] = Pv

    # 1b. unions of two parts
    names = sorted(P)
    S = {}
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            key = names[i] + "+" + names[j]
            S[key] = sorted(P[names[i]] + P[names[j]])
    chk = {}
    for key, s in S.items():
        chk[key] = {"size": len(s), "is_4ovoid": bool(board.is_movoid(s, 4)),
                    "hist": {str(a): b for a, b in board.hist(s).items()}}
    out["unions"] = chk

    # 1c. complement pairing
    allpts = set(range(board.np))
    comp = {k: frozenset(allpts - set(v)) for k, v in S.items()}
    match = {}
    for k, c in comp.items():
        for k2, v2 in S.items():
            if c == frozenset(v2):
                match[k] = k2
    out["complement_pairs"] = match
    out["n_distinct_up_to_complement"] = len(S) // 2

    # 1d. invariants
    inv = {}
    for key, s in S.items():
        t0 = time.time()
        inv[key] = invariants(board, s, spread=board.spread)
        inv[key]["time_s"] = round(time.time() - t0, 2)
    out["invariants"] = inv

    # spectrum comparison against the base set P1+P2
    base = inv["P1+P2"]["spectrum"]
    spec_diff = {}
    for k, v in inv.items():
        d = max(abs(a - b) for a, b in zip(base, v["spectrum"]))
        spec_diff[k] = round(float(d), 9)
    out["spectrum_max_abs_diff_vs_base"] = spec_diff
    out["invariant_fingerprints"] = {
        k: {"degree_set": v["degree_set"], "edges": v["edges"],
            "gf2_rank": v["gf2_rank"], "gf2_nullity": v["gf2_nullity"],
            "n_2plus2_splits": v["n_2plus2_splits"],
            "local_profile": v["local_profile"],
            "spread_profile": v["spread_profile"],
            "spectrum_head": v["spectrum"][:6] + v["spectrum"][-6:],
            "complement_spectrum_head": v["spectrum_complement"][:6]}
        for k, v in inv.items()}

    # ---- 1e. orbit crawl -------------------------------------------------
    rng = random.Random(20261202)
    base_key = "P1+P2"
    x0 = as_bool(board, S[base_key])
    tgt = {k: as_bool(board, v) for k, v in S.items()}
    gens = [board.random_transvection_perm(rng) for _ in range(16)]
    gmats = None
    x = x0.copy()
    seen = {x.tobytes()}
    hits = {}
    steps = 200000
    t0 = time.time()
    returned = 0
    for it in range(steps):
        pi = rng.randrange(len(gens))
        x = x[gens[pi]].copy()
        if rng.random() < 0.03:                       # occasional longer product
            for _ in range(rng.randrange(2, 6)):
                x = x[gens[rng.randrange(len(gens))]].copy()
        key = x.tobytes()
        seen.add(key)
        if key == x0.tobytes():
            returned += 1
        for k, xk in tgt.items():
            if k not in hits and key == xk.tobytes():
                hits[k] = it
    out["walk"] = {"steps": steps, "distinct_states": len(seen),
                   "returns_to_base": returned,
                   "hits": hits,
                   "seconds": round(time.time() - t0, 1),
                   "n_generators": len(gens)}

    # exact closure if the orbit is small
    closure = {"attempted": False}
    if len(seen) < 30000:
        t0 = time.time()
        front = [x0.copy()]
        vis = {x0.tobytes()}
        cap = 300000
        closed = True
        while front and len(vis) < cap and time.time() - t0 < 120:
            nxt = []
            for x in front:
                for g in gens:
                    y = x[g]
                    kb = y.tobytes()
                    if kb not in vis:
                        vis.add(kb)
                        nxt.append(y)
            front = nxt
        closed = not front
        closure = {"attempted": True, "orbit_size": len(vis), "closed": closed,
                   "seconds": round(time.time() - t0, 1),
                   "targets_membership": {k: (as_bool(board, v).tobytes() in vis)
                                          for k, v in S.items()}}
    out["closure"] = closure
    out["seconds_total"] = round(time.time() - t00, 1)

    with open('task1_orbits.json', 'w') as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: out[k] for k in
                      ["unions", "complement_pairs", "spectrum_max_abs_diff_vs_base",
                       "invariant_fingerprints", "walk", "closure"]}, indent=1)[:4000])


if __name__ == '__main__':
    main()
