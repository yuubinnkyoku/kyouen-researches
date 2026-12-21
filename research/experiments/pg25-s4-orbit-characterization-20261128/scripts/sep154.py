#!/usr/bin/env python3
"""Separator between 15-3 and 15-4 among collinear-single 3+3 configs,
plus config invariants for 15-1."""
import json
from itertools import combinations
from explore import (LINES, through, line_thru, mask_of, is_maximal,
                     build_group, perm_apply_mask)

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
    agg = {}
    for v in range(31):
        pl = through[v]
        plpts = [sorted(set(L) - {v}) for L in pl]
        nlines = [L for L in LINES if v not in L]
        for mset in combinations(range(6), 3):
            nset = tuple(i for i in range(6) if i not in mset)
            for e0 in plpts[mset[0]]:
                for e1 in plpts[mset[1]]:
                    for e2 in plpts[mset[2]]:
                        E = frozenset((e0, e1, e2))
                        basem = set()
                        for i in mset:
                            basem |= set(plpts[i])
                        basem -= E
                        # collinear singles
                        for l in nlines:
                            sE = len(l & E)
                            if sE >= 2:
                                s = frozenset(l & set(plpts[nset[0]]) |
                                              l & set(plpts[nset[1]]) |
                                              l & set(plpts[nset[2]]))
                                if len(s) != 3:
                                    continue
                                S = frozenset(basem | s)
                                m = mask_of(S)
                                oid = orbit_of.get(m)
                                if oid:
                                    # invariants: is v on l? (no) ; does l contain E-points?
                                    # singles vs E on l: |l ∩ E| == sE
                                    key = (oid, 'col', sE, v in l, len(l & E) == sE)
                                    agg[str(key)] = agg.get(str(key), 0) + 1
                        # non-collinear singles (15-1 configs): record |line(s_i,s_j) ∩ E| multiset
                        n0, n1, n2 = [plpts[i] for i in nset]
                        for a in n0:
                            for b in n1:
                                Lab = line_thru(a, b)
                                col3 = (set(Lab) & set(n2))
                                for c in n2:
                                    if c in col3:
                                        continue
                                    if not (line_thru(a, c) & E) or not (line_thru(b, c) & E):
                                        continue
                                    S = frozenset(basem | {a, b, c})
                                    m = mask_of(S)
                                    oid = orbit_of.get(m)
                                    if oid:
                                        hE = sorted(len(line_thru(x, y) & E) for x, y in
                                                    ((a, b), (a, c), (b, c)))
                                        key = (oid, 'noncol', tuple(hE))
                                        agg[str(key)] = agg.get(str(key), 0) + 1
    for k in sorted(agg):
        print(k, agg[k])

if __name__ == '__main__':
    main()
