#!/usr/bin/env python3
"""check_ck3_algebra.py - CK3 universal proof: claim-only recursion vs engine.

The (m,1^k) family on the line c = d-z = k-3 is CLOSED under the engine moves:
  A (m->m-1):  row (m-1,k), same z          (line c=k-3)
  B (drop 1): row (m,k-1), z+1              (line c=k-4=(k-1)-3)
              k=1: single (m) at z+1        (line c=-3, singles family)
  C (flip):   same row, z-1                 (line c=k-3)
Base families (all closed recursions themselves):
  E (empty)          : H(R,(),z) = 0 for all R,z                     [Lemma E]
  all-ones 1^n c=n-4 : n=1: [1,1,0,2,1,1,...]; n=2: [0,2,0,0,...];
                       n=3: [0,2,1,1,...]; n>=4: n mod 2 everywhere  [Lemma AO]
  singles (m) c=-3   : m=1: as n=1; m=2: [0,0,2,0,0,...];
                       m=3: [0,2,0,2,1,1,...];
                       m>=4: 1^(m mod 2) for z<=m-1, 2 at z=m,
                             m mod 2 for z>=m+1                        [Lemma S]
  row m=2 of CK3     : k=1: all 1; k=2: [2,0,0,...];
                       k>=3: (k+2) mod 2 everywhere                   [Lemma R2]
  row k=1 of CK3     : sandwich z*=m-2 with exactly three exceptions
                       at z=0 (d=-2, outside census domain):
                       V(2,1,0)=1, V(3,1,0)=0, V(4,1,0)=2             [Lemma K1]
  rows k>=2, m>=3    : mex closure case analysis                      [Lemma MX]

This script implements the CLAIM-ONLY recursion Vhat (boundary rows from the
lemma formulas, everything else by mex of claimed children) and compares it
with the raw engine over m in [2,20], k in [1,20], z in [0,30].
If Vhat == V everywhere, every lemma's mechanical content is independently
validated. This is the verification companion of the universal proof.
"""
import sys
sys.setrecursionlimit(1000000)
from functools import lru_cache
from engine import H

def sig_of(m, k):
    return (m + k) % 2

def sandwich(z, zstar, sig):
    if z == zstar:
        return 2
    return (1 ^ sig) if z < zstar else sig

def ao_claim(n, z):
    """All-ones 1^n on line c=n-4 [Lemma AO]."""
    if n == 1:
        return {0: 1, 1: 1, 2: 0, 3: 2}.get(z, 1)
    if n == 2:
        return 2 if z == 1 else 0
    if n == 3:
        if z == 1:
            return 2
        return 0 if z == 0 else 1
    return n % 2

def s_claim(m, z):
    """Single (m) on line c=-3 [Lemma S]."""
    if m == 1:
        return ao_claim(1, z)
    if m == 2:
        return 2 if z == 2 else 0
    if m == 3:
        return {0: 0, 1: 2, 2: 0, 3: 2}.get(z, 1)
    if z <= m - 1:
        return 1 ^ (m % 2)
    if z == m:
        return 2
    return m % 2

@lru_cache(maxsize=None)
def vhat(m, k, z):
    """Claim-only recursion for V(m,k,z) on line c=k-3 [Lemmas R2/K1/MX]."""
    if m == 2:
        # row m=2: closed via all-ones A-child, B-child, C-child
        if k >= 2:
            A = ao_claim(k + 1, z)
            B = vhat(2, k - 1, z + 1)
        else:
            A = ao_claim(2, z)
            B = s_claim(2, z + 1)
        opts = {A, B}
        if z >= 1:
            opts.add(1 ^ vhat(2, k, z - 1))
        g = 0
        while g in opts:
            g += 1
        return g
    if k == 1 and z == 0 and m <= 4:
        # the three below-domain exceptions [Lemma K1]
        return {2: 1, 3: 0, 4: 2}[m]
    if k == 1:
        A = vhat(m - 1, 1, z)
        B = s_claim(m, z + 1)
        opts = {A, B}
        if z >= 1:
            opts.add(1 ^ vhat(m, 1, z - 1))
        g = 0
        while g in opts:
            g += 1
        return g
    A = vhat(m - 1, k, z)
    B = vhat(m, k - 1, z + 1)
    opts = {A, B}
    if z >= 1:
        opts.add(1 ^ vhat(m, k, z - 1))
    g = 0
    while g in opts:
        g += 1
    return g

def ck3_claim(m, k, z):
    """The CK3 sandwich as stated in K3679 (with the three z=0 exceptions)."""
    sig = sig_of(m, k)
    zstar = (m - 2) if k == 1 else (m + 2 - 2 * k)
    if k == 1 and z == 0 and m <= 4:
        return {2: 1, 3: 0, 4: 2}[m]
    return sandwich(z, zstar, sig)

# ---- compare Vhat with engine over a large range ----
BAD_V = 0
BAD_C = 0
cnt = 0
for m in range(2, 21):
    for k in range(1, 21):
        for z in range(0, 31):
            d = k - 3 + z
            R = m + k + d
            v_engine = H(R, (m,) + (1,) * k, z)
            v_hat = vhat(m, k, z)
            v_ck3 = ck3_claim(m, k, z)
            cnt += 1
            if v_engine != v_hat:
                BAD_V += 1
                if BAD_V <= 15:
                    print(f"BAD vhat m={m} k={k} z={z}: engine={v_engine} vhat={v_hat}")
            if v_engine != v_ck3:
                BAD_C += 1
                if BAD_C <= 15:
                    print(f"BAD ck3  m={m} k={k} z={z}: engine={v_engine} ck3={v_ck3}")
print(f"cells checked: {cnt} (m in [2,20], k in [1,20], z in [0,30])")
print(f"Vhat vs engine : BAD = {BAD_V}")
print(f"CK3 vs engine  : BAD = {BAD_C}")
print("ALL PASS" if (BAD_V == 0 and BAD_C == 0) else "FAILED")

# ---- boundary lemma spot-checks vs engine (incl. R<=0 cutoff cells) ----
bad_ao = 0
bad_s = 0
for n in range(1, 15):
    for z in range(0, 20):
        d = n - 4 + z
        R = n + d
        if R < -3:
            continue
        if H(R, (1,) * n, z) != ao_claim(n, z):
            bad_ao += 1
            print(f"BAD ao n={n} z={z}: engine={H(R, (1,) * n, z)} claim={ao_claim(n, z)}")
for m in range(1, 15):
    for z in range(0, 20):
        d = z - 3
        R = m + d
        if R < -3:
            continue
        if H(R, (m,), z) != s_claim(m, z):
            bad_s += 1
            print(f"BAD s m={m} z={z}: engine={H(R, (m,), z)} claim={s_claim(m, z)}")
print(f"all-ones lemma vs engine: BAD = {bad_ao}")
print(f"singles  lemma vs engine: BAD = {bad_s}")
print("BOUNDARY ALL PASS" if (bad_ao == 0 and bad_s == 0) else "BOUNDARY FAILED")
