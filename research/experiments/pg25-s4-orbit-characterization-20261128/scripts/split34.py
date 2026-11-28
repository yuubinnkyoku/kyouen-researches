#!/usr/bin/env python3
"""Find the parameter condition separating orbit 16-3 from 16-4 within the
pencil-grid family (unique representation (v, {l1,l2}, e_1..e_4))."""
import json
from itertools import combinations
from explore import (PTS, LINES, through, line_thru, mask_of,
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
    pencil = through
    # aggregated: (orbit, invariant) -> count
    agg = {}
    examples = {}
    for v in range(31):
        plines = pencil[v]
        for M in combinations(range(6), 4):
            ms = [plines[i] for i in M]
            cand = [[p for p in m if p != v] for m in ms]
            # excluded point = the one of 5 not chosen
            for i0, c0 in enumerate(combinations(cand[0], 4)):
                e0 = [p for p in cand[0] if p not in c0][0]
                for i1, c1 in enumerate(combinations(cand[1], 4)):
                    e1 = [p for p in cand[1] if p not in c1][0]
                    for i2, c2 in enumerate(combinations(cand[2], 4)):
                        e2 = [p for p in cand[2] if p not in c2][0]
                        base = set(c0) | set(c1) | set(c2)
                        for i3, c3 in enumerate(combinations(cand[3], 4)):
                            e3 = [p for p in cand[3] if p not in c3][0]
                            S = frozenset(base | set(c3))
                            m = mask_of(S)
                            oid = orbit_of[m]
                            E = [e0, e1, e2, e3]
                            # invariants of the 4 excluded points
                            # triples collinear?
                            t3 = 0
                            for ta in combinations(E, 3):
                                if len(line_thru(ta[0], ta[1]) & set(ta)) == 3:
                                    t3 += 1
                            # does any line through two e's pass through v? (impossible: e's not collinear w/ v across lines? two e's + v: e_i,e_j,v collinear iff e_j on line v e_i = m_i -> e_j in m_i, impossible unless i=j)
                            key = (oid, t3)
                            agg[key] = agg.get(key, 0) + 1
                            if key not in examples:
                                examples[key] = (v, sorted(int(x in c) for c in []) )
    print("(orbit, collinear-triples-among-e) -> count:")
    for k in sorted(agg):
        print(" ", k, agg[k])
    json.dump({str(k): v for k, v in agg.items()}, open('split34_invariant.json', 'w'))

if __name__ == '__main__':
    main()
