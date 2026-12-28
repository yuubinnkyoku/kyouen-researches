#!/usr/bin/env python3
"""far_spots4.py - far-field engine spots for the conjectural c=j-4 classifier."""
import sys
sys.setrecursionlimit(1000000)
from engine import H
from check_wide4 import classify

BAD = 0; TOT = 0
spots = []
for (b, m, j, zmax) in [(1, 40, 20, 60), (3, 30, 8, 50), (2, 38, 3, 55), (5, 25, 12, 45), (1, 45, 0, 60), (4, 28, 2, 50), (2, 33, 1, 48), (6, 22, 5, 40)]:
    for z in range(0, zmax + 1):
        R = m + b + 2*j + z - 4
        if R < 0: continue
        TOT += 1
        X = tuple(sorted((m, b) + (1,)*j, reverse=True))
        if H(R, X, z) != classify(b, m, j, z):
            BAD += 1; print(f"FAR-BAD b={b} m={m} j={j} z={z}")
print(f"far spots: cells={TOT} BAD={BAD}")
print("ALL PASS" if BAD == 0 else "FAILED")
