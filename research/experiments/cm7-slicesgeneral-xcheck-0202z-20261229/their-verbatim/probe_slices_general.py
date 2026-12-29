#!/usr/bin/env python3
"""probe_slices_general.py - is the single-token slice law UNIFORM in c?

Conjecture (from the s=3..8 proved points + the parity-only structure of
the prove_slices7/8 case analyses): for EVERY c>=1, slice S_c
(cells X=(m,), R=m+z-c>=0, m>=1) is:
  - base rows 1<=m<=c: ECHO(w,0) with w=c-1+(m%2):
      2 @ {z<=w: z==w mod 2}, 0 @ {z<=w: z!=w mod 2}, m%2 @ z>w
  - rows m>=c+1: c odd -> MOVING SANDWICH FIT@m (ALIVE):
      2@z=m, (1^sigma)@z<m, sigma@z>m
    c even -> PURE PARITY m%2 (DEAD).
This probe checks the claim against the raw engine for c=1..15,
m<=50, z<=150. EMPIRICAL ONLY (the prover comes next)."""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def claimSC(c, m, z):
    if m == 0:
        return 0  # empty family (removal child of m=1)
    if m <= c:
        w = c - 1 + (m % 2)
        if z <= w:
            return 2 if (z - w) % 2 == 0 else 0
        return m % 2
    if c % 2 == 1:  # alive: moving sandwich
        sigma = m % 2
        if z < m:
            return 1 ^ sigma
        if z == m:
            return 2
        return sigma
    return m % 2  # dead: pure parity


def main():
    BAD = 0
    TOT = 0
    for c in range(1, 16):
        for m in range(1, 51):
            for z in range(0, 151):
                R = m + z - c
                if R < 0:
                    continue
                TOT += 1
                got = H(R, (m,), z)
                want = claimSC(c, m, z)
                if got != want:
                    BAD += 1
                    if BAD <= 30:
                        print(f"BAD c={c} m={m} z={z}: engine={got} claim={want}")
        print(f"c={c:2d}: cumulative cells={TOT} BAD={BAD}")
    print(f"TOTAL: cells={TOT} BAD={BAD}")
    print("ALL PASS" if BAD == 0 else "FAILED")


if __name__ == "__main__":
    main()
