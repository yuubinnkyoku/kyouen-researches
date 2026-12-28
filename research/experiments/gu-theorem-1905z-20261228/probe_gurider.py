#!/usr/bin/env python3
"""probe_gurider.py - GU rider reconnaissance: (m,1^k) on c=k-2 (pure sigma?).

GU rider claim (K3679 rider pattern): (B,1^k) on bound-B is pure sigma
(w* = -(B-3) < 0 in GU K3658 terms). Line: (m,1^k) on c=k-2
(d=k-2+z, R=m+2k+z-2).

Closure: A: row (m-1,k) same line; B: (m,1^{k-1})@(d,z+1) on c=k-3 =
the CK3 line (K3683 theorem!) for k-1>=1; k=1: single (m) on c=-2 (NEW
boundary family); C: same row z-1. Row m=2: A-child = all-ones 1^{k+1}
on c=k-2 = n-3 (NEW boundary family). Row k=1: (m,1) on c=-1 (NEW).

This probe: (1) checks the pure-sigma claim vs engine, (2) prints the
boundary tables (singles c=-2, all-ones c=n-3, rows m=2 and k=1),
(3) verifies the mex closure numerically. Reconnaissance only - the
universal proof is the next session's task.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

MM, KK, ZZ = 14, 14, 15

G = {}  # (m,k,z) on line c=k-2
for m in range(2, MM + 1):
    for k in range(1, KK + 1):
        for z in range(0, ZZ + 2):
            d = k - 2 + z
            R = m + k + d
            assert R >= 0, (m, k, z)
            G[(m, k, z)] = H(R, (m,) + (1,) * k, z)

print("== (1) pure-sigma claim vs engine, m in [2,14], k in [1,14], z in [0,15] ==")
bad_rows = 0
for m in range(2, MM + 1):
    for k in range(1, KK + 1):
        devs = []
        for z in range(0, ZZ + 1):
            if G[(m, k, z)] != (m + k) % 2:
                devs.append((z, G[(m, k, z)]))
        if devs:
            bad_rows += 1
            print(f"  m={m:2d} k={k:2d} FAIL  devs: " + " ".join(f"z{z}=v{v}" for z, v in devs))
print(f"(1) rows with deviations: {bad_rows}")

print()
print("== (2) mex closure (children incl. CK3 line for B), m in [3,14], k in [1,14], z in [0,15] ==")
bad = 0
cnt = 0
for m in range(3, MM + 1):
    for k in range(1, KK + 1):
        for z in range(0, ZZ + 1):
            A = G[(m - 1, k, z)]
            if k >= 2:
                # B-child: (m,1^{k-1}) on c=k-3 = CK3 line
                d = k - 2 + z
                B = H(m + k - 1 + d, (m,) + (1,) * (k - 1), z + 1)
            else:
                d = k - 2 + z
                B = H(m + d, (m,), z + 1)  # single (m) on c=-2
            opts = {A, B}
            if z >= 1:
                opts.add(1 ^ G[(m, k, z - 1)])
            g = 0
            while g in opts:
                g += 1
            cnt += 1
            if g != G[(m, k, z)]:
                bad += 1
                if bad <= 10:
                    print(f"  BAD m={m} k={k} z={z}: mex={g} engine={G[(m,k,z)]} opts={sorted(opts)}")
print(f"(2) mex closure: {cnt} cells, BAD = {bad}")

print()
print("== (3a) singles on c=-2 (rows m=1..14, cols z=0..15) ==")
print("      m\\z " + " ".join(f"{z:2d}" for z in range(0, ZZ + 1)))
for m in range(1, 15):
    row = []
    for z in range(0, ZZ + 1):
        d = z - 2
        R = m + d
        row.append(f"{H(R, (m,), z) if R >= -3 else -9:2d}")
    print(f"      {m:2d}  " + " ".join(row))

print()
print("== (3b) all-ones 1^n on c=n-3 (rows n=2..14, cols z=0..15) ==")
print("      n\\z " + " ".join(f"{z:2d}" for z in range(0, ZZ + 1)))
for n in range(2, 15):
    row = []
    for z in range(0, ZZ + 1):
        d = n - 3 + z
        R = n + d
        row.append(f"{H(R, (1,) * n, z) if R >= -3 else -9:2d}")
    print(f"      {n:2d}  " + " ".join(row))

print()
print("== (3c) row m=2: G(2,k,z) on c=k-2 (rows k, cols z=0..15) ==")
print("      k\\z " + " ".join(f"{z:2d}" for z in range(0, ZZ + 1)))
for k in range(1, KK + 1):
    print(f"      {k:2d}  " + " ".join(f"{G[(2, k, z)]:2d}" for z in range(0, ZZ + 1)))

print()
print("== (3d) row k=1: G(m,1,z) on c=-1 (rows m=2..14, cols z=0..15) ==")
print("      m\\z " + " ".join(f"{z:2d}" for z in range(0, ZZ + 1)))
for m in range(2, 15):
    print(f"      {m:2d}  " + " ".join(f"{G[(m, 1, z)]:2d}" for z in range(0, ZZ + 1)))
