#!/usr/bin/env python3
"""x2_diffcheck_sg.py - INDEPENDENT classifier vs raw engine for K3716
(single-token slice family S_c master theorem, uniform in c).

Claim (from NOTES-cm7slicesgeneral.md statement ONLY, reimplemented here):
For all c>=0, m>=1, z>=0 with R=m+z-c>=0:
  H(R, (m,), z) =
  - rows 1<=m<=c: ECHO(w,0), w=c-1+(m%2):
      2 @{z<=w: z==w mod 2}, 0 @{z<=w: z!=w mod 2}, m%2 @ z>w
  - rows m>=c+1, c ODD:  FIT@m alive: 2@z=m, (1^sigma)@z<m, sigma@z>m, sigma=m%2
  - rows m>=c+1, c EVEN: pure parity m%2 (dead)

Windows EXCEED the authors' engine cross (c in [0,15], m<=120, z<=500,
961,760 cells + probe c in [0,15] m<=50 z<=150 112,690 + far spots 1,326):
here c up to 80, m up to 300, z up to 400.
"""
import sys
sys.setrecursionlimit(10000000)
from engine import H
from naive_engine import H2

def claim(c, m, z):
    if m <= c:
        w = c - 1 + (m % 2)
        if z <= w:
            return 2 if (z - w) % 2 == 0 else 0
        return m % 2
    if c % 2 == 1:
        s = m % 2
        if z < m:
            return 1 ^ s
        if z == m:
            return 2
        return s
    return m % 2

def eng(c, m, z):
    return H(m + z - c, (m,), z)

BAD = 0
TOT = 0

def window(cells, label):
    global BAD, TOT
    bad = 0
    cnt = 0
    for (c, m, z) in cells:
        cnt += 1
        if claim(c, m, z) != eng(c, m, z):
            bad += 1
            if bad <= 10:
                print(f"  BAD {label} c={c} m={m} z={z}: claim={claim(c,m,z)} engine={eng(c,m,z)}")
    TOT += cnt
    BAD += bad
    print(f"{label}: cells={cnt} BAD={bad}")
    return bad

# W1 continuous window
cells = [(c, m, z) for c in range(0, 18) for m in range(1, 61)
         for z in range(max(0, c - m), 201)]
window(cells, "W1 wide c<=17 m<=60 z<=200")

# W2 deep-c
cells = [(c, m, z) for c in (20, 30, 50, 80) for m in range(1, 41)
         for z in range(max(0, c - m), 121)]
window(cells, "W2 deep-c c in {20,30,50,80} m<=40 z<=120")

# W3 large-m rider
cells = [(c, m, z) for c in range(0, 16) for m in (150, 200, 300)
         for z in range(max(0, c - m), 101)]
window(cells, "W3 large-m m in {150,200,300} c<=15 z<=100")

# W4 far-z
cells = [(c, m, z) for c in range(0, 8) for m in range(1, 31)
         for z in range(201, 401)]
window(cells, "W4 far-z 201..400 c<=7 m<=30")

# W5 echo rows deep (m<=c)
cells = [(c, m, z) for c in (16, 20, 30) for m in range(1, c + 1)
         for z in range(max(0, c - m), 151)]
window(cells, "W5 echo rows c in {16,20,30} m<=c z<=150")

# naive-engine differential
import random
random.seed(20261229)
ndiff = 0
ncnt = 0
for trial in range(3000):
    c = random.randint(0, 30)
    m = random.randint(1, 60)
    z = random.randint(0, 80)
    R = m + z - c
    if R < 0:
        continue
    ncnt += 1
    if H(R, (m,), z) != H2(R, (m,), z):
        ndiff += 1
        if ndiff <= 10:
            print(f"  NAIVE DIFF c={c} m={m} z={z}")
for c in range(0, 12):
    for m in range(1, 25):
        for z in range(max(0, c - m), 40):
            ncnt += 1
            if H(m + z - c, (m,), z) != H2(m + z - c, (m,), z):
                ndiff += 1
                print(f"  NAIVE DIFF c={c} m={m} z={z}")
print(f"naive-engine differential: cells={ncnt} DIFF={ndiff}")

print(f"TOTAL claim-vs-engine cells={TOT} BAD={BAD}  naive-diff={ndiff}")
print("X2 ALL PASS" if (BAD == 0 and ndiff == 0) else "X2 FAIL")
