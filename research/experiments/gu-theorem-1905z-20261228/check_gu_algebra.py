#!/usr/bin/env python3
"""check_gu_algebra.py - GU rider universal proof: (m,1^k) on c=k-2.

GU rider claim (K3658 w* sandwich for the (m,1^k) family / K3679 rider
pattern): G(m,k,z) := H(m+2k+z-2, (m,1^k), z) on the line c=d-z=k-2
(d=k-2+z) satisfies the sandwich z* = 3-m (= the GU w* of (m,1^k):
w* = sum_{t>=2}(t-1)a_t - 2(M-2) = (m-1)-2(m-2) = 3-m), sigma=(m+k) mod 2,
for ALL m>=2, k>=1, z>=0. m=2: z*=1, m=3: z*=0, m>=4: pure sigma.
This proves the GU rider ((B,1^k) on bound-B is pure sigma for B>=4,
and the full w* sandwich for all B) universally.

Closure (Lemma 0): moves from (m,1^k)@(d,z) on c=k-2:
  A (reduce m, m>=3): (m-1,1^k)@(d,z)    -> same line, row m-1
     (m=2: all-ones 1^{k+1}@(d,z) -> c=k-2=n-3, all-ones family A3)
  B (remove a 1, k>=2): (m,1^{k-1})@(d,z+1) -> c=k-3=(k-1)-2, row k-1
     (SELF-closure, like CK3/BMK - NOT via CK3)
     (k=1: single (m)@(d,z+1) -> c=-2, singles family S2)
  C (flip, z>=1): same row, z-1
Base families:
  E (empty)         : H(R,(),z) = 0                                  [Lem E]
  singles (m) c=-2  : m=1: [1,0,2,1,1,...]; m=2: [0,2,0,0,...];
                      m>=3: m mod 2 everywhere                      [Lem S2]
  all-ones 1^n c=n-3: n>=2: sandwich(z; 2, n mod 2) (spike z*=2)     [Lem A3]
  row m=2           : sandwich z*=1 (A-child = A3, B/C in-row)       [Lem R2'']
  row k=1 (m>=3)    : B-child = S2(m,z+1) = 1^sigma (m>=3)           [Lem K1'']
  rows k>=2, m>=3   : mex case analysis (A spike at z*+1, B/C plain)[Lem MX'']

Claim-only recursion Ghat compared with the engine over
m in [2,20], k in [1,20], z in [0,30].
"""
import sys
sys.setrecursionlimit(1000000)
from functools import lru_cache
from engine import H

def sandwich(z, zstar, sig):
    if z == zstar:
        return 2
    return (1 ^ sig) if z < zstar else sig

def s2_claim(m, z):
    """Singles (m) on line c=-2 [Lem S2]."""
    if m == 1:
        return {0: 1, 1: 0, 2: 2}.get(z, 1)
    if m == 2:
        return 2 if z == 1 else 0
    return m % 2

def a3_claim(n, z):
    """All-ones 1^n on line c=n-3 [Lem A3]."""
    if n == 1:
        return s2_claim(1, z)
    return sandwich(z, 2, n % 2)

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

@lru_cache(maxsize=None)
def ghat(m, k, z):
    """Claim-only recursion for G(m,k,z) on line c=k-2."""
    if m == 2:
        opts = {a3_claim(k + 1, z)}
        if k >= 2:
            opts.add(ghat(2, k - 1, z + 1))
        else:
            opts.add(s2_claim(2, z + 1))
        if z >= 1:
            opts.add(1 ^ ghat(2, k, z - 1))
        return mex(opts)
    if k == 1:
        opts = {ghat(m - 1, 1, z), s2_claim(m, z + 1)}
        if z >= 1:
            opts.add(1 ^ ghat(m, 1, z - 1))
        return mex(opts)
    opts = {ghat(m - 1, k, z), ghat(m, k - 1, z + 1)}
    if z >= 1:
        opts.add(1 ^ ghat(m, k, z - 1))
    return mex(opts)

def gu_claim(m, k, z):
    return sandwich(z, 3 - m, (m + k) % 2)

BAD_G = 0
BAD_C = 0
cnt = 0
for m in range(2, 21):
    for k in range(1, 21):
        for z in range(0, 31):
            d = k - 2 + z
            R = m + k + d
            v_engine = H(R, (m,) + (1,) * k, z)
            v_hat = ghat(m, k, z)
            v_claim = gu_claim(m, k, z)
            cnt += 1
            if v_engine != v_hat:
                BAD_G += 1
                if BAD_G <= 15:
                    print(f"BAD ghat m={m} k={k} z={z}: engine={v_engine} ghat={v_hat}")
            if v_engine != v_claim:
                BAD_C += 1
                if BAD_C <= 15:
                    print(f"BAD gu   m={m} k={k} z={z}: engine={v_engine} gu={v_claim}")
print(f"cells checked: {cnt} (m in [2,20], k in [1,20], z in [0,30])")
print(f"Ghat vs engine : BAD = {BAD_G}")
print(f"GU claim vs engine: BAD = {BAD_C}")
print("ALL PASS" if (BAD_G == 0 and BAD_C == 0) else "FAILED")

bad_s2 = 0
bad_a3 = 0
for m in range(1, 15):
    for z in range(0, 20):
        d = z - 2
        R = m + d
        if R < -3:
            continue
        if H(R, (m,), z) != s2_claim(m, z):
            bad_s2 += 1
            print(f"BAD s2 m={m} z={z}: engine={H(R, (m,), z)} claim={s2_claim(m, z)}")
for n in range(2, 15):
    for z in range(0, 20):
        d = n - 3 + z
        R = n + d
        if R < -3:
            continue
        if H(R, (1,) * n, z) != a3_claim(n, z):
            bad_a3 += 1
            print(f"BAD a3 n={n} z={z}: engine={H(R, (1,) * n, z)} claim={a3_claim(n, z)}")
print(f"singles c=-2 lemma vs engine : BAD = {bad_s2}")
print(f"all-ones c=n-3 lemma vs engine: BAD = {bad_a3}")
print("BOUNDARY ALL PASS" if (bad_s2 == 0 and bad_a3 == 0) else "BOUNDARY FAILED")
