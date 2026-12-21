#!/usr/bin/env python3
"""Conic-based family tests: S = conic C  U  X where X subset of external
points (15) or internal points (10), various sizes. Classify by orbit."""
import json
from itertools import combinations
from explore import (PTS, PIDX, LINES, through, line_thru, is_safe, is_maximal,
                     mask_of, build_group, perm_apply_mask)

def main():
    G = build_group()
    data = json.load(open('ref/orbits25s4.json'))
    orbit_of = {}
    for size in ('13', '14', '15', '16'):
        for o in data['sizes'][size]['orbits']:
            m = int(o['rep'], 16)
            oid = f"{size}-{o['id']}"
            for g in G:
                mm = perm_apply_mask(g, m)
                if mm not in orbit_of:
                    orbit_of[mm] = oid
    # conic y^2 = xz over GF(5): points (x,y,z) with y^2 = xz, canonical
    conic = set()
    for (a, b, c) in PTS:
        if (b * b - a * c) % 5 == 0:
            conic.add(PTS.index((a, b, c)))
    conic = frozenset(conic)
    assert len(conic) == 6, conic
    tangents = [L for L in LINES if len(L & conic) == 1]
    assert len(tangents) == 6
    internal = frozenset(p for p in range(31) if p not in conic and
                         sum(1 for L in tangents if p in L) == 0)
    external = frozenset(p for p in range(31) if p not in conic and
                         sum(1 for L in tangents if p in L) == 2)
    assert len(internal) == 10 and len(external) == 15
    print("conic:", sorted(conic), "internal:", len(internal), "external:", len(external))

    agg = {}
    def test(X, tag):
        S = conic | X
        if not is_safe(S):
            agg[(tag, 'UNSAFE')] = agg.get((tag, 'UNSAFE'), 0) + 1
            return
        m = mask_of(S)
        oid = orbit_of.get(m)
        if oid is None:
            if is_maximal(S):
                agg[(tag, 'MAX-NOT-IN-CENSUS?')] = agg.get((tag, 'MAX-NOT-IN-CENSUS?'), 0) + 1
            else:
                agg[(tag, 'safe-not-max')] = agg.get((tag, 'safe-not-max'), 0) + 1
            return
        agg[(tag, oid)] = agg.get((tag, oid), 0) + 1

    for r in range(7, 12):
        for X in combinations(sorted(external), r):
            test(frozenset(X), f"ext{r}")
    for r in range(6, 11):
        for X in combinations(sorted(internal), r):
            test(frozenset(X), f"int{r}")
    # conic U internal U (small external subsets)
    base = conic | internal
    for r in range(0, 4):
        for X in combinations(sorted(external), r):
            test(frozenset(X), f"conic+int+ext{r}")
    # conic U internal minus a few, plus externals
    for drop in range(1, 3):
        for D in combinations(sorted(internal), drop):
            b2 = base - set(D)
            for r in range(1, 4):
                for X in combinations(sorted(external), r):
                    test(frozenset(X), f"conic+int-{drop}+ext{r}")
    res = {}
    for (tag, oid), c in sorted(agg.items()):
        res[f"{tag}|{oid}"] = c
        print(f"  {tag:24s} {oid:22s} {c}")
    json.dump(res, open('conic_family.json', 'w'))

if __name__ == '__main__':
    main()
