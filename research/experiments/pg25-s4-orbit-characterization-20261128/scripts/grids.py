#!/usr/bin/env python3
"""Pencil-grid family enumeration and orbit classification.

Family: choose a point v, choose a subset M of the 6 lines through v with
|M| <= 4, and on each m in M choose S_m subset of m\\{v} with |S_m| <= 4.
S = union S_m. Any line not through v meets each pencil line exactly once,
so |L cap S| <= |M| <= 4: S is automatically 4-safe. Lines through v are
the pencil lines themselves with |S cap m| = |S_m| <= 4.

We enumerate the 16-point version (|M| = 4, |S_m| = 4 for all m), check
maximality via the published orbit map, and classify.
"""
import json
from itertools import combinations
from explore import (PTS, LINES, through, is_safe, is_maximal, mask_of, pts_of,
                     line_hist, build_group, perm_apply_mask)

def main():
    G = build_group()
    assert len(G) == 372000
    data = json.load(open('ref/orbits25s4.json'))
    orbit_of = {}
    orbit_info = []
    for size in ('13', '14', '15', '16'):
        for o in data['sizes'][size]['orbits']:
            m = int(o['rep'], 16)
            oid = f"{size}-{o['id']}"
            cnt = 0
            seen = set()
            for g in G:
                mm = perm_apply_mask(g, m)
                if mm not in seen:
                    seen.add(mm)
                    cnt += 1
                if mm not in orbit_of:
                    orbit_of[mm] = oid
            assert cnt == o['size'], (oid, cnt, o['size'])
            orbit_info.append((oid, o['size']))
    total = sum(x[1] for x in orbit_info)
    print("orbit map size:", len(orbit_of), "expected:", total)
    assert len(orbit_of) == total

    # pencil data
    pencil = through  # lines through each point

    results = {}
    multiplicity = {}
    nonmax = 0
    notmax_hist = {}
    for v in range(31):
        plines = pencil[v]
        assert len(plines) == 6
        for M in combinations(range(6), 4):
            ms = [plines[i] for i in M]
            cand = []
            for m in ms:
                cand.append([p for p in m if p != v])  # 5 points each
            for c0 in combinations(cand[0], 4):
                for c1 in combinations(cand[1], 4):
                    base01 = set(c0) | set(c1)
                    for c2 in combinations(cand[2], 4):
                        base012 = base01 | set(c2)
                        for c3 in combinations(cand[3], 4):
                            S = frozenset(base012 | set(c3))
                            m = mask_of(S)
                            oid = orbit_of.get(m)
                            if oid is None:
                                nonmax += 1
                                h = line_hist(m)
                                notmax_hist[tuple(h)] = notmax_hist.get(tuple(h), 0) + 1
                            else:
                                results[oid] = results.get(oid, 0) + 1
                                multiplicity[m] = multiplicity.get(m, 0) + 1
    print("grid members classified:", json.dumps(results, sort_keys=True))
    print("non-maximal grids:", nonmax, "hists:", {str(k): v for k, v in sorted(notmax_hist.items())})
    mult_hist = {}
    for m, c in multiplicity.items():
        mult_hist[c] = mult_hist.get(c, 0) + 1
    print("representation multiplicity hist:", json.dumps(mult_hist, sort_keys=True))
    json.dump({'classified': results, 'nonmax': nonmax,
               'nonmax_hists': [list(k) for k in notmax_hist],
               'mult_hist': mult_hist}, open('grid16_results.json', 'w'))

if __name__ == '__main__':
    main()
