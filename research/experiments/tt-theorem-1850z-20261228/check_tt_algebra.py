#!/usr/bin/env python3
"""check_tt_algebra.py - TT rider universalization: (m,2,1^j) on c=j.

TT claim (K3677 sec.7 / K3679 TT7): (B,2,1^j) on bound-B (line c=j) has
sandwich z* = B-3-2j, i.e. for X=(m,2,1^j) on line c=j (d=j+z,
R=m+2j+z+2): z* = m-3-2j, sigma = (m+j+2) mod 2.

Closure (Lemma 0): moves from (m,2,1^j)@(d,z) on c=j:
  A (reduce m, m>=3): (m-1,2,1^j)@(d,z)   -> same line, row m-1
     (m=2: reducing either 2 gives (2,1^{j+1})@(d,z) -> BMK line
      c=(j+1)-1=j -> W(2,j+1,z) [K3684 theorem])
  D (reduce the 2-token, m>=3): (m,1^{j+1})@(d,z) -> BMK line c=j
     -> W(m,j+1,z) [K3684 theorem]
  B (remove a 1, j>=1): (m,2,1^{j-1})@(d,z+1) -> c=j-1, row j-1
  C (flip, z>=1): same row, z-1
So the TT family closes with ONLY itself + the BMK family (theorem).

Base rows: m=2 (A-child = BMK row 2) and j=0 (no B-child, D = BMK row k=1).
Claim: T(m,j,z) = sandwich(z; m-3-2j, (m+j+2) mod 2) for ALL m>=2, j>=0,
z>=0, ZERO exceptions expected (R=m+2j+z+2>=4, no cutoffs in-family).

This script: (1) probes the claim vs engine over m in [2,12], j in [0,12],
z in [0,15]; (2) implements the claim-only recursion TtHat (BMK children
from the K3684 claim formulas, T-children by mex) and compares with the
engine over m in [2,20], j in [0,20], z in [0,30].
"""
import sys
sys.setrecursionlimit(1000000)
from functools import lru_cache
from engine import H

def sandwich(z, zstar, sig):
    if z == zstar:
        return 2
    return (1 ^ sig) if z < zstar else sig

def tt_claim(m, j, z):
    return sandwich(z, m - 3 - 2 * j, (m + j + 2) % 2)

def bmk_claim(m, k, z):
    """BMK sandwich [K3684 theorem]."""
    return sandwich(z, m - 2 * k, (m + k) % 2)

def bmk_row2(k, z):
    """BMK row m=2 [K3684 Lemma R2']: k=1: [2,1,1,...]; k>=2: (k+2)%2."""
    if k == 1:
        return 2 if z == 0 else 1
    return (k + 2) % 2

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

@lru_cache(maxsize=None)
def tthat(m, j, z):
    """Claim-only recursion for T(m,j,z) on line c=j."""
    if m == 2:
        opts = {bmk_row2(j + 1, z)}
        if j >= 1:
            opts.add(tthat(2, j - 1, z + 1))
        if z >= 1:
            opts.add(1 ^ tthat(2, j, z - 1))
        return mex(opts)
    if j == 0:
        opts = {tthat(m - 1, 0, z), bmk_claim(m, 1, z)}
        if z >= 1:
            opts.add(1 ^ tthat(m, 0, z - 1))
        return mex(opts)
    opts = {tthat(m - 1, j, z), bmk_claim(m, j + 1, z), tthat(m, j - 1, z + 1)}
    if z >= 1:
        opts.add(1 ^ tthat(m, j, z - 1))
    return mex(opts)

# ---- (1) probe: claim vs engine ----
print("== (1) TT sandwich z*=m-3-2j vs engine, m in [2,12], j in [0,12], z in [0,15] ==")
bad_rows = 0
cells1 = 0
for m in range(2, 13):
    for j in range(0, 13):
        devs = []
        for z in range(0, 16):
            d = j + z
            R = m + 2 + j + d
            v = H(R, (m, 2) + (1,) * j, z)
            cells1 += 1
            if v != tt_claim(m, j, z):
                devs.append((z, v, tt_claim(m, j, z)))
        if devs:
            bad_rows += 1
            print(f"  m={m:2d} j={j:2d} FAIL  devs: " + " ".join(
                f"z{z}=v{v}(claim {c})" for z, v, c in devs))
print(f"(1) rows with deviations: {bad_rows} ({cells1} cells)")

# ---- (2) claim-only recursion vs engine ----
print()
print("== (2) TtHat vs engine, m in [2,20], j in [0,20], z in [0,30] ==")
BAD_T = 0
BAD_C = 0
cnt = 0
for m in range(2, 21):
    for j in range(0, 21):
        for z in range(0, 31):
            d = j + z
            R = m + 2 + j + d
            v_engine = H(R, (m, 2) + (1,) * j, z)
            v_hat = tthat(m, j, z)
            v_claim = tt_claim(m, j, z)
            cnt += 1
            if v_engine != v_hat:
                BAD_T += 1
                if BAD_T <= 15:
                    print(f"BAD tthat m={m} j={j} z={z}: engine={v_engine} tthat={v_hat}")
            if v_engine != v_claim:
                BAD_C += 1
                if BAD_C <= 15:
                    print(f"BAD tt    m={m} j={j} z={z}: engine={v_engine} tt={v_claim}")
print(f"(2) cells checked: {cnt}")
print(f"TtHat vs engine : BAD = {BAD_T}")
print(f"TT claim vs engine: BAD = {BAD_C}")
print("ALL PASS" if (BAD_T == 0 and BAD_C == 0 and bad_rows == 0) else "FAILED")

# ---- (3) base-row tables for the record ----
print()
print("== (3) row m=2: T(2,j,z) (rows j, cols z=0..12) ==")
print("      j\\z " + " ".join(f"{z:2d}" for z in range(0, 13)))
for j in range(0, 13):
    print(f"      {j:2d}  " + " ".join(
        f"{H(2 + 2 + j + j + z, (2, 2) + (1,) * j, z):2d}" for z in range(0, 13)))
print()
print("== (4) row j=0: T(m,0,z) (rows m=2..12, cols z=0..12) ==")
print("      m\\z " + " ".join(f"{z:2d}" for z in range(0, 13)))
for m in range(2, 13):
    print(f"      {m:2d}  " + " ".join(
        f"{H(m + 2 + z, (m, 2), z):2d}" for z in range(0, 13)))
