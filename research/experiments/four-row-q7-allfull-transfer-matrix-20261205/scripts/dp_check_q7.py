#!/usr/bin/env python3
"""dp_check_q7.py — independent sparse-dict Python implementation of the
q=7 4 x m all-full (wall, Sigma=24) count N(m,24).

Model: every row exactly 6 stones; every local 8-point circle C_t
(rows 0,3 -> cols t+1,t+2; rows 1,2 -> cols t,t+3) has <= 6 stones.
Wall maximal <=> safe (all-full lemma).  Counts are exact Python ints
(no modular arithmetic, no CRT) — a fully independent arithmetic path
from wall_q7_dp.js (which uses 3-prime CRT).

Usage: python3 dp_check_q7.py <m> [<m> ...]
"""
import sys
from itertools import product

WIN = {}
for a, b, c, d in product(range(16), repeat=4):
    WIN[(a, b, c, d)] = (
        (b & 1) + (c & 1)
        + ((a >> 1) & 1) + ((d >> 1) & 1)
        + ((a >> 2) & 1) + ((d >> 2) & 1)
        + ((b >> 3) & 1) + ((c >> 3) & 1)
    )


def n_m24(m):
    # state: (p0, p1, p2, s0, s1, s2, s3) after processing columns 0..c
    # where p0,p1,p2 are the last three column patterns and s_y row counts.
    cur = {}
    for pats in product(range(16), repeat=3):
        s = tuple(sum((p >> y) & 1 for p in pats) for y in range(4))
        if max(s) <= 6:
            cur[(pats[0], pats[1], pats[2]) + s] = 1
    for col in range(3, m):
        nxt = {}
        remaining = m - col  # columns col..m-1 still to add (incl. this one)
        minS = max(0, 6 - remaining)
        for (p0, p1, p2, s0, s1, s2, s3), v in cur.items():
            if min(s0, s1, s2, s3) < minS:
                continue
            for q in range(16):
                if WIN[(p0, p1, p2, q)] > 6:
                    continue
                ns = (s0 + (q & 1), s1 + ((q >> 1) & 1), s2 + ((q >> 2) & 1), s3 + ((q >> 3) & 1))
                if max(ns) > 6:
                    continue
                key = (p1, p2, q) + ns
                nxt[key] = nxt.get(key, 0) + v
        cur = nxt
    total = 0
    for (p0, p1, p2, s0, s1, s2, s3), v in cur.items():
        if (s0, s1, s2, s3) == (6, 6, 6, 6):
            total += v
    return total


def main():
    for m in map(int, sys.argv[1:]):
        print({"m": m, "n_m24": n_m24(m)})


if __name__ == "__main__":
    main()
