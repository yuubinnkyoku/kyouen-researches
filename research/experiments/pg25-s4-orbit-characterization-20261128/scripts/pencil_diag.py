#!/usr/bin/env python3
"""Pencil-profile diagnostics for the remaining orbits (14, 15-1, 15-2, 15-3):
for every point v, the multiset of |L cap S| over the 6 lines through v.
Reveals near-grid / partial-pencil structures."""
import json
from explore import (LINES, through, mask_of, pts_of, line_hist)

def main():
    data = json.load(open('ref/orbits25s4.json'))
    targets = [('14', 0), ('15', 1), ('15', 2), ('15', 3)]
    for size, oid in targets:
        o = data['sizes'][size]['orbits'][oid]
        S = pts_of(int(o['rep'], 16))
        print(f"=== size-{size} orbit{oid} hist={line_hist(int(o['rep'],16))}")
        prof_count = {}
        for v in range(31):
            pat = tuple(sorted(len(through[v][k] & S) for k in range(6)))
            inS = v in S
            prof_count[(pat, inS)] = prof_count.get((pat, inS), 0) + 1
        for (pat, inS), c in sorted(prof_count.items()):
            print(f"  v in S={inS}: pencil counts {list(pat)}  x{c}")
        # 1-secant line structure
        sc = [len(L & S) for L in LINES]
        ones = [LINES[i] for i, c in enumerate(sc) if c == 1]
        # concurrency of the 1-secant lines
        import itertools as it
        conc = {}
        for a, b in it.combinations(range(len(ones)), 2):
            inter = ones[a] & ones[b]
            conc[len(inter)] = conc.get(len(inter), 0) + 1
        # points on >=2 of the 1-secant lines
        onp = {}
        for L in ones:
            for p in L:
                onp[p] = onp.get(p, 0) + 1
        multi = {p: c for p, c in onp.items() if c >= 2}
        solo = [sorted(L & S)[0] for L in ones]
        print(f"  1-secants: {len(ones)} lines, pairwise inter {conc}, points on >=2 of them: { {p:c for p,c in sorted(multi.items())} }")
        print(f"  their S-points: {sorted(solo)}  (S-points on >=2 one-secants: {sorted(set(solo) & set(multi))})")

if __name__ == '__main__':
    main()
