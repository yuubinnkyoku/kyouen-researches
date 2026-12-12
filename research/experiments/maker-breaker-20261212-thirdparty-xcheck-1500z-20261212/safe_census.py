#!/usr/bin/env python3
# safe_census.py — independent census of quad-free ("safe") point sets on the
# n=3 and n=4 grids (all 2^(n^2) masks), establishing K_n = max safe-set size.
# The README uses K_3 = 5 and K_4 = 7 for its upper-bound argument
# (k > K_n  =>  breaker).  Uses the Bareiss quads from quads_sha_check.
import itertools
from quads_sha_check import quads_masks

def census(n):
    masks = quads_masks(n)
    npts = n * n
    qat = [[] for _ in range(npts)]
    for m in masks:
        for i in range(npts):
            if m >> i & 1:
                qat[i].append(m & ~(1 << i))
    safe = bytearray([1]) * (1 << npts)  # safe[s] == 1 iff s is quad-free
    safe = bytearray(1 << npts)
    # DP over subsets: s is safe iff s \ {lowest bit} is safe and that bit
    # does not complete a quad inside s.
    safe[0] = 1
    maxsize = 0
    counts = {}
    for s in range(1, 1 << npts):
        low = s & -s
        i = low.bit_length() - 1
        rest = s ^ low
        ok = safe[rest]
        if ok:
            for t in qat[i]:
                if rest & t == t:
                    ok = 0
                    break
        safe[s] = ok
        if ok:
            c = bin(s).count('1')
            maxsize = max(maxsize, c)
            counts[c] = counts.get(c, 0) + 1
    return maxsize, counts

def main():
    for n in (3, 4):
        mx, counts = census(n)
        print(f"n={n}: K_n = {mx}; safe-set counts by size: {dict(sorted(counts.items()))}")
    # expected: K_3 = 5, K_4 = 7 (README "Proof versus computation" table)

if __name__ == '__main__':
    main()
