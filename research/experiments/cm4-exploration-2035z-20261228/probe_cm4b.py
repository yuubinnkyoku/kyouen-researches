#!/usr/bin/env python3
"""probe_cm4b.py - test the conjectured c=j-4 fit law on a wide grid.
Conjecture (empirical): row (b,m,j) is
  PURE  (all sigma)  or
  FIT   sandwich with z* = m-(b+1)-2*floor(j/2)  if j<=3
                       z* = m-2j+(3-b)           if j>=3
  or an ANOMALY (catalogued).
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def zlaw(b, m, j):
    if j <= 3:
        return m - (b + 1) - 2 * (j // 2)
    return m - 2 * j + (3 - b)

def row(b, m, j, zmax):
    sg = (m + b + j) % 2
    vals = {}
    for z in range(0, zmax + 1):
        R = m + b + 2*j + z - 4
        if R < 0:
            continue
        vals[z] = H(R, tuple(sorted((m, b) + (1,)*j, reverse=True)), z)
    return sg, vals

def classify(b, m, j, zmax):
    sg, vals = row(b, m, j, zmax)
    if not vals:
        return ('EMPTY', None, None)
    if all(v == sg for v in vals.values()):
        return ('PURE', None, sg)
    zs = zlaw(b, m, j)
    if zs is not None and zs >= 0 and all(
        v == (2 if z == zs else ((1 ^ sg) if z < zs else sg)) for z, v in vals.items()):
        return ('FIT', zs, sg)
    # try any sandwich fit (to catch fit rows where the law fails)
    for zstar in [z for z in vals if vals[z] == 2]:
        if all(v == (2 if z == zstar else ((1 ^ sg) if z < zstar else sg)) for z, v in vals.items()):
            return ('FIT_OTHER', zstar, sg)
    return ('ANOM', None, sg)

def main():
    bmax = int(sys.argv[1]); mmax = int(sys.argv[2]); jmax = int(sys.argv[3]); zmax = int(sys.argv[4])
    counts = {'PURE': 0, 'FIT': 0, 'FIT_OTHER': 0, 'ANOM': 0}
    anoms = []
    lawmiss = []
    for b in range(1, bmax + 1):
        for m in range(max(b, 2), mmax + 1):
            for j in range(0, jmax + 1):
                tag, zs, sg = classify(b, m, j, zmax)
                counts[tag] += 1
                if tag == 'ANOM':
                    anoms.append((b, m, j, sg))
                if tag == 'FIT_OTHER':
                    lawmiss.append((b, m, j, zs, zlaw(b, m, j)))
    print(f"counts: {counts}")
    print(f"ANOM rows ({len(anoms)}):")
    for a in anoms:
        print("  ", a)
    print(f"FIT_OTHER (law miss) rows ({len(lawmiss)}):")
    for a in lawmiss:
        print("  ", a)

if __name__ == "__main__":
    main()
