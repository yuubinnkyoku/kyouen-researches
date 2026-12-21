#!/usr/bin/env python3
# wall_q6_indep.py — independent verification of N(m,20) for q=6 on 4 x m,
# using the independent Fraction-circumcenter circle catalog from
# hmirror_indep.py (a completely different circle construction from the
# published algebraic-key engine) and a plain 4-row DFS with running
# per-circle sums (no bitsets, no inclusion-exclusion — different algorithm
# structure from wall_q6.js). Practical for m <= 8.
#   usage: python3 wall_q6_indep.py <m>
import sys
from itertools import combinations
sys.path.insert(0, '.')
from hmirror_indep import build_circles, row_masks


def popcount(v):
    return bin(v).count('1')


def main():
    m = int(sys.argv[1])
    circles = build_circles(m, 6)
    rm = row_masks(circles)
    NC = len(rm)
    subs5 = [sum(1 << x for x in c) for c in combinations(range(m), 5)]
    # per-row, per-subset, per-circle counts
    st = [[[popcount(s & rm[id][y]) for id in range(NC)] for s in subs5] for y in range(4)]

    def flip(s):
        f = 0
        for x in range(m):
            if s & (1 << x):
                f |= 1 << (m - 1 - x)
        return f

    N = H = R = V = 0
    n = len(subs5)
    for i0 in range(n):
        s0 = st[0][i0]
        for i1 in range(n):
            s01 = [s0[id] + st[1][i1][id] for id in range(NC)]
            if max(s01) > 5:
                continue
            for i2 in range(n):
                s2 = st[2][i2]
                s012 = [s01[id] + s2[id] for id in range(NC)]
                if max(s012) > 5:
                    continue
                for i3 in range(n):
                    s3 = st[3][i3]
                    ok = True
                    for id in range(NC):
                        if s012[id] + s3[id] > 5:
                            ok = False
                            break
                    if not ok:
                        continue
                    N += 1
                    if i0 == i3 and i1 == i2:
                        H += 1
                    if subs5[i3] == flip(subs5[i0]) and subs5[i2] == flip(subs5[i1]):
                        R += 1
                    if all(subs5[i] == flip(subs5[i]) for i in (i0, i1, i2, i3)):
                        V += 1
    print({'q': 6, 'm': m, 'NC': NC, 'N': N, 'H': H, 'R': R, 'V': V})


if __name__ == '__main__':
    main()
