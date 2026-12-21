#!/usr/bin/env python3
"""Characterize the one-zero-secant orbits (15-0, 16-0, 16-1) via affine
blocking sets: fix the zero-secant line l0, affine points = 25 off-line
points, affine lines = the 30 lines != l0 (each meets l0 once, 5 affine pts).
S = affine \\ C is 4-safe iff C meets every affine line (then |L cap S| =
5 - |L cap C| <= 4). Classify all such S by published orbit."""
import json
from itertools import combinations
from explore import (PTS, LINES, through, mask_of, line_hist,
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
    assert len(affine) == 25
    alines = [L - l0 for L in LINES if L != l0]
    assert all(len(a) == 5 for a in alines) and len(alines) == 30
    aidx = {p: i for i, p in enumerate(affine)}
    linemasks = []
    for a in alines:
        m = 0
        for p in a:
            m |= 1 << aidx[p]
        linemasks.append(m)
    full = (1 << 25) - 1

    for k, expect in ((9, ('16-0', '16-1')), (10, ('15-0',))):
        counts = {}
        nonmax = [0]
        nonlocal_decl = True
        # enumerate k-subsets of 25 points meeting all 30 lines, with pruning:
        # recursive build ensuring coverage
        cov = [0] * 30
        chosen = []
        def rec(start, need_lines):
            nonlocal nonmax
            # need_lines: set of line indices not yet covered
            if len(chosen) == k:
                if not need_lines:
                    C = frozenset(chosen)
                    S = frozenset(affine) - C
                    m = mask_of(S)
                    oid = orbit_of.get(m)
                    if oid is None:
                        nonmax[0] += 1
                    else:
                        counts[oid] = counts.get(oid, 0) + 1
                return
            rem = k - len(chosen)
            # prune: each remaining line must be coverable: uncovered lines need points
            # quick prune: any line with all its remaining candidate points... simple:
            # count uncovered lines that can only be covered by points we may still choose
            for i in range(start, 25):
                # prune: line coverage feasibility - uncovered lines whose remaining
                # possible points within [i,25) plus chosen can't cover -> skip
                p = affine[i]
                chosen.append(p)
                pm = 1 << aidx[p]
                # recompute need_lines
                newneed = [li for li in need_lines if not (linemasks[li] & pm)]
                # feasibility: every uncovered line must intersect [i+1..25) unchosen or chosen
                ok = True
                for li in newneed:
                    lm = linemasks[li]
                    rest = lm & ~((1 << (i + 1)) - 1)
                    if not rest:
                        ok = False
                        break
                if ok:
                    rec(i + 1, newneed)
                chosen.pop()
        rec(0, list(range(30)))
        print(f"k={k}: classified {json.dumps(counts, sort_keys=True)}  nonmax-or-unsafe={nonmax[0]}  expected-orbits {expect}")
        json.dump({'k': k, 'counts': counts, 'nonmax': nonmax[0]}, open(f'ag_blocking_k{k}.json', 'w'))

if __name__ == '__main__':
    main()
