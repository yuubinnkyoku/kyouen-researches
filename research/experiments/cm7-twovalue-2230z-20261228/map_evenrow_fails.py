#!/usr/bin/env python3
"""map_evenrow_fails.py - where exactly does EVENROW(s,j,z)=ECHO(s-1-2*floor(j/2), j%2)
fail for even m in [4,s]? Print per-(m,j) deviation counts and try to see the boundary.
Engine pin 447f639d."""
import sys
sys.setrecursionlimit(3_000_000)
from engine import H

def T(s, m, j, z):
    return H(m + 2*j + z - s, tuple([m] + [1]*j), z)

def evenrow(s, j, z):
    w = s - 1 - 2*(j // 2)
    b = j % 2
    if w < 0:
        return b
    if z > w:
        return b
    return 2 if (z - w) % 2 == 0 else 0

def main():
    ZCAP = 46
    for s in [6, 8, 10, 12, 14, 16, 18, 20]:
        print(f"=== s={s} (rows m even in [4,s], j up to {s//2+8}) ===")
        for m in range(4, s + 1, 2):
            row = []
            for j in range(0, s // 2 + 9):
                b = n = 0
                for z in range(0, s + ZCAP + 1):
                    R = m + 2*j + z - s
                    if R < 1: continue
                    n += 1
                    if evenrow(s, j, z) != T(s, m, j, z): b += 1
                row.append(b if b else '.')
            print(f" m={m:2d} j0..{s//2+8}: {' '.join(str(x) for x in row)}")

if __name__ == "__main__":
    main()
