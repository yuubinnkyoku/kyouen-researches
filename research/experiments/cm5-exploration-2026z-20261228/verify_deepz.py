#!/usr/bin/env python3
"""verify_deepz.py - deep-z spot check of the empirical c=j-5 law (z <= 150).
Repeats the law from verify_cm5law.py (single source: this file mirrors it;
any drift between the two is caught by the family-wide verify_cm5law.py run).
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

def behavior(z0, P, j):
    if P < 0:
        return ('PURE', None)
    w = max(P, z0 - 2 * ((j + 1) // 2))
    if (z0, P) in [(10, 6), (9, 5), (8, 4), (7, 3)]:
        return ('FIT', w)
    if (z0, P) == (6, 2):
        return ('ECHO', w) if j in (1, 3) else ('FIT', w)
    if (z0, P) == (5, 1):
        return ('ECHO', w) if j <= 3 else ('FIT', w)
    if (z0, P) == (5, 3):
        return ('ECHO', w) if j <= 2 else ('FIT', w)
    if (z0, P) == (4, 2):
        if j == 1: return ('PURE', None)
        return ('ECHO', w) if j <= 3 else ('FIT', w)
    if (z0, P) == (4, 0):
        if j in (1, 3): return ('PURE', None)
        return ('ECHO', w) if j <= 2 else ('FIT', w)
    return ('UNSPECIFIED', w)

def predict(b, m, j, z, sg):
    z0, P = law_params(b, m)
    tag, w = behavior(z0, P, j)
    if tag == 'PURE':
        return sg
    if tag == 'FIT':
        return 2 if z == w else ((1 ^ sg) if z < w else sg)
    if tag == 'ECHO':
        return 2 if (z <= w and (w - z) % 2 == 0) else (0 if z < w else sg)
    return None

def main():
    bad = 0; cells = 0
    for b in range(1, 9):
        for m in range(max(b, 2), 41):
            for j in [0, 1, 2, 3, 4, 7, 12, 24]:
                sg = (m + b + j) % 2
                for z in range(0, 151):
                    R = m + b + 2*j + z - 5
                    if R < 0:
                        continue
                    val = H(R, tuple(sorted((m, b) + (1,)*j, reverse=True)), z)
                    want = predict(b, m, j, z, sg)
                    cells += 1
                    if want is None or val != want:
                        bad += 1
                        if bad <= 15:
                            print(f"MISMATCH b={b} m={m} j={j} z={z}: got {val} want {want}")
    print(f"deep-z spot check (b<=8, m<=40, j in {{0,1,2,3,4,7,12,24}}, z<=150): cells={cells} mismatches={bad}")
    print("RESULT:", "ALL PASS" if bad == 0 else "FAIL")

if __name__ == "__main__":
    main()
