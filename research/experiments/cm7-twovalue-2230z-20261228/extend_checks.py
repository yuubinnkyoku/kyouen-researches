#!/usr/bin/env python3
"""extend_checks.py - extended-range spot checks for K3728 (even-row map) and
K3729 (odd-row band): (1) odd band at z<=300, (2) even map at j<=s+10,
(3) even map window cells at z<=300 for larger j. Engine pin 447f639d."""
import sys
sys.setrecursionlimit(3_000_000)
from engine import H

def T(s, m, j, z):
    return H(m + 2*j + z - s, tuple([m] + [1]*j), z)

def law_even(s, m, j, z):
    q = m // 4
    j0 = s // 2 + 1 + 2 * q
    if j < j0 or (s % 4 == 0 and j >= s):
        w = s - 1 - 2 * (j // 2)
        b = j % 2
        if w < 0: return b
        if z > w: return b
        return 2 if (z - w) % 2 == 0 else 0
    if s % 4 == 2:
        h = s // 2 - 2 * q
        if j % 2 == 0:
            return 2 if z == h else (1 if z < h else 0)
        else:
            return 2 if z == h else (0 if z < h else 1)
    else:
        return j % 2

def oracle(s, j, z):
    rho = 2*j + z + 1 - s
    if rho < 0:
        return 2 if rho % 2 != 0 else 0
    return H(rho, tuple([1]*(j+1)), z)

def main():
    # (1) odd band z<=300
    bad = 0; n = 0
    for s in [8, 12, 16, 20]:
        for m in range(1, s, 2):
            j0o = (s + 1 - m) // 2
            for j in range(0, j0o):
                for z in range(0, 301):
                    R = m + 2*j + z - s
                    if R < 1: continue
                    n += 1
                    if oracle(s, j, z) != T(s, m, j, z): bad += 1
    print(f"(1) odd band z<=300: {n} cells BAD={bad}")
    # (2) even map j<=s+10
    bad2 = 0; n2 = 0
    for s in [8, 10, 12, 14, 16]:
        for m in range(2, s + 1, 2):
            for j in range(0, s + 11):
                for z in range(0, s + 46 + 1):
                    R = m + 2*j + z - s
                    if R < 1: continue
                    n2 += 1
                    if law_even(s, m, j, z) != T(s, m, j, z):
                        bad2 += 1
                        if bad2 <= 5: print(f"  EVEN FAIL s={s} m={m} j={j} z={z}")
    print(f"(2) even map j<=s+10: {n2} cells BAD={bad2}")
    # (3) even window cells z<=300, j in [j0, s+10]
    bad3 = 0; n3 = 0
    for s in [8, 12, 16, 20]:
        for m in range(2, s + 1, 2):
            q = m // 4
            j0 = s // 2 + 1 + 2 * q
            for j in range(j0, s + 11):
                for z in range(0, 301):
                    R = m + 2*j + z - s
                    if R < 1: continue
                    n3 += 1
                    if law_even(s, m, j, z) != T(s, m, j, z):
                        bad3 += 1
                        if bad3 <= 5: print(f"  WIN FAIL s={s} m={m} j={j} z={z}")
    print(f"(3) even window z<=300, j<=s+10: {n3} cells BAD={bad3}")

if __name__ == "__main__":
    main()
