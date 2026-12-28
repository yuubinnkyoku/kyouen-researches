#!/usr/bin/env python3
"""verify_cm6_2part.py - wide-grid verification of the 2-part family (m,1^j)
law on the c=j-6 line. R = m+2j+z-6 >= 0, sig = (m+j)%2.

LAW (empirical):
  m = 1: the all-ones family A7 (K3698, PROVED): X=(1^{j+1}), k=j+1:
         k=1: 0@5,2@6,1@>=7; k=2: 2@4 else 0; k=3: 2@{2,4},0@{1,3},1@>=5;
         k>=4: sandwich@4 (2@4, 1^sig@z<4, sig@z>4)
  m = 2: j in {0,1}: ECHO(5,0); j in {2,3}: ECHO(3,0); j>=4: SANDWICH@3
  m = 3: j=0: ECHO(6,0); j=1: ECHO(4,0); j=2: PURE; j in {3,4}: ECHO(2,0);
         j>=5: SANDWICH@2
  m = 4: j in {0,1}: ECHO(5,0); j in {2,3}: ECHO(3,0); j=4: ECHO(1,0);
         j>=5: SANDWICH@1
  m = 5: j=0: ECHO(6,0); j=1: S@6; j=2: ECHO(4,0); j=3: S@4; j=4: ECHO(2,0);
         j>=5: SANDWICH@2
  m = 6: j in {0,1}: ECHO(5,0); j in {2,3}: ECHO(3,0); j=4: ECHO(1,0);
         j>=5: SANDWICH@1
  m = 7: j in {0,2,4}: PURE; j in {1,3}: ECHO(4,0)/(2,0); j>=5: SANDWICH@0
  m >= 8: PURE(sig) for ALL j.

ECHO(w,lo): 2@{z: lo<=z<=w, z==w mod 2}, 0@other z<=w, sig@z>w.
EMPIRICAL - this script tests the law wide. m=1 rows are A7 (proved)."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def claim(m, j, z):
    sg = (m + j) % 2
    def sandwich(w):
        if z == w: return 2
        return (1 ^ sg) if z < w else sg
    def echo(w, lo=0):
        if z > w: return sg
        if z >= lo and (z - w) % 2 == 0: return 2
        return 0
    if m == 1:
        k = j + 1
        if k == 1: return (0 if z == 5 else (2 if z == 6 else 1))
        if k == 2: return 2 if z == 4 else 0
        if k == 3:
            if z in (2, 4): return 2
            if z in (1, 3): return 0
            return 1
        return sandwich(4)
    if m == 2:
        if j <= 1: return echo(5)
        if j <= 3: return echo(3)
        return sandwich(3)
    if m == 3:
        if j == 0: return echo(6)
        if j == 1: return echo(4)
        if j == 2: return sg
        if j <= 4: return echo(2)
        return sandwich(2)
    if m == 4:
        if j <= 1: return echo(5)
        if j <= 3: return echo(3)
        if j == 4: return echo(1)
        return sandwich(1)
    if m == 5:
        if j == 0: return echo(6)
        if j == 1: return sandwich(6)
        if j == 2: return echo(4)
        if j == 3: return sandwich(4)
        if j == 4: return echo(2)
        return sandwich(2)
    if m == 6:
        if j <= 1: return echo(5)
        if j <= 3: return echo(3)
        if j == 4: return echo(1)
        return sandwich(1)
    if m == 7:
        if j == 1: return echo(4)
        if j == 3: return echo(2)
        if j <= 4: return sg
        return sandwich(0)
    return sg  # m >= 8: PURE

def check(m, j, zmax):
    BAD = 0; TOT = 0
    for z in range(0, zmax + 1):
        R = m + 2*j + z - 6
        if R < 0:
            continue
        TOT += 1
        got = H(R, tuple(sorted((m,) + (1,)*j, reverse=True)), z)
        want = claim(m, j, z)
        if got != want:
            BAD += 1
            if BAD <= 5:
                print(f"BAD m={m} j={j} z={z}: engine={got} law={want}")
    return BAD, TOT

if __name__ == "__main__":
    BAD = 0; TOT = 0
    # wide grid: m=1..40, j=0..24, z<=80
    for m in range(1, 41):
        for j in range(0, 25):
            bad, tot = check(m, j, 80)
            BAD += bad; TOT += tot
    print(f"wide grid: cells={TOT} BAD={BAD}", flush=True)
    # deep-z spots
    for m in [1, 2, 3, 5, 8, 12, 20, 40]:
        for j in [0, 2, 5, 10, 20]:
            bad, tot = check(m, j, 200)
            BAD += bad; TOT += tot
    # deep-j spots
    for m in [1, 2, 3, 4, 5, 6, 7, 8, 9, 15, 30]:
        for j in range(0, 41):
            bad, tot = check(m, j, 60)
            BAD += bad; TOT += tot
    print(f"TOTAL cells={TOT} BAD={BAD}")
    print("ALL PASS" if BAD == 0 else "FAILED")
