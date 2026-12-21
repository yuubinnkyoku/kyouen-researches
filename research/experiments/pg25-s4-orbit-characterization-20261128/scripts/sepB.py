#!/usr/bin/env python3
"""Separator invariants within family B (configs for 15-0, 15-2, 15-4).
For each classified distinct mask, recover the unique anchor v (pencil
profile [2,2,2,2,3,4]) and the excluded-point set E (1 on the 4-line, 2 on
the 3-line), then test candidate invariants."""
import json
from itertools import combinations
from explore import (LINES, through, line_thru, build_group, perm_apply_mask)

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
    seen = set()
    for line in open('famB.txt'):
        m = int(line.split()[0], 16)
        if m in seen:
            continue
        seen.add(m)
        oid = orbit_of[m]
        S = frozenset(i for i in range(31) if m >> i & 1)
        # find anchor
        for v in range(31):
            pat = tuple(sorted(len(through[v][k] & S) for k in range(6)))
            if pat == (2, 2, 2, 2, 3, 4):
                break
        else:
            agg[(oid, 'NO-ANCHOR')] = agg.get((oid, 'NO-ANCHOR'), 0) + 1
            continue
        E = []
        for k in range(6):
            L = through[v][k]
            off = sorted(L - S - {v})
            cnt = len(L & S)
            if cnt == 4:
                e4 = off[0]
            elif cnt == 3:
                e3 = off  # 2 points
        E = set(e3) | {e4}
        # invariants
        # 1. E collinear?
        colE = len(line_thru(sorted(E)[0], sorted(E)[1]) & E) == 3
        # 2. does the 3-line pair e3: line e3a-e3b is the 3-line itself.
        # 3. is e4 on the line through... check line(e4, e3a), line(e4, e3b) hit patterns
        # 4. number of transversals containing >=2 E points? just record colE and whether
        #    e4 lies on a line with both e3s (colE covers)
        # 5. the 4 pair-lines: their missed points structure: count lines not thru v
        #    with |L cap E| values
        histE = [0]*4
        for L in LINES:
            if v in L:
                continue
            histE[len(L & E)] += 1
        key = (oid, colE, tuple(histE[1:]))
        agg[key] = agg.get(key, 0) + 1
    for k in sorted(agg, key=lambda t: str(t)):
        print(k, agg[k])

if __name__ == '__main__':
    main()
