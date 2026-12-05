#!/usr/bin/env python3
# v_indep.py — independent V-fixed wall counter (all rows column-palindromic),
# built on the independent Fraction-circumcenter catalog (hmirror_indep).
# Plain DFS over palindromic 5-subsets only, running per-circle sums.
# A palindromic 5-subset of {0..m-1} is 2 mirror pairs + the center column
# (5 is odd, so the unpaired element must be its own mirror, i.e. the center).
import sys
from itertools import combinations
sys.path.insert(0, '.')
from hmirror_indep import build_circles, row_masks


def main():
    m = int(sys.argv[1])
    circles = build_circles(m, 6)
    rm = row_masks(circles)
    NC = len(rm)
    pairs = [(x, m - 1 - x) for x in range(m // 2)]
    center = (m - 1) // 2
    pal = []
    for (a, b) in combinations(pairs, 2):
        mask = (1 << a[0]) | (1 << a[1]) | (1 << b[0]) | (1 << b[1]) | (1 << center)
        pal.append(mask)
    st = [[[bin(s & rm[id][y]).count('1') for id in range(NC)] for s in pal] for y in range(4)]
    n = len(pal)
    V = 0
    for i0 in range(n):
        s0 = st[0][i0]
        for i1 in range(n):
            s01 = [s0[id] + st[1][i1][id] for id in range(NC)]
            if max(s01) > 5:
                continue
            for i2 in range(n):
                s012 = [s01[id] + st[2][i2][id] for id in range(NC)]
                if max(s012) > 5:
                    continue
                for i3 in range(n):
                    s3 = st[3][i3]
                    ok = True
                    for id in range(NC):
                        if s012[id] + s3[id] > 5:
                            ok = False
                            break
                    if ok:
                        V += 1
    print({'q': 6, 'm': m, 'NC': NC, 'palSubs': n, 'V': V})


if __name__ == '__main__':
    main()
