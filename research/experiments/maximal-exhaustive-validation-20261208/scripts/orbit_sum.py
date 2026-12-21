#!/usr/bin/env python3
"""Summarize D4 orbit sizes of WITNESS lines emitted by search2.js.

Usage: python3 orbit_sum.py <N> <logfile>
Prints orbit-size histogram and total configuration count (sum of orbit sizes),
for comparison with published raw counts (e.g. K0030's 6x6 distribution).
"""
import re
import sys
from collections import Counter

def d4maps(N):
    fs = [
        lambda x, y: (x, y), lambda x, y: (N-1-x, y), lambda x, y: (x, N-1-y),
        lambda x, y: (N-1-x, N-1-y), lambda x, y: (y, x), lambda x, y: (N-1-y, x),
        lambda x, y: (y, N-1-x), lambda x, y: (N-1-y, N-1-x)]
    out = []
    for f in fs:
        arr = [0] * (N * N)
        for y in range(N):
            for x in range(N):
                nx, ny = f(x, y)
                arr[x + y * N] = nx + ny * N
        out.append(arr)
    return out

def main():
    N = int(sys.argv[1])
    maps = d4maps(N)
    wits = []
    for line in open(sys.argv[2]):
        m = re.match(r'WITNESS \[(\d+(?:,\d+)*)\]', line)
        if m:
            wits.append(tuple(int(v) for v in m.group(1).split(',')))
    sizes = Counter()
    total = 0
    for w in wits:
        imgs = {tuple(sorted(mp[p] for p in w)) for mp in maps}
        sizes[len(imgs)] += 1
        total += len(imgs)
    print(f'orbits: {len(wits)}  size histogram: {dict(sorted(sizes.items()))}')
    print(f'total configurations (sum of orbit sizes): {total}')

main()
