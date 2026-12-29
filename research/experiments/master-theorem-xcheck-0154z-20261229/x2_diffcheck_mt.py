#!/usr/bin/env python3
"""x2_diffcheck_mt.py - INDEPENDENT classifier vs raw engine for K3687 (c=j).

Claim (from NOTES-masterthm.md statement ONLY, reimplemented here):
  F_b(m,j,z) := H(m+b+2j+z, (m,b,1^j), z) = sandwich(z; m-b-1-2j, (m+j+b) mod 2)
  for ALL b>=1, m>=b (m=b double-b, m=b=1 all-ones row), j>=0, z>=0. Zero exceptions.

Windows EXCEED the authors' verification (b in [1,6] m<=16 j<=12 z<=16 = 17,901
+ large-b spot b in [7,10] 1,386 + b=3 wide 6,048 = 25,335 cells) in every dimension.
"""
import sys
sys.setrecursionlimit(10000000)
from engine import H
from naive_engine import H2

def sandwich(z, zstar, sig):
    if z == zstar:
        return 2
    return (1 ^ sig) if z < zstar else sig

def claim(m, b, j, z):
    return sandwich(z, m - b - 1 - 2 * j, (m + j + b) % 2)

def F_engine(m, b, j, z):
    X = tuple(sorted((m, b) + (1,) * j, reverse=True))
    return H(m + b + 2 * j + z, X, z)

def F_naive(m, b, j, z):
    X = tuple(sorted((m, b) + (1,) * j, reverse=True))
    return H2(m + b + 2 * j + z, X, z)

BAD = 0
TOT = 0

def window(cells, label):
    global BAD, TOT
    bad = 0
    cnt = 0
    for (m, b, j, z) in cells:
        cnt += 1
        if claim(m, b, j, z) != F_engine(m, b, j, z):
            bad += 1
            if bad <= 10:
                print(f"  BAD {label} m={m} b={b} j={j} z={z}: claim={claim(m,b,j,z)} engine={F_engine(m,b,j,z)}")
    TOT += cnt
    BAD += bad
    print(f"{label}: cells={cnt} BAD={bad}")
    return bad

# W1 continuous window
cells = [(m, b, j, z) for b in range(1, 17) for m in range(b, 35)
         for j in range(0, 14) for z in range(0, 37)]
window(cells, "W1 wide b<=16 m<=34 j<=13 z<=36")

# W2 deep-b
cells = [(m, b, j, z) for b in (15, 20, 30, 40) for m in range(b, b + 9)
         for j in range(0, 5) for z in range(0, 11)]
window(cells, "W2 deep-b b in {15,20,30,40} m=b..b+8 j<=4 z<=10")

# W3 large-j
cells = [(m, b, j, z) for j in (14, 16, 18, 20) for b in range(1, 4)
         for m in range(b, 25) for z in range(0, 31)]
window(cells, "W3 large-j j in {14,16,18,20} b<=3 m<=24 z<=30")

# W4 far-z
cells = [(m, b, j, z) for b in range(1, 4) for m in range(b, 19)
         for j in range(0, 9) for z in range(21, 111)]
window(cells, "W4 far-z 21..110")

# W5 double-b row m=b
cells = [(b, b, j, z) for b in range(10, 41) for j in range(0, 9) for z in range(0, 25)]
window(cells, "W5 double-b m=b, b in [10,40] j<=8 z<=24")

# W6 b=1 rider (BMK K3684 instance) deep
cells = [(m, 1, j, z) for m in (20, 30, 45, 60) for j in range(0, 20) for z in range(0, 27)]
window(cells, "W6 b=1 rider BMK m in {20,30,45,60} j<=19 z<=26")

# W7 m=1 all-ones row (m=b=1)
cells = [(1, 1, j, z) for j in range(0, 19) for z in range(0, 31)]
window(cells, "W7 m=1 all-ones row j<=18 z<=30")

# naive-engine differential (independent reimplementation of the engine blob)
ndiff = 0
ncnt = 0
for b in range(1, 7):
    for m in range(b, 15):
        for j in range(0, 9):
            for z in range(0, 13):
                ncnt += 1
                if F_engine(m, b, j, z) != F_naive(m, b, j, z):
                    ndiff += 1
                    if ndiff <= 10:
                        print(f"  NAIVE DIFF m={m} b={b} j={j} z={z}: engine={F_engine(m,b,j,z)} naive={F_naive(m,b,j,z)}")
print(f"naive-engine differential: cells={ncnt} DIFF={ndiff}")

print(f"TOTAL claim-vs-engine cells={TOT} BAD={BAD}  naive-diff={ndiff}")
print("X2 ALL PASS" if (BAD == 0 and ndiff == 0) else "X2 FAIL")
