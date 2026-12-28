#!/usr/bin/env python3
"""probe_bmkclosure.py - BMK rider universalization probe: (m,1^k) on c=k-1.

BMK claim (rider pattern, K3661/K3679): (B+1,1^k) on bound-B (line c=k-1)
has sandwich z* = B+1-2k, i.e. for X=(m,1^k) on line c=k-1: z* = m-2k.

Children of W(m,k,z) := H(R, (m,1^k), z) on c = d-z = k-1 (d=k-1+z,
R = m+2k+z-1):
  A (reduce m): (m-1,1^k) at (d,z)   -> same line, row m-1
  B (remove 1):  (m,1^{k-1}) at (d,z+1) -> c=k-2=(k-1)-1, row k-1
                 k=1: single (m) at (d,z+1) -> c=-1 (singles family S1)
  C (flip):     (m,1^k) at (d-1,z-1)  -> same line, z-1
Base: m=2 -> A-child is all-ones 1^{k+1} on c=k-1 = n-2 (n=k+1).

This probe computes engine tables (including below-domain d<1 cells),
checks the BMK sandwich claim, verifies the mex closure, and prints the
boundary tables (singles c=-1, all-ones c=n-2, rows m=2,3,4, k=1).
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def sandwich(sig, z, zstar):
    if z == zstar:
        return 2
    return (1 ^ sig) if z < zstar else sig

def bmk_claim(m, k, z):
    sig = (m + k) % 2
    return sandwich(sig, z, m - 2 * k)

MM, KK, ZZ = 12, 12, 15

W = {}  # (m,k,z) on line c=k-1
for m in range(2, MM + 1):
    for k in range(1, KK + 1):
        for z in range(0, ZZ + 2):
            d = k - 1 + z
            R = m + k + d
            assert R >= 0, (m, k, z)
            W[(m, k, z)] = H(R, (m,) + (1,) * k, z)

S1 = {}  # single (m) on line c=-1: d = z-1
for m in range(1, MM + 3):
    for z in range(0, ZZ + 2):
        d = z - 1
        R = m + d
        if R < -3:
            continue
        S1[(m, z)] = H(R, (m,), z)

A2 = {}  # all-ones 1^n on line c=n-2: d = n-2+z
for n in range(2, KK + 3):
    for z in range(0, ZZ + 1):
        d = n - 2 + z
        R = n + d
        if R < -3:
            continue
        A2[(n, z)] = H(R, (1,) * n, z)

# ---- (1) BMK sandwich claim vs engine ----
print("== (1) BMK sandwich z*=m-2k vs engine, m in [2,12], k in [1,12], z in [0,15] ==")
bad_rows = 0
for m in range(2, MM + 1):
    for k in range(1, KK + 1):
        devs = []
        for z in range(0, ZZ + 1):
            d = k - 1 + z
            c = bmk_claim(m, k, z)
            if W[(m, k, z)] != c:
                devs.append((z, W[(m, k, z)], c, d))
        if devs:
            bad_rows += 1
            print(f"  m={m:2d} k={k:2d} FAIL  devs: " + " ".join(
                f"z{z}=v{v}(claim {c},d={dd})" for z, v, c, dd in devs))
print(f"rows with deviations: {bad_rows}")

# ---- (2) mex closure ----
print()
print("== (2) mex closure: mex{A,B,C} == W for m in [3,12], k in [1,12], z in [0,15] ==")
bad = 0
cnt = 0
for m in range(3, MM + 1):
    for k in range(1, KK + 1):
        for z in range(0, ZZ + 1):
            A = W[(m - 1, k, z)]
            B = W[(m, k - 1, z + 1)] if k >= 2 else S1[(m, z + 1)]
            opts = {A, B}
            if z >= 1:
                opts.add(1 ^ W[(m, k, z - 1)])
            g = 0
            while g in opts:
                g += 1
            cnt += 1
            if g != W[(m, k, z)]:
                bad += 1
                if bad <= 15:
                    print(f"  BAD m={m} k={k} z={z}: mex={g} engine={W[(m,k,z)]}")
print(f"mex closure: {cnt} cells checked, BAD = {bad}")

# ---- (3) boundary tables ----
print()
print("== (3a) singles S1(m,z) on c=-1 (rows m, cols z=0..15) ==")
print("      m\\z " + " ".join(f"{z:2d}" for z in range(0, ZZ + 1)))
for m in range(1, MM + 3):
    print(f"      {m:2d}  " + " ".join(f"{S1.get((m, z), -9):2d}" for z in range(0, ZZ + 1)))

print()
print("== (3b) all-ones A2(n,z) on c=n-2 (rows n, cols z=0..15) ==")
print("      n\\z " + " ".join(f"{z:2d}" for z in range(0, ZZ + 1)))
for n in range(2, KK + 3):
    print(f"      {n:2d}  " + " ".join(f"{A2.get((n, z), -9):2d}" for z in range(0, ZZ + 1)))

print()
print("== (3c) row m=2: W(2,k,z) on c=k-1 (rows k, cols z=0..15) ==")
print("      k\\z " + " ".join(f"{z:2d}" for z in range(0, ZZ + 1)))
for k in range(1, KK + 1):
    print(f"      {k:2d}  " + " ".join(f"{W[(2, k, z)]:2d}" for z in range(0, ZZ + 1)))

print()
print("== (3d) rows m=3,4: W(m,k,z) (rows k, cols z=0..15) ==")
for m in (3, 4):
    print(f"  m={m}:  k\\z " + " ".join(f"{z:2d}" for z in range(0, ZZ + 1)))
    for k in range(1, KK + 1):
        print(f"      {k:2d}  " + " ".join(f"{W[(m, k, z)]:2d}" for z in range(0, ZZ + 1)))

print()
print("== (3e) W(m,1,z) k=1 rows (rows m=2..12, cols z=0..15) ==")
print("      m\\z " + " ".join(f"{z:2d}" for z in range(0, ZZ + 1)))
for m in range(2, MM + 1):
    print(f"      {m:2d}  " + " ".join(f"{W[(m, 1, z)]:2d}" for z in range(0, ZZ + 1)))
