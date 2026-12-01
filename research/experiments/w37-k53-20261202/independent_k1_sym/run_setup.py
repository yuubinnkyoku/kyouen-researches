"""Structural verification + instance construction for q = 7 (and controls)."""
from __future__ import annotations

import json
import random
import time

import numpy as np

import k1vt as K

Q = 7
OUT = {}


def greedy_witness(L, keep, seed=0, iters=400):
    """randomised greedy + (1,2)-swap local search on the induced subgraph."""
    rnd = random.Random(seed)
    keep = list(keep)
    pos = {v: i for i, v in enumerate(keep)}
    nb = {v: set() for v in keep}
    for v in keep:
        mm = L.adj[v]
        for u in keep:
            if mm >> u & 1:
                nb[v].add(u)
    best = []
    for _ in range(iters):
        order = keep[:]
        rnd.shuffle(order)
        S, blocked = [], set()
        for v in order:
            if v not in blocked:
                S.append(v)
                blocked |= nb[v]
                blocked.add(v)
        # local search: 1-out 2-in
        improved = True
        while improved:
            improved = False
            Sset = set(S)
            for v in list(S):
                cand = [u for u in keep if u not in Sset and u not in nb[v] and u not in nb[v]]
                # neighbours of u inside S must be only v
                free = [u for u in cand
                        if not (nb[u] & (Sset - {v}))]
                if len(free) >= 2:
                    S = [x for x in S if x != v] + free[:2]
                    improved = True
                    break
        if len(S) > len(best):
            best = S
    return best


def clique_covers(L):
    """For each q0 in perp(p0) minus p0: the 49 lines through q0 that meet H in 7
    points.  Verify that each such family partitions H (clique cover, alpha <= 49)."""
    q = L.q
    n = len(L.pts)
    ptlines = {i: [] for i in range(n)}
    for Ls in L.lines:
        for p in Ls:
            ptlines[p].append(Ls)
    covers = []
    for q0 in L.perp:
        fam = [Ls for Ls in ptlines[q0] if sum(1 for p in Ls if p in L.loc) == 7]
        if not fam:
            continue
        seen = {}
        ok = True
        for Ls in fam:
            S = [L.loc[p] for p in Ls if p in L.loc]
            for v in S:
                if v in seen:
                    ok = False
                seen[v] = 1
        covers.append({"q0": q0, "lines": len(fam), "covered": len(seen),
                       "partition": ok and len(seen) == L.m})
    return covers


def main():
    t0 = time.time()
    L = K.Local(Q)
    OUT["H_info"] = L.info
    OUT["chart_and_cayley"] = L.check_chart()
    OUT["sl2_order"] = len(L.sl2())
    print("H:", L.info, flush=True)

    # ---- the p0-fixing orbit (vertex-transitivity of W(3,q) on points)
    # already covered by the transvection check in the sibling experiment; here we
    # only need transitivity of H, which is the translation orbit:
    v0 = L.chart2loc[(0, 0, 0)]
    orb = {int(tp[v0]) for tp in L.translation_perms}
    OUT["translation_orbit_of_v0"] = sorted(orb)[:3]
    OUT["translation_orbit_size"] = len(orb)
    assert len(orb) == L.m, "translations not transitive"

    # ---- closed neighbourhood of v0 = slice t = 0
    nv0 = [v0] + [i for i in range(L.m) if L.adj[v0] >> i & 1]
    OUT["N_v0_size"] = len(nv0)
    OUT["N_v0_is_slice0"] = sorted(L.chart[i][0] for i in nv0) == [0] * len(nv0) and \
        len(nv0) == Q * Q

    # ---- G1 = slices t != 0, G2 = slices t not in {0,1}
    G1 = [i for i in range(L.m) if L.chart[i][0] != 0]
    G2 = [i for i in range(L.m) if L.chart[i][0] not in (0, 1)]
    inst1 = L.induce(G1)
    inst2 = L.induce(G2)
    instH = L.induce(list(range(L.m)))
    # add the 56 clique covers as extra rows (stronger LP / node bounds)
    covers = clique_covers(L)
    OUT["clique_covers"] = {"count": len(covers),
                            "all_partitions": all(c["partition"] for c in covers),
                            "lines_per_cover": sorted({c["lines"] for c in covers})}

    # ---- orbits of the big automorphism group on G1 (validity of fixing a 2nd vertex)
    ob = L.orbits_g1()
    OUT["orbits_G1"] = sorted([{"size": len(v), "t_orbit": sorted(k[0]), "u_zero": k[1]}
                               for k, v in ob.items()], key=lambda z: -z["size"])
    big = max(len(v) for v in ob.values())
    OUT["largest_orbit_G1"] = big
    OUT["small_part_G1"] = len(G1) - big

    # ---- LP bounds
    OUT["lp"] = {}
    for name, inst in (("H343", instH), ("G1", inst1), ("G2", inst2)):
        OUT["lp"][name] = {
            "n": inst["n"], "edges": len(inst["edges"]), "cliques": len(inst["cliques"]),
            "lp_edges_only": K.lp_bound(inst, use_cliques=False),
            "lp_edges_cliques": K.lp_bound(inst, use_cliques=True),
        }
        print("lp", name, OUT["lp"][name], flush=True)

    # ---- greedy lower bounds (independent sets in G1 / G2)
    for name, inst, keep in (("G1", inst1, G1), ("G2", inst2, G2)):
        w = greedy_witness(L, keep, seed=1, iters=60)
        chk = K.check_independent(inst, w)
        OUT.setdefault("greedy", {})[name] = {"size": len(w), "check": chk}
        print("greedy", name, len(w), flush=True)

    OUT["seconds"] = round(time.time() - t0, 2)
    with open("setup_check.json", "w") as f:
        json.dump(OUT, f, indent=1)
    print(json.dumps({k: v for k, v in OUT.items() if k != "lp"}, indent=1)[:4000])


if __name__ == "__main__":
    main()
