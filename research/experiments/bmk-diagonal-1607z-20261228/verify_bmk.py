#!/usr/bin/env python3
"""verify_bmk.py - machine verification for Theorem BMK ((m,1^k) B-diagonal law).

Engine pin 447f639d. Published results used: AO/K3641 (main + overstocked),
ST/K3643 (main + overstocked). The k=0 slice of the law is the ST diagonal
corollary g (observation-level cross-check only).

New universal claim (PROOF-BMK.md):
  BMK: m >= 2, k >= 1, z >= 0, X = (m,1^k), cell (R, X, z) with
       d = z+k-1 (diagonal d-z = k-1), R = m+2k+z-1, sigma = (m+k) mod 2:
         z <  m-2k : H = 1 xor sigma   (prefix)
         z == m-2k : H = 2             (spike, exists iff m >= 2k)
         z >  m-2k : H = sigma         (suffix)

Induction (lex on (m, k, z)):
  A-child (m>=3): (m-1,1^k)@(z,d)     -> BMK(m-1, k, z)
  A-child (m==2): (1^(k+1))@(z,d)    -> AO (main d>=1; k=1,z=0 overstocked)
  B-child (k>=2): (m,1^(k-1))@(z+1,d)-> BMK(m, k-1, z+1)
  B-child (k==1): (m)@(z+1, d=z)     -> ST (main z>=1; z=0 overstocked)
  C-child (z>=1): (m,1^k)@(z-1,d-1)  -> BMK(m, k, z-1), option = 1 xor child
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

BAD = 0
def bad(msg):
    global BAD
    BAD += 1
    print("BAD:", msg)

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

# ---------- published-law classifiers ----------

def ao_claim(k, d, z):
    """K3641 all-ones closed form, X=(1^k): main domain d>=1 + overstocked d<=0."""
    if d >= 1:
        if z == 0:
            return (k % 2) ^ (1 if (d % 4 == (k + 1) % 4 and d <= k - 3) else 0)
        if z % 2 == 1:
            return (k % 2) ^ (1 if (d % 4 == (k + 3 - z) % 4 and d <= k - 1 - z) else 0)
        if d == k - z + 1:
            return 2
        return (k % 2) ^ (1 if (d % 4 == (k + 1 + z) % 4 and d <= k - 3 - z) else 0)
    else:
        n = k + d  # overstocked; value depends only on n (for k >= n)
        if n % 2 == 0:
            return 1 if (z % 4 == (n - 1) % 4 and z <= n - 1) else 0
        if z % 2 == 1 or z >= n:
            return 2
        return 1 if z % 4 == (n - 1) % 4 else 0

def st_claim(m, d, z):
    """K3643 single-token closed form, X=(m): main d>=1 + overstocked d<=0."""
    b = m % 2
    if d >= 1:
        P = set(range(1, max(1, z)))  # d in [1, z-1] with d = z-1 mod 2 -> all of them
        P = {dd for dd in P if dd % 2 == (z - 1) % 2}
        if m < z:
            return b
        if m == z:
            return 2 if d in P else b
        return (1 ^ b) if d in P else b
    else:
        n = m + d
        if z <= n - 1:
            return (n + z) % 2
        return 2 if n % 2 == 1 else 0

def bmk_claim(m, k, z):
    """NEW Theorem BMK: (m,1^k) on diagonal d-z = k-1."""
    sig = (m + k) % 2
    if z < m - 2 * k:
        return 1 ^ sig
    if z == m - 2 * k:
        return 2
    return sig

# ---------- L0: AO/ST classifiers vs engine (broad) ----------
print("== L0: AO main+overstocked vs engine (k<=16, z<=6, d in [-k+1, 16]) ==")
cnt = 0
for k in range(1, 17):
    for z in range(0, 7):
        for d in range(1 - k, 17):
            if k + d < 1:
                continue
            v = H(k + d, (1,) * k, z)
            c = ao_claim(k, d, z)
            cnt += 1
            if v != c:
                bad(f"AO k={k} z={z} d={d}: engine={v} claim={c}")
print(f"L0 AO done: {cnt} cells")

print("== L0b: ST main+overstocked vs engine (m<=16, z<=8, d in [-m+1, 16]) ==")
cnt = 0
for m in range(1, 17):
    for z in range(0, 9):
        for d in range(1 - m, 17):
            if m + d < 1:
                continue
            v = H(m + d, (m,), z)
            c = st_claim(m, d, z)
            cnt += 1
            if v != c:
                bad(f"ST m={m} z={z} d={d}: engine={v} claim={c}")
print(f"L0b ST done: {cnt} cells")

# ---------- BMK statement ----------
print("== BMK statement: m in [2,14], k in [1,8], z in [0,12] ==")
cnt = 0
for m in range(2, 15):
    for k in range(1, 9):
        for z in range(0, 13):
            X = (m,) + (1,) * k
            R = m + 2 * k + z - 1
            v = H(R, X, z)
            c = bmk_claim(m, k, z)
            cnt += 1
            if v != c:
                bad(f"BMK m={m} k={k} z={z}: engine={v} claim={c}")
print(f"BMK statement done: {cnt} cells")

# ---------- BMK KERNEL ----------
print("== BMK KERNEL: option-level verification of the hand proof ==")
cnt = 0
for m in range(2, 11):
    for k in range(1, 7):
        for z in range(0, 11):
            X = (m,) + (1,) * k
            R = m + 2 * k + z - 1
            d = z + k - 1
            v = H(R, X, z)
            opts = set()
            # A-child
            if m >= 3:
                YA = (m - 1,) + (1,) * k
                pA = bmk_claim(m - 1, k, z)
            else:
                YA = (1,) * (k + 1)
                pA = ao_claim(k + 1, d, z)
            vA = H(R - 1, YA, z)
            if vA != pA:
                bad(f"BMK A-child m={m} k={k} z={z}: engine={vA} pred={pA}")
            opts.add(vA)
            # B-child
            if k >= 2:
                YB = (m,) + (1,) * (k - 1)
                pB = bmk_claim(m, k - 1, z + 1)
            else:
                YB = (m,)
                pB = st_claim(m, d, z + 1)
            vB = H(R - 1, YB, z + 1)
            if vB != pB:
                bad(f"BMK B-child m={m} k={k} z={z}: engine={vB} pred={pB}")
            opts.add(vB)
            # C-child
            if z >= 1:
                pC = bmk_claim(m, k, z - 1)
                vC = 1 ^ H(R - 1, X, z - 1)
                if vC != 1 ^ pC:
                    bad(f"BMK C-option m={m} k={k} z={z}: engine={vC} pred={1 ^ pC}")
                opts.add(1 ^ pC)
            if v != mex(opts) or v != bmk_claim(m, k, z):
                bad(f"BMK kernel m={m} k={k} z={z}: v={v} mex={mex(opts)} claim={bmk_claim(m, k, z)}")
            cnt += 1
print(f"BMK KERNEL done: {cnt} cells")

# ---------- cross-checks ----------
print("== X1: k=0 slice (ST diagonal g) as observation: spike at z=m ==")
for m in range(2, 13):
    for z in range(0, 12):
        X = (m,)
        R = m + z - 1  # d = z-1
        if R < 0:
            continue
        v = H(R, X, z)
        c = 2 if z == m else ((1 ^ (m % 2)) if z < m else (m % 2))
        if v != c:
            bad(f"X1 k=0 m={m} z={z}: engine={v} sandwich={c}")
print("X1 done")

print("== X2: published-slice agreement (MW1 (3,1) spike, MW3 (4,1)/(4,1,1)) ==")
checks = [
    (H(5, (3, 1), 1), 2, "MW1 (3,1)@z=1,d=1 = 2"),
    (H(6, (4, 1), 1), 0, "MW3(1) (4,1)@z=1,d=1 = 0 = 1^sig"),
    (H(7, (4, 1), 2), 2, "MW3(2) (4,1)@z=2,d=2 = 2"),
    (H(7, (4, 1, 1), 0), 2, "MW3(0) (4,1,1)@z=0,d=1 = 2"),
    (H(3, (2, 1), 0), 2, "BMK m=2,k=1 spike (2,1)@z=0,d=0 = 2"),
    (H(9, (5, 1), 3), 2, "bound-4 (5,1)@z=3,d=3 = 2"),
    (H(9, (5, 1, 1), 1), 2, "bound-4 (5,1,1)@z=1,d=2 = 2"),
]
for got, exp, desc in checks:
    if got != exp:
        bad(f"X2 {desc}: engine={got} expected={exp}")
print("X2 done")

print()
print(f"TOTAL BAD = {BAD}")
print("ALL PASS" if BAD == 0 else "FAILED")
