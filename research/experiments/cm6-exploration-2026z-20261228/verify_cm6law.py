#!/usr/bin/env python3
"""verify_cm6law.py - wide-grid verification of the c=j-6 (m,b,1^j) family law.
EMPIRICAL LAW (induced from probes, b=1..4; this script tests it wide):

Let d = m-b (>= 0), sig = (m+b+j) % 2, R = m+b+2j+z-6 >= 0.

Case A: d >= 5  (row depends only on (d,j) -- d-uniformity):
    w = d-1-2*floor(j/2)  if j <= 6    (slow decay, 2 per 2j)
    w = d+5-2*j          if j >= 7    (fast decay, 2 per j)
  (equivalently w = min of the two; they agree at j=6)
    - w < 0: PURE(sig)
    - exception cells (w >= 0):
        (d=5, j=0,2,4): PURE          (d=5, j=1,3): ECHO(w, lo=0)
        (d=6, j=0..4):  ECHO(w, lo=0)
        (d=7, j=0,2,4): ECHO(w, lo=0)
    - otherwise: SANDWICH@w: 2@w, 1^sig @ z<w, sig @ z>w

Case B: d <= 4 and m+b >= 8: PURE(sig) for ALL j.

Case C: d <= 4 and m+b <= 7: finite table of 10 pairs + (1,1)=A8:
    T5  (E5-row):  (3,1),(5,1),(2,2),(4,2),(3,3):
         j=0,1: ECHO(5,0); j=2,3: ECHO(3,0); j=4: ECHO(1,0); j=5: S@1; j>=6: PURE
    T6S: (4,1),(3,2):
         j=0: ECHO(6,0); j=1: S@6; j=2: ECHO(4,0); j=3: S@4; j=4: ECHO(2,0);
         j=5: S@2; j=6: S@0; j>=7: PURE
    T4P: (4,3),(5,2) [(2,1) same but j=0: ECHO(6,0)]:
         j=0,2,4: PURE; j=1: ECHO(4,0); j=3: ECHO(2,0); j=5: S@0; j>=6: PURE
    (1,1): the all-ones family A8 (K3700): k=j+2:
           j=0: 2@5; j=1: 2@{3,5},1@>=6; j=2: 2@{1,3}; j=3: 2@{1,3},1@>=4;
           j=4: 2@1; j=5: 2@1,1@>=2; j>=6: pure parity (j%2)

ECHO(w,lo): 2 @ {z: lo<=z<=w, z==w mod 2}, 0 @ other z<=w, sig @ z>w.
All claims restricted to the domain R >= 0.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def claim(m, b, j, z):
    d = m - b
    sg = (m + b + j) % 2
    def sandwich(w):
        if z == w: return 2
        return (1 ^ sg) if z < w else sg
    def echo(w, lo=0):
        if z > w: return sg
        if z >= lo and (z - w) % 2 == 0: return 2
        return 0
    # ---- Case C tables ----
    if d <= 4 and m + b <= 7:
        if (m, b) == (1, 1):
            k = j + 2   # A8
            if k == 2: return 2 if z == 5 else 0
            if k == 3: return (2 if z in (3,5) else (0 if z in (2,4) else 1))
            if k == 4: return 2 if z in (1,3) else 0
            if k == 5: return (2 if z in (1,3) else (0 if z in (0,2) else 1))
            if k == 6: return 2 if z == 1 else 0
            if k == 7: return (2 if z == 1 else (0 if z == 0 else 1))
            return k % 2
        if (m, b) in ((3,1),(5,1),(2,2),(4,2),(3,3)):      # T5
            if j <= 1: return echo(5)
            if j <= 3: return echo(3)
            if j == 4: return echo(1)
            if j == 5: return sandwich(1)
            return sg
        if (m, b) in ((4,1),(3,2)):                        # T6S
            if j == 0: return echo(6)
            if j == 1: return sandwich(6)
            if j == 2: return echo(4)
            if j == 3: return sandwich(4)
            if j == 4: return echo(2)
            if j == 5: return sandwich(2)
            if j == 6: return sandwich(0)
            return sg
        if (m, b) == (2, 1):                               # T4P with j=0 echo
            if j == 0: return echo(6)
            if j == 1: return echo(4)
            if j == 3: return echo(2)
            if j == 5: return sandwich(0)
            return sg
        if (m, b) in ((4,3),(5,2)):                        # T4P
            if j == 1: return echo(4)
            if j == 3: return echo(2)
            if j == 5: return sandwich(0)
            return sg
        return None  # unreachable
    # ---- Case B ----
    if d <= 4:
        return sg  # m+b >= 8: PURE
    # ---- Case A ----
    w = (d - 1 - 2*(j//2)) if j <= 6 else (d + 5 - 2*j)
    if w < 0:
        return sg
    if d == 5 and j <= 4:
        return sg if j % 2 == 0 else echo(w)
    if d == 6 and j <= 4:
        return echo(w)
    if d == 7 and j <= 4 and j % 2 == 0:
        return echo(w)
    return sandwich(w)

def check(m, b, j, zmax):
    BAD = 0; TOT = 0
    for z in range(0, zmax + 1):
        R = m + b + 2*j + z - 6
        if R < 0:
            continue
        TOT += 1
        got = H(R, tuple(sorted((m, b) + (1,)*j, reverse=True)), z)
        want = claim(m, b, j, z)
        if got != want:
            BAD += 1
            if BAD <= 5:
                print(f"BAD m={m} b={b} j={j} z={z}: engine={got} law={want}")
    return BAD, TOT

if __name__ == "__main__":
    BAD = 0; TOT = 0
    # wide grid: b=1..8, d=0..40 (m=b+d), j=0..16, z<=70
    for b in range(1, 9):
        for d in range(0, 41):
            m = b + d
            for j in range(0, 17):
                bad, tot = check(m, b, j, 70)
                BAD += bad; TOT += tot
        print(f"b={b}: cum cells={TOT} BAD={BAD}", flush=True)
    # deep-z spots: z<=200
    for (b, d) in [(1, 8), (1, 12), (2, 9), (3, 10), (4, 15), (1, 30), (2, 25)]:
        m = b + d
        for j in [0, 3, 6, 7, 9, 12]:
            bad, tot = check(m, b, j, 200)
            BAD += bad; TOT += tot
    # deep-j spots: j<=40
    for (m, b) in [(9,1),(10,2),(12,4),(20,1),(8,8),(6,2),(4,4),(2,1),(3,1),(4,1),(5,1),(3,2),(4,2),(3,3),(4,3),(5,2),(1,1),(15,3),(30,2)]:
        for j in range(0, 41):
            bad, tot = check(m, b, j, 60)
            BAD += bad; TOT += tot
    # case-B sweep at larger b: d<=4, m+b>=8, b up to 14
    for b in range(5, 15):
        for d in range(0, 5):
            m = b + d
            for j in range(0, 13):
                bad, tot = check(m, b, j, 50)
                BAD += bad; TOT += tot
    print(f"TOTAL cells={TOT} BAD={BAD}")
    print("ALL PASS" if BAD == 0 else "FAILED")
