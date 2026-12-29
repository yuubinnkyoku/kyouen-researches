#!/usr/bin/env python3
"""probe_a_general.py - verify the conjectured ALL-ONES slice family law
(A_t: cells X=(1^k), R=2k+z-t>=0) for t=0..20 against the raw engine.

CONJECTURE (from probe_a_series.py t=0..14):
  k=0: empty family 0.
  t=0: all rows k>=1 PURE k%2 (dead).
  t=1: all rows k>=1 PURE k%2 (dead).
  t>=2, k=1: FIT@(t-1): 0@z<t-1, 2@z=t-1, 1@z>t-1.
  even t>=2:
    2<=k<=t-2: ECHO(w,0), w=t-1-2*floor(k/2)
    k=t-1: FIT@1 (0@z=0, 2@z=1, 1@z>=2)
    k>=t: PURE k%2 (dead)
  t≡1 (mod 4), t>=5:
    2<=k<=(t-1)/2: ECHO(w,0), w=t-1-2*floor(k/2)
    k>=(t+1)/2: PURE k%2 (dead)
  t≡3 (mod 4), t>=3:
    2<=k<=(t-1)/2: ECHO(w,0), w=t-1-2*floor(k/2)
    k>=(t+1)/2: FIT@((t+1)/2) (ALIVE half-line, sigma=k%2)
EMPIRICAL VERIFICATION ONLY (the prover comes next)."""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def claimA(t, k, z):
    if k == 0:
        return 0
    if t <= 1:
        return k % 2
    if k == 1:
        if z < t - 1:
            return 0
        if z == t - 1:
            return 2
        return 1
    if t % 2 == 0:
        if 2 <= k <= t - 2:
            w = t - 1 - 2 * (k // 2)
            if z <= w:
                return 2 if (z - w) % 2 == 0 else 0
            return k % 2
        if k == t - 1:
            if z == 0:
                return 0
            if z == 1:
                return 2
            return 1
        return k % 2  # k >= t: PURE
    # odd t >= 3
    if t % 4 == 1:
        if 2 <= k <= (t - 1) // 2:
            w = t - 1 - 2 * (k // 2)
            if z <= w:
                return 2 if (z - w) % 2 == 0 else 0
            return k % 2
        return k % 2  # k >= (t+1)/2: PURE
    # t % 4 == 3
    if 2 <= k <= (t - 1) // 2:
        w = t - 1 - 2 * (k // 2)
        if z <= w:
            return 2 if (z - w) % 2 == 0 else 0
        return k % 2
    head = (t + 1) // 2
    sigma = k % 2
    if z < head:
        return 1 ^ sigma
    if z == head:
        return 2
    return sigma


def main():
    BAD = 0
    TOT = 0
    for t in range(0, 21):
        for k in range(0, t + 16):
            for z in range(0, 2 * t + 60):
                R = 2 * k + z - t
                if R < 0:
                    continue
                TOT += 1
                got = H(R, tuple([1] * k), z)
                want = claimA(t, k, z)
                if got != want:
                    BAD += 1
                    if BAD <= 30:
                        print(f"BAD t={t} k={k} z={z}: engine={got} claim={want}")
        print(f"t={t:2d}: cumulative cells={TOT} BAD={BAD}")
    print(f"TOTAL: cells={TOT} BAD={BAD}")
    print("ALL PASS" if BAD == 0 else "FAILED")


if __name__ == "__main__":
    main()
