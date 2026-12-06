#!/usr/bin/env python3
"""Independent pair-based counter for safe full-row configs (system 2b).

Different algorithmic path from the JS DFS: enumerate row-pairs A=(R0,R1)
and B=(R2,R3); a config is safe iff v_C(A) + w_C(B) <= 4 for every catalog
circle C. For each A only circles with v_C >= 1 can be violated.
Used to cross-check the JS count mode at m=7 (expect 257) and m=8.
"""
import json
import sys
from itertools import combinations


def count_safe(m, circles):
    NC = len(circles)
    cols = list(combinations(range(m), 4))
    NS = len(cols)
    # per (row y, subset index): dict circle -> delta
    inc = []
    for y in range(4):
        row_inc = []
        for s in cols:
            d = {}
            for C, c in enumerate(circles):
                n = len(set(s) & set(c[y]))
                if n:
                    d[C] = n
            row_inc.append(d)
        inc.append(row_inc)

    def pair_vec(y1, y2):
        """all (s1, s2) pairs with merged circle counts"""
        out = []
        for i1 in range(NS):
            d1 = inc[y1][i1]
            for i2 in range(NS):
                d2 = inc[y2][i2]
                v = dict(d1)
                for C, n in d2.items():
                    v[C] = v.get(C, 0) + n
                out.append((i1, i2, v))
        return out

    As = pair_vec(0, 1)
    Bs = pair_vec(2, 3)
    total = 0
    for (i1, i2, v) in As:
        # circles with v >= 1: only these can reach 5 with B
        # (v <= 4 always; need w <= 4 - v for v >= 1)
        rel = [(C, 4 - n) for C, n in v.items()]
        if not rel:
            total += len(Bs)
            continue
        for (j1, j2, w) in Bs:
            ok = True
            for C, lim in rel:
                if w.get(C, 0) > lim:
                    ok = False
                    break
            if ok:
                total += 1
    return total


def main():
    d = json.load(open("catalog.json"))
    out = {}
    for m in [int(a) for a in sys.argv[1:]] or [7, 8]:
        n = count_safe(m, d[str(m)]["circles"])
        print(f"m={m}: pair-based count={n}")
        out[m] = n
    json.dump(out, open("crosscheck_count.json", "w"))


if __name__ == "__main__":
    main()
