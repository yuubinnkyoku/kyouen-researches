#!/usr/bin/env python3
"""Invariants of the affine blocking set C for the one-zero-secant orbits.
For k=9: separate 16-0 / 16-1 / grid-inherited cases by invariants of C.
For k=10: separate 15-0 (maximal S) from non-maximal cases by invariants."""
import json
from itertools import combinations
from explore import (LINES, through, line_thru, mask_of,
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
    l0 = LINES[0]
    affine = sorted(set(range(31)) - l0)
    alines = [L - l0 for L in LINES if L != l0]
    aidx = {p: i for i, p in enumerate(affine)}
    linemasks = []
    for a in alines:
        m = 0
        for p in a:
            m |= 1 << aidx[p]
        linemasks.append(m)

    for k in (9, 10):
        agg = {}
        examples = {}
        chosen = []
        def rec(start, need):
            if len(chosen) == k:
                if not need:
                    C = frozenset(chosen)
                    S = frozenset(affine) - C
                    oid = orbit_of.get(mask_of(S), 'NONMAX')
                    # invariants of C
                    hC = [0]*6
                    for a in alines:
                        hC[len(a & C)] += 1
                    # collinear triples in C
                    t3 = 0
                    Cl = sorted(C)
                    for ta in combinations(Cl, 3):
                        if len(line_thru(ta[0], ta[1]) & set(ta)) == 3:
                            t3 += 1
                    # max collinear (points of C on a line)
                    mx = max(len(a & C) for a in alines)
                    key = (oid, mx, t3, tuple(hC[1:]))
                    agg[key] = agg.get(key, 0) + 1
                    if key not in examples:
                        examples[key] = sorted(C)
                return
            for i in range(start, 25):
                p = affine[i]
                chosen.append(p)
                pm = 1 << aidx[p]
                newneed = [li for li in need if not (linemasks[li] & pm)]
                ok = True
                for li in newneed:
                    if not (linemasks[li] & ~((1 << (i + 1)) - 1)):
                        ok = False
                        break
                if ok:
                    rec(i + 1, newneed)
                chosen.pop()
        rec(0, list(range(30)))
        print(f"=== k={k}")
        for key in sorted(agg, key=lambda t: (t[0], t[1], t[2])):
            oid, mx, t3, h = key
            print(f"  {oid}: maxline={mx} triples={t3} histC(1..5)={list(h)} count={agg[key]}")
        json.dump({str(k2): v for k2, v in agg.items()}, open(f'agC_inv_k{k}.json', 'w'))
        json.dump({str(k2): v for k2, v in examples.items()}, open(f'agC_ex_k{k}.json', 'w'))

if __name__ == '__main__':
    main()
