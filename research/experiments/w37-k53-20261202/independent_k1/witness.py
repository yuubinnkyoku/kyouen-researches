"""Step 2: explicit large partial ovoids by greedy + (1,2)-swap local search.

Lower bound for K(1): every witness is verified directly on the 400-point board
(no two of its points collinear), so the bound is certified independently of the
MILP.  Search happens on H = graph on the 343 non-neighbours of p0 (a partial
ovoid containing p0 is {p0} + independent set of H), and also directly on the
whole board for comparison.
"""
from __future__ import annotations

import json
import random
import time

import w37 as W

OUT = __file__.rsplit("\\", 1)[0]
T0 = time.time()
Q = 7
BUDGET = 150.0

pts, idx, LINES, adj, info = W.build(Q)
W.check_srg(info, Q)
p0 = idx[(1, 0, 0, 0)]
non, perp, hadj, edges = W.local_graph(adj, 400, p0)
nv = len(non)
print(f"[H] {nv} vertices, {len(edges)} edges, 48-regular", flush=True)


def is_independent(verts, mask_list):
    """mask_list: bitmask adjacency per vertex (global indices optional)."""
    s = set(verts)
    for v in verts:
        if mask_list[v] & sum(1 << u for u in s if u != v):
            return False
    return True


def greedy(had, order):
    S = []
    blocked = 0
    for v in order:
        if not (blocked >> v) & 1:
            S.append(v)
            blocked |= had[v] | (1 << v)
    return S


def add_free(S, had, nverts):
    """Greedily add any vertex with no neighbour in S."""
    blocked = set()
    for v in S:
        blocked |= {u for u in range(nverts) if had[v] >> u & 1}
    out = list(S)
    for v in range(nverts):
        if v not in blocked and v not in out:
            out.append(v)
            blocked |= {u for u in range(nverts) if had[v] >> u & 1}
    return out


def swap12(S, had, nverts, rng, tries=4000):
    """Try to grow S by replacing one vertex with two (randomised)."""
    Sset = set(S)
    # blocked[x] = N(x) cap S
    for _ in range(tries):
        v = rng.choice(S)
        rest = Sset - {v}
        # candidate pool: vertices not in S, non-adjacent to all of S\{v}
        cand = []
        for x in range(nverts):
            if x in Sset:
                continue
            nb = had[x]
            if any((nb >> u) & 1 for u in rest):
                continue
            cand.append(x)
        # look for two non-adjacent candidates
        rng.shuffle(cand)
        for i in range(len(cand)):
            for j in range(i + 1, min(len(cand), i + 12)):
                x, y = cand[i], cand[j]
                if not (had[x] >> y) & 1:
                    Sset.remove(v)
                    Sset.update((x, y))
                    return list(Sset), True
    return S, False


rng = random.Random(20261202)
best_h = []
t_search = time.time()
rounds = 0
while time.time() - t_search < BUDGET:
    rounds += 1
    order = list(range(nv))
    rng.shuffle(order)
    S = greedy(hadj, order)
    S = add_free(S, hadj, nv)
    improved = True
    while improved and time.time() - t_search < BUDGET:
        improved = False
        S, ok = swap12(S, hadj, nv, rng, tries=40)
        if ok:
            S = add_free(S, hadj, nv)
            improved = True
    if len(S) > len(best_h):
        best_h = S
        print(f"[search] round {rounds}: |S| = {len(S)}  t={time.time()-T0:.1f}s", flush=True)

# pad: after swaps the set stays independent; verify on H and on the full board
assert is_independent(best_h, hadj)
K_lb = 1 + len(best_h)
witness = [p0] + [non[v] for v in best_h]
assert is_independent(witness, adj), "witness not a partial ovoid in W(3,7)"
print(f"[witness] {len(witness)} points, pairwise non-collinear on the 400-point board", flush=True)
print(f"[witness] K(1) >= {K_lb} ({time.time()-T0:.1f}s)", flush=True)

res = {
    "witness_size": len(witness),
    "K1_lower_bound": K_lb,
    "witness_point_indices": sorted(witness),
    "witness_point_coordinates": [list(pts[i]) for i in sorted(witness)],
    "witness_contains_p0": p0 in witness,
    "H_independent_size": len(best_h),
    "search_rounds": rounds,
    "search_seconds": round(time.time() - t_search, 1),
    "independent_verified_on_full_board": True,
}
with open(OUT + "\\witness.json", "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1, sort_keys=True)
print("[done]", json.dumps({k: res[k] for k in ("witness_size", "K1_lower_bound", "search_rounds")}), flush=True)
