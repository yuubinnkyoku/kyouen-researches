#!/usr/bin/env python3
"""Print full family-B config details for the 15-2 and 15-4 reps."""
import json
from explore import LINES, through, line_thru, mask_of, pts_of

def main():
    data = json.load(open('ref/orbits25s4.json'))
    for oid in (2, 4):
        o = data['sizes']['15']['orbits'][oid]
        m = int(o['rep'], 16)
        S = pts_of(m)
        print(f"=== 15-{oid} rep {o['rep']}")
        for v in range(31):
            pat = tuple(sorted(len(through[v][k] & S) for k in range(6)))
            if pat == (2, 2, 2, 2, 3, 4):
                print(f" anchor v={v}")
                four = three = None
                for k in range(6):
                    L = through[v][k]
                    cnt = len(L & S)
                    off = sorted(L - S - {v})
                    if cnt == 4:
                        four = (k, sorted(L & S), off)
                    elif cnt == 3:
                        three = (k, sorted(L & S), off)
                    else:
                        print(f"   pair-line {k}: S {sorted(L & S)}  missed {off}")
                print(f"   4-line {four[0]}: S {four[1]}  excluded {four[2]}")
                print(f"   3-line {three[0]}: S {three[1]}  excluded {three[2]}")
                E = set(four[2]) | set(three[2])
                print(f"   E = {sorted(E)}  collinear: {len(line_thru(sorted(E)[0], sorted(E)[1]) & E) == 3}")
                # transversal E-hit profile and: for each transversal, hits breakdown
                # check: lines through pairs of E-points and their relation to pair-lines
                e4 = four[2][0]
                x, y = three[2]
                print(f"   line(e4,x) = {sorted(line_thru(e4,x))}, contains y: {y in line_thru(e4,x)}")
                # for each pair-line, do its chosen points relate to E-lines?
                for k in range(6):
                    L = through[v][k]
                    if len(L & S) == 2 and len(L & S) + 0 == 2:
                        pass
                break

if __name__ == '__main__':
    main()
