#!/usr/bin/env python3
"""Extract detailed local structure at the special pencil center for orbits
14, 15-1, 15-2, 15-3 to find explicit constructions."""
import json
from itertools import combinations
from explore import (LINES, through, line_thru, mask_of, pts_of)

def main():
    data = json.load(open('ref/orbits25s4.json'))
    targets = {
        ('14', 0): (False, (2, 2, 2, 2, 2, 4)),
        ('15', 1): (False, (1, 1, 1, 4, 4, 4)),
        ('15', 2): (False, (2, 2, 2, 2, 3, 4)),
        ('15', 3): (False, (1, 1, 1, 4, 4, 4)),
    }
    for (size, oid), (wantIn, pat) in targets.items():
        o = data['sizes'][size]['orbits'][oid]
        S = pts_of(int(o['rep'], 16))
        print(f"===== size-{size} orbit{oid}, S = {sorted(S)}")
        for v in range(31):
            p = tuple(sorted(len(through[v][k] & S) for k in range(6)))
            if p == pat and (v in S) == wantIn:
                print(f" special v = {v} (in S: {v in S})")
                lines_with = []
                for k in range(6):
                    L = through[v][k]
                    pts = sorted(L & S)
                    lines_with.append((pts, sorted(L - S - {v})))
                for pts, off in lines_with:
                    print(f"   pencil line: S-pts {pts}  non-v non-S pts {off}")
                # cross structure among the S points
                Sp = sorted(S)
                # group points by pencil line
                groups = [pts for pts, off in lines_with if pts]
                print("   groups:", groups)
                # collinear triples among S not through v?
                triples = []
                for t in combinations(Sp, 3):
                    if v in t:
                        continue
                    L = line_thru(t[0], t[1])
                    if len(L & set(t)) == 3:
                        triples.append(t)
                print(f"   collinear triples in S (not thru v): {len(triples)}")
                for t in triples:
                    print("     ", t, "line contains v:", v in line_thru(t[0], t[1]))
                break

if __name__ == '__main__':
    main()
