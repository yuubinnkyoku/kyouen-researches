#!/usr/bin/env python3
"""probe_cm5b.py - test the conjectured c=j-5 law on a wide grid.

Conjecture (empirical, from b<=4, m<=18, j<=12, z<=30):
  sigma = (m+b+j) mod 2
  z0(b,m) = (b+5) - |m-5|        [j=0 sandwich position]
  P(b,m) = (b+1) - |m-5|        [j-plateau]
  corners: (1,2): z0=5, P=3 / (1,3): P=2 / (2,2): P=2
  w(b,m,j) = max(P, z0 - 2*floor((j+1)/2))
  row is DEAD-PURE if P < 0 (m >= b+7 or small-m),
  else FIT (sandwich at w) / ECHO (parity chain at w) / PURE.
  ECHO(w): value 2 at all p <= w with p == w (mod 2), value 0 at other
  p < w, value sigma at p > w.

This script classifies every row against FIT@w / ECHO@w / PURE and
reports: counts, rows matching none (OTHER), and the echo/fit/pure
pattern per (b, d=m-b, j) for d-uniformity analysis.
EMPIRICAL PROBE ONLY - no proof claims."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def law_params(b, m):
    z0 = (b + 5) - abs(m - 5)
    P = (b + 1) - abs(m - 5)
    if (b, m) == (1, 2): z0, P = 5, 3
    if (b, m) == (1, 3): P = 2
    if (b, m) == (2, 2): P = 2
    return z0, P

def w_of(b, m, j):
    z0, P = law_params(b, m)
    return max(P, z0 - 2 * ((j + 1) // 2))

def rowvals(b, m, j, zmax):
    vals = {}
    for z in range(0, zmax + 1):
        R = m + b + 2*j + z - 5
        if R < 0:
            continue
        vals[z] = H(R, tuple(sorted((m, b) + (1,)*j, reverse=True)), z)
    return vals

def match_fit(vals, w, sg):
    return w in vals and all(
        v == (2 if z == w else ((1 ^ sg) if z < w else sg))
        for z, v in vals.items())

def match_echo(vals, w, sg):
    return all(
        v == (2 if (z <= w and (w - z) % 2 == 0) else (0 if z < w else sg))
        for z, v in vals.items())

def main():
    bmax = int(sys.argv[1]); mmax = int(sys.argv[2]); jmax = int(sys.argv[3]); zmax = int(sys.argv[4])
    counts = {'FIT': 0, 'ECHO': 0, 'PURE': 0, 'OTHER': 0}
    others = []
    pattern = {}   # (b, d, j) -> tag
    for b in range(1, bmax + 1):
        for m in range(max(b, 2), mmax + 1):
            for j in range(0, jmax + 1):
                sg = (m + b + j) % 2
                vals = rowvals(b, m, j, zmax)
                if not vals:
                    continue
                _, P = law_params(b, m)
                w = w_of(b, m, j)
                if all(v == sg for v in vals.values()):
                    tag = 'PURE'
                elif w >= 0 and match_fit(vals, w, sg):
                    tag = 'FIT'
                elif w >= 0 and match_echo(vals, w, sg):
                    tag = 'ECHO'
                else:
                    tag = 'OTHER'
                counts[tag] += 1
                pattern[(b, m - b, j)] = (tag, w)
                if tag == 'OTHER':
                    others.append((b, m, j, sg, w, dict(sorted(vals.items()))))
    print(f"counts: {counts}")
    print(f"OTHER rows ({len(others)}):")
    for (b, m, j, sg, w, vals) in others[:40]:
        print(f"  b={b} m={m} j={j} sig={sg} w={w} vals={vals}")
    # d-uniformity: for each (d,j), do all b agree?
    print("\nd-uniformity check (d>=4 expected uniform):")
    by_dj = {}
    for (b, d, j), (tag, w) in pattern.items():
        by_dj.setdefault((d, j), set()).add((tag, w))
    nonuni = [(d, j) for (d, j), s in sorted(by_dj.items()) if len(s) > 1]
    print(f"  non-uniform (d,j) pairs: {len(nonuni)}")
    for (d, j) in nonuni[:60]:
        print(f"   d={d} j={j}: {sorted(by_dj[(d,j)])}")
    # echo/fit pattern per (d, j<=5)
    print("\npattern map (d rows, j=0..5, b=1 first occurrence):")
    ds = sorted({d for (b, d, j) in pattern})
    for d in ds:
        cells = []
        for j in range(0, 6):
            s = {pattern[(b, d, j)][0] for b in range(1, bmax+1) if (b, d, j) in pattern}
            if len(s) == 1:
                cells.append(next(iter(s))[0])
            else:
                cells.append('?')
        print(f"  d={d:2d}: " + " ".join(cells))

if __name__ == "__main__":
    main()
