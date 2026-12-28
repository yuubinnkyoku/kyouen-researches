#!/usr/bin/env python3
"""probe_ck3closure.py - CK3 closure probe: is the (m,1^k) recursion on c=k-3 closed?

Children of V(m,k,z) := H(R, (m,1^k), z) on the line c = d-z = k-3
(d = k-3+z, R = m+2k+z-3):
  A (reduce m->m-1): (m-1,1^k) at same (d,z)  -> line c=k-3, row m-1
  B (remove a 1):     (m,1^{k-1}) at (d,z+1)  -> line c=k-4 = (k-1)-3, row k-1
     k=1: single (m) at (d,z+1)              -> line c=-3 (singles family S)
  C (flip, z>=1):     (m,1^k) at (d-1,z-1)   -> same line, z-1
Base rows: m=2 -> A-child is all-ones 1^{k+1} on line c=k-3 (= n-4, n=k+1).

This probe computes engine tables for V (m in [2,12], k in [1,12], z in [0,15],
including below-census-domain cells d<1), singles S(m,z) on c=-3, and all-ones
A1(n,z) on c=n-4, then:
 (1) checks the CK3 sandwich claim against V over the full range,
 (2) verifies the mex closure numerically: mex{A,B,C} == V cell by cell,
 (3) prints the boundary tables for pattern identification.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def sandwich(sig, z, zstar):
    if z == zstar:
        return 2
    return (1 ^ sig) if z < zstar else sig

def ck3_claim(m, k, z):
    """CK3 sandwich value for row (m,1^k) on c=k-3 at height z. None if z* < z
    would still be 'pure sigma' -> handled by sandwich with negative z*."""
    sig = (m + k) % 2
    zstar = (m - 2) if k == 1 else (m + 2 - 2 * k)
    return sandwich(sig, z, zstar)

MM, KK, ZZ = 12, 12, 15

# ---- engine tables ----
V = {}  # (m,k,z) -> value on line c=k-3
for m in range(2, MM + 1):
    for k in range(1, KK + 1):
        for z in range(0, ZZ + 2):
            d = k - 3 + z
            R = m + k + d
            assert R >= 0, (m, k, z)
            V[(m, k, z)] = H(R, (m,) + (1,) * k, z)

S = {}  # single (m) on line c=-3: d = z-3
for m in range(1, MM + 3):
    for z in range(0, ZZ + 2):
        d = z - 3
        R = m + d
        if R < 0:
            continue
        S[(m, z)] = H(R, (m,), z)

A1 = {}  # all-ones 1^n on line c=n-4: d = n-4+z
for n in range(2, KK + 3):
    for z in range(0, ZZ + 1):
        d = n - 4 + z
        R = n + d
        if R < 0:
            continue
        A1[(n, z)] = H(R, (1,) * n, z)

# ---- (1) CK3 sandwich claim vs engine ----
print("== (1) CK3 sandwich claim vs engine, rows m in [2,12], k in [1,12], z in [0,15] ==")
print("   (cells below census domain d<1 included; . = match, else z:value list)")
bad_rows = []
for m in range(2, MM + 1):
    for k in range(1, KK + 1):
        devs = []
        for z in range(0, ZZ + 1):
            d = k - 3 + z
            c = ck3_claim(m, k, z)
            if V[(m, k, z)] != c:
                devs.append((z, V[(m, k, z)], c, d))
        tag = "." if not devs else "FAIL"
        indom = [z for z in range(0, ZZ + 1) if k - 3 + z >= 1]
        devs_dom = [x for x in devs if x[0] in indom]
        if devs_dom:
            bad_rows.append((m, k, devs_dom, devs))
        if devs:
            print(f"  m={m:2d} k={k:2d} {tag}  devs: " + " ".join(
                f"z{z}=v{v}(claim {c},d={dd})" for z, v, c, dd in devs))
print(f"rows with IN-DOMAIN deviations: {len(bad_rows)}")
for m, k, dd, _ in bad_rows:
    print(f"  in-domain FAIL row: m={m} k={k}: {dd}")

# ---- (2) mex closure check: children (from engine) mex == V ----
print()
print("== (2) mex closure: mex{A,B,C} == V for m in [3,12], k in [1,12], z in [0,15] ==")
bad = 0
cnt = 0
for m in range(3, MM + 1):
    for k in range(1, KK + 1):
        for z in range(0, ZZ + 1):
            d = k - 3 + z
            A = V[(m - 1, k, z)]
            if k >= 2:
                B = V[(m, k - 1, z + 1)]
            else:
                B = S[(m, z + 1)]
            opts = {A, B}
            if z >= 1:
                opts.add(1 ^ V[(m, k, z - 1)])
            g = 0
            while g in opts:
                g += 1
            cnt += 1
            if g != V[(m, k, z)]:
                bad += 1
                if bad <= 20:
                    print(f"  BAD m={m} k={k} z={z}: mex={g} engine={V[(m,k,z)]} opts={sorted(opts)}")
print(f"mex closure: {cnt} cells checked, BAD = {bad}")

# ---- (3) boundary tables ----
print()
print("== (3a) singles S(m,z) on c=-3 (rows m, cols z=0..15) ==")
print("      m\\z " + " ".join(f"{z:2d}" for z in range(0, ZZ + 1)))
for m in range(1, MM + 3):
    row = []
    for z in range(0, ZZ + 1):
        row.append(f"{S.get((m, z), -9):2d}")
    print(f"      {m:2d}  " + " ".join(row))

print()
print("== (3b) all-ones A1(n,z) on c=n-4 (rows n, cols z=0..15) ==")
print("      n\\z " + " ".join(f"{z:2d}" for z in range(0, ZZ + 1)))
for n in range(2, KK + 3):
    row = []
    for z in range(0, ZZ + 1):
        row.append(f"{A1.get((n, z), -9):2d}")
    print(f"      {n:2d}  " + " ".join(row))

print()
print("== (3c) row m=2: V(2,k,z) on c=k-3 (rows k, cols z=0..15) ==")
print("      k\\z " + " ".join(f"{z:2d}" for z in range(0, ZZ + 1)))
for k in range(1, KK + 1):
    print(f"      {k:2d}  " + " ".join(f"{V[(2, k, z)]:2d}" for z in range(0, ZZ + 1)))

print()
print("== (3d) rows m=3,4: V(m,k,z) (rows k, cols z=0..15) ==")
for m in (3, 4):
    print(f"  m={m}:  k\\z " + " ".join(f"{z:2d}" for z in range(0, ZZ + 1)))
    for k in range(1, KK + 1):
        print(f"      {k:2d}  " + " ".join(f"{V[(m, k, z)]:2d}" for z in range(0, ZZ + 1)))

print()
print("== (3e) V(m,1,z) k=1 rows (rows m=2..12, cols z=0..15) ==")
print("      m\\z " + " ".join(f"{z:2d}" for z in range(0, ZZ + 1)))
for m in range(2, MM + 1):
    print(f"      {m:2d}  " + " ".join(f"{V[(m, 1, z)]:2d}" for z in range(0, ZZ + 1)))
