#!/usr/bin/env python3
"""check_wide4.py - CONJECTURAL complete classifier for (m,b,1^j) on c=j-4,
tested against the raw engine on wide grids. EMPIRICAL, NOT PROVED.

Classifier (conjecture), d=m-b, sig=(m+b+j)%2:
  m>=4:
    law = d-1-2*floor(j/2)  (j<=3)   /   d-2j+3  (j>=3)
    anomaly pairs (j,law): (0,3) D13, (0,4) T024, (1,2) D02,
                           (1,3) D13, (2,1) S1, (2,2) D02
    alive iff law >= max(0, 3-j)  -> FIT sandwich at law
    else PURE sig.
  m<=3: finite core table (15 special rows, rest PURE).
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def law_zstar(b, m, j):
    d = m - b
    if j <= 3:
        return d - 1 - 2 * (j // 2)
    return d - 2 * j + 3

def classify(b, m, j, z):
    sig = (m + b + j) % 2
    if m >= 4:
        law = law_zstar(b, m, j)
        if j == 0 and law == 3:   # D13
            return 2 if z in (1, 3) else (sig if z >= 4 else 0)
        if j == 0 and law == 4:   # T024 triple spike
            return 2 if z in (0, 2, 4) else (sig if z >= 5 else 0)
        if j == 1 and law == 2:   # D02
            return 2 if z in (0, 2) else (sig if z >= 3 else 0)
        if j == 1 and law == 3:   # D13
            return 2 if z in (1, 3) else (sig if z >= 4 else 0)
        if j == 2 and law == 1:   # S1
            return 2 if z == 1 else (sig if z >= 2 else 0)
        if j == 2 and law == 2:   # D02
            return 2 if z in (0, 2) else (sig if z >= 3 else 0)
        if law >= max(0, 3 - j):
            return 2 if z == law else ((1 ^ sig) if z < law else sig)
        return sig
    # m <= 3 finite core
    key = (b, m, j)
    if key == (1, 2, 0): return 2 if z in (2, 4) else (1 if z >= 5 else 0)
    if key == (1, 2, 1): return 2 if z == 4 else (1 if z < 4 else 0)
    if key == (1, 2, 2): return 2 if z in (0, 2) else (1 if z >= 3 else 0)
    if key == (1, 2, 3): return 2 if z == 2 else (1 if z < 2 else 0)
    if key == (1, 2, 4): return 2 if z == 0 else 1
    if key == (1, 3, 0): return 2 if z in (1, 3) else 0
    if key == (1, 3, 1): return 2 if z in (1, 3) else (1 if z >= 4 else 0)
    if key == (1, 3, 2): return 2 if z == 1 else 0
    if key == (1, 3, 3): return 2 if z == 1 else (0 if z < 1 else 1)
    if key == (2, 2, 0): return 2 if z in (1, 3) else 0
    if key == (2, 2, 1): return 2 if z in (1, 3) else (1 if z >= 4 else 0)
    if key == (2, 2, 2): return 2 if z == 1 else 0
    if key == (2, 2, 3): return 2 if z == 1 else (0 if z < 1 else 1)
    if key == (2, 3, 1): return 2 if z in (0, 2) else 0
    if key == (2, 3, 3): return 2 if z == 0 else 0
    return sig

def run(bmax, mmax, jmax, zmax, tag):
    BAD = 0; TOT = 0; badrows = set()
    for b in range(1, bmax + 1):
        for m in range(max(b, 2), mmax + 1):
            for j in range(0, jmax + 1):
                for z in range(0, zmax + 1):
                    R = m + b + 2*j + z - 4
                    if R < 0: continue
                    TOT += 1
                    X = tuple(sorted((m, b) + (1,)*j, reverse=True))
                    ev = H(R, X, z)
                    cl = classify(b, m, j, z)
                    if ev != cl:
                        BAD += 1
                        badrows.add((b, m, j))
                        if BAD <= 15:
                            print(f"BAD {tag} b={b} m={m} j={j} z={z}: engine={ev} claim={cl}")
    print(f"grid {tag}: cells={TOT} BAD={BAD} badrows={sorted(badrows)}")
    return BAD

if __name__ == "__main__":
    bad = 0
    bad += run(6, 26, 14, 36, "A")
    bad += run(8, 18, 10, 30, "B")
    bad += run(2, 34, 16, 44, "C")
    bad += run(10, 12, 18, 26, "D")
    print("ALL PASS" if bad == 0 else "FAILED")
