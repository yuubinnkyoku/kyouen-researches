#!/usr/bin/env python3
"""check_bmk_algebra.py - BMK universal proof: claim-only recursion vs engine.

BMK claim: W(m,k,z) := H(m+2k+z-1, (m,1^k), z) on the line c=d-z=k-1
(d=k-1+z) satisfies the sandwich z* = m-2k with sigma=(m+k) mod 2,
for ALL m>=2, k>=1, z>=0 -- ZERO exceptions (R=m+2k+z-1>=2, no cutoffs
in the W-family; boundary cutoffs are confined to the base families and
obey the laws anyway).

Closed recursion (Lemma 0, definitional):
  A (m->m-1): row (m-1,k), same z          (line c=k-1)
  B (drop 1): row (m,k-1), z+1              (line c=k-2=(k-1)-1)
              k=1: single (m) at z+1        (line c=-1, singles S1)
  C (flip):   same row, z-1                 (line c=k-1)
Base families:
  E (empty)          : H(R,(),z) = 0                                     [Lem E]
  singles (m) c=-1   : m>=1: 1^(m mod 2) for z<=m-1, 2 at z=m,
                       m mod 2 for z>=m+1 (the R=0 cell (1,0)=0 obeys)   [Lem S1]
  all-ones 1^n c=n-2 : n>=2: n mod 2 everywhere                           [Lem A2]
  row m=2            : k=1: [2,1,1,...]; k>=2: (k+2) mod 2 everywhere
                       (both agree with the BMK sandwich)                [Lem R2']
  row k=1            : sandwich z*=m-2, no exceptions                     [Lem K1']
  rows k>=2, m>=3    : mex case analysis (z*_A=z*-1, z*_B=z*+2 uniformly,
                       incl. k=2 -- no special case needed)              [Lem MX']

This script implements the claim-only recursion What and compares it with
the raw engine over m in [2,20], k in [1,20], z in [0,30].
"""
import sys
sys.setrecursionlimit(1000000)
from functools import lru_cache
from engine import H

def sandwich(z, zstar, sig):
    if z == zstar:
        return 2
    return (1 ^ sig) if z < zstar else sig

def s1_claim(m, z):
    """Singles (m) on line c=-1 [Lem S1], m>=1."""
    if z <= m - 1:
        return 1 ^ (m % 2)
    if z == m:
        return 2
    return m % 2

def a2_claim(n, z):
    """All-ones 1^n on line c=n-2 [Lem A2], n>=2."""
    return n % 2

@lru_cache(maxsize=None)
def what(m, k, z):
    """Claim-only recursion for W(m,k,z) on line c=k-1."""
    if m == 2:
        if k >= 2:
            A = a2_claim(k + 1, z)
            B = what(2, k - 1, z + 1)
        else:
            A = a2_claim(2, z)
            B = s1_claim(2, z + 1)
        opts = {A, B}
        if z >= 1:
            opts.add(1 ^ what(2, k, z - 1))
        g = 0
        while g in opts:
            g += 1
        return g
    if k == 1:
        A = what(m - 1, 1, z)
        B = s1_claim(m, z + 1)
        opts = {A, B}
        if z >= 1:
            opts.add(1 ^ what(m, 1, z - 1))
        g = 0
        while g in opts:
            g += 1
        return g
    A = what(m - 1, k, z)
    B = what(m, k - 1, z + 1)
    opts = {A, B}
    if z >= 1:
        opts.add(1 ^ what(m, k, z - 1))
    g = 0
    while g in opts:
        g += 1
    return g

def bmk_claim(m, k, z):
    return sandwich(z, m - 2 * k, (m + k) % 2)

BAD_W = 0
BAD_C = 0
cnt = 0
for m in range(2, 21):
    for k in range(1, 21):
        for z in range(0, 31):
            d = k - 1 + z
            R = m + k + d
            v_engine = H(R, (m,) + (1,) * k, z)
            v_what = what(m, k, z)
            v_bmk = bmk_claim(m, k, z)
            cnt += 1
            if v_engine != v_what:
                BAD_W += 1
                if BAD_W <= 15:
                    print(f"BAD what m={m} k={k} z={z}: engine={v_engine} what={v_what}")
            if v_engine != v_bmk:
                BAD_C += 1
                if BAD_C <= 15:
                    print(f"BAD bmk  m={m} k={k} z={z}: engine={v_engine} bmk={v_bmk}")
print(f"cells checked: {cnt} (m in [2,20], k in [1,20], z in [0,30])")
print(f"What vs engine : BAD = {BAD_W}")
print(f"BMK vs engine  : BAD = {BAD_C}")
print("ALL PASS" if (BAD_W == 0 and BAD_C == 0) else "FAILED")

bad_s1 = 0
bad_a2 = 0
for m in range(1, 15):
    for z in range(0, 20):
        d = z - 1
        R = m + d
        if R < -3:
            continue
        if H(R, (m,), z) != s1_claim(m, z):
            bad_s1 += 1
            print(f"BAD s1 m={m} z={z}: engine={H(R, (m,), z)} claim={s1_claim(m, z)}")
for n in range(2, 15):
    for z in range(0, 20):
        d = n - 2 + z
        R = n + d
        if R < -3:
            continue
        if H(R, (1,) * n, z) != a2_claim(n, z):
            bad_a2 += 1
            print(f"BAD a2 n={n} z={z}: engine={H(R, (1,) * n, z)} claim={a2_claim(n, z)}")
print(f"singles c=-1 lemma vs engine : BAD = {bad_s1}")
print(f"all-ones c=n-2 lemma vs engine: BAD = {bad_a2}")
print("BOUNDARY ALL PASS" if (bad_s1 == 0 and bad_a2 == 0) else "BOUNDARY FAILED")
