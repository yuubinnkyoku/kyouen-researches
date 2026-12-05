"""q=9: which unions of Singer line-orbits (size 41 each) are spreads of W(3,9)?

Each spread needs q^2+1 = 82 lines, so it must be the union of exactly two
line-orbits of size (q^2+1)/2 = 41.
"""
import itertools
import json
import sys
import time

import geom
import singer_orbits as so


def main(q=9):
    F = geom.field(q)
    t0 = time.time()
    f, C, A, basis = geom.find_singer(q)
    W = geom.build_W(q, A)
    pts, line_key, lsets = W["pts"], W["line_key"], W["lines"]
    line_index = {k: i for i, k in enumerate(line_key)}

    def lmap(li):
        k = line_key[li]
        return line_index[geom.RREF2(F, geom.mat_vec(F, C, k[0]), geom.mat_vec(F, C, k[1]))]

    lorb = so.orbits(len(lsets), None, lmap)
    pimg = [W["pt_index"][geom.normalise(F, geom.mat_vec(F, C, v))] for v in pts]
    porb = so.orbits(len(pts), None, lambda i: pimg[i])
    print(f"q={q}: {len(lorb)} line orbits of size {set(map(len,lorb))}, "
          f"{len(porb)} point orbits of size {set(map(len,porb))}")

    # point sets of each line orbit and of each line
    lptset = [frozenset(W["lines"][i]) for i in range(len(lsets))]
    orb_pts = [frozenset().union(*[lptset[i] for i in o]) for o in lorb]
    orb_pts_n = [len(x) for x in orb_pts]
    print("  per-orbit covered point counts:", sorted(set(orb_pts_n)))
    print("  orbits pairwise disjoint internally (41 lines * 10 pts = 410):",
          all(x == 410 for x in orb_pts_n))

    # do two lines from the SAME orbit ever meet?
    same_orb_meet = 0
    for o in lorb:
        for a, b in itertools.combinations(o, 2):
            if lptset[a] & lptset[b]:
                same_orb_meet += 1
    print("  intersecting line pairs inside one orbit:", same_orb_meet)

    # union of two orbits = spread?
    n = len(lorb)
    good = []
    for i, j in itertools.combinations(range(n), 2):
        u = orb_pts[i] | orb_pts[j]
        if len(u) == geom.npoints(q) and len(orb_pts[i] & orb_pts[j]) == 0:
            good.append((i, j))
    print(f"  orbit pairs whose union is a spread: {len(good)} / {len(list(itertools.combinations(range(n),2)))}")

    # verify each with the direct definition
    ok = 0
    spreads = []
    for (i, j) in good:
        lids = lorb[i] + lorb[j]
        if geom.is_spread(W, lids):
            ok += 1
            spreads.append(sorted(lids))
    print(f"  verified spreads by is_spread: {ok}")

    # disjointness graph on these spreads: two spreads are disjoint iff their
    # orbit pairs are disjoint sets
    N = len(good)
    adj = [[False] * N for _ in range(N)]
    for a in range(N):
        for b in range(N):
            if a != b:
                adj[a][b] = not (set(good[a]) & set(good[b]))
    print(f"  disjointness graph on {N} spreads: edges = {sum(sum(r) for r in adj)//2}")

    # max clique (brute force; N <= 190 so use greedy + exact branch and bound)
    def max_clique(adj, N):
        best = []

        def expand(clique, cand):
            nonlocal best
            if len(clique) + len(cand) <= len(best):
                return
            if not cand:
                if len(clique) > len(best):
                    best = clique[:]
                return
            for k, v in enumerate(cand):
                expand(clique + [v], [u for u in cand[k + 1:] if adj[v][u]])
                if len(clique) + len(cand) - k - 1 <= len(best):
                    return

        expand([], list(range(N)))
        return best

    clique = max_clique(adj, N)
    print(f"  max clique j = {len(clique)}: orbit pairs {[good[i] for i in clique]}")

    out = {
        "q": q,
        "singer_poly": f,
        "projective_order": (q * q + 1) // 2,
        "n_point_orbits": len(porb),
        "n_line_orbits": len(lorb),
        "point_orbit_size": sorted(set(map(len, porb))),
        "line_orbit_size": sorted(set(map(len, lorb))),
        "orbit_internal_intersections": same_orb_meet,
        "orbit_point_counts": sorted(set(orb_pts_n)),
        "spread_orbit_pairs": len(good),
        "verified_spreads": ok,
        "max_disjoint_j": len(clique),
        "clique_orbit_pairs": [good[i] for i in clique],
        "seconds": round(time.time() - t0, 2),
    }
    with open(f"output/singer_pairs_q{q}.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out, indent=1))
    return out, W, spreads, good


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 9)
