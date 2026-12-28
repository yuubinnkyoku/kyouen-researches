#!/usr/bin/env python3
"""xcheck_cm6slices.py - third-party independent verification of K3699-cm6
(c=j-6 boundary slices A8/S7; prove_slices6.py in ../cm6-slices-2026z-20261228).

Independent lane (2115z, 2026-12-28). The verifier is NOT the item's author.

  (X1) rerun: execute the published prove_slices6.py verbatim. The local copy
       was sha256-verified against the published MANIFEST-sha256
       (0fba9393c73d03b5d9c2368703488c6a3ad2a30267fa583209c0c9de14e42a2c)
       and runs on the pinned common engine blob
       (952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248).
  (X2) independent grids: raw engine vs claimA8/claimS7 on bounds DISJOINT
       from the author's cross_engine (k,m<=30, z<=70) and far_spots
       (A8 z in {40,60,100,160}; S7 m<=40, dz in {-5..60}): here A8 k<=45 x
       z<=95, S7 m<=45 x z<=95 (covers every moving-sandwich position z=m
       for m<=45 plus both sides), far A8 z in {31,47,83,127,199} with
       k in {5,8,11,13,16,21,29,37,45}, far S7 m in {9,13,16,21,29,37,45}
       with dz in {-7,-3,-1,0,1,3,7,33,97}, plus all R=0 base cells.
       Catches grid-specific or spot-specific mistakes in the author's
       checkers, and specifically stress-tests the S7 moving-sandwich
       position claim z* = m at larger m than the author's spots.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SIB = os.path.join(HERE, "..", "cm6-slices-2026z-20261228")
sys.path.insert(0, SIB)
sys.setrecursionlimit(1000000)

from engine import H          # noqa: E402
from prove_slices6 import claimA8, claimS7  # noqa: E402


def x1_rerun():
    print("== X1: rerun of published prove_slices6.py (verbatim) ==")
    r = subprocess.run([sys.executable, os.path.join(SIB, "prove_slices6.py")],
                       capture_output=True, text=True, cwd=SIB)
    print(r.stdout, end="")
    if r.returncode != 0:
        print("X1 FAILED: nonzero exit", r.returncode)
        print(r.stderr[-2000:])
        return 1
    if not r.stdout.rstrip().endswith("ALL PASS"):
        print("X1 FAILED: no ALL PASS")
        return 1
    print("X1 OK (ALL PASS reproduced)")
    return 0


def x2_grids():
    print("== X2: independent grids (raw engine vs claims) ==")
    BAD = 0
    # A8: k in [0,45] x z in [0,95]  (author used k<=30, z<=70)
    TOT = 0
    for k in range(0, 46):
        for z in range(0, 96):
            R = 2 * k + z - 8
            if R < 0:
                continue
            TOT += 1
            if H(R, tuple([1] * k), z) != claimA8(k, z):
                BAD += 1
                print(f"X2-A8 k={k} z={z}")
    print(f"X2 A8 grid (k<=45, z<=95): cells={TOT} BAD={BAD}")
    # S7: m in [1,45] x z in [0,95]  (author used m<=30, z<=70);
    # z<=95 covers the moving sandwich z=m for every m<=45 plus both sides
    TOT2 = 0
    for m in range(1, 46):
        for z in range(0, 96):
            R = m + z - 7
            if R < 0:
                continue
            TOT2 += 1
            if H(R, (m,), z) != claimS7(m, z):
                BAD += 1
                print(f"X2-S7 m={m} z={z}")
    print(f"X2 S7 grid (m<=45, z<=95): cells={TOT2} BAD={BAD}")
    # far spots A8: disjoint z set (author: z in {40,60,100,160})
    TOT3 = 0
    for k in [5, 8, 11, 13, 16, 21, 29, 37, 45]:
        for z in [31, 47, 83, 127, 199]:
            R = 2 * k + z - 8
            if R < 0:
                continue
            TOT3 += 1
            if H(R, tuple([1] * k), z) != claimA8(k, z):
                BAD += 1
                print(f"X2-FAR-A8 k={k} z={z}")
    # far spots S7: sandwich position z=m and both sides, larger m than author
    for m in [9, 13, 16, 21, 29, 37, 45]:
        for dz in [-7, -3, -1, 0, 1, 3, 7, 33, 97]:
            z = m + dz
            if z < 0:
                continue
            R = m + z - 7
            if R < 0:
                continue
            TOT3 += 1
            if H(R, (m,), z) != claimS7(m, z):
                BAD += 1
                print(f"X2-FAR-S7 m={m} z={z} (dz={dz})")
    print(f"X2 far spots (A8 z in {{31,47,83,127,199}}; S7 sandwich dz set): cells={TOT3} BAD={BAD}")
    # R=0 base cells: claim must be 0 AND engine must be 0
    TOT4 = 0
    for k in range(0, 5):
        z = 8 - 2 * k
        TOT4 += 1
        if claimA8(k, z) != 0 or H(0, tuple([1] * k), z) != 0:
            BAD += 1
            print(f"X2-BASE-A8 k={k} z={z}")
    for m in range(0, 8):
        z = 7 - m
        TOT4 += 1
        if claimS7(m, z) != 0 or H(0, (m,), z) != 0:
            BAD += 1
            print(f"X2-BASE-S7 m={m} z={z}")
    print(f"X2 R=0 base cells: cells={TOT4} BAD={BAD}")
    total = TOT + TOT2 + TOT3 + TOT4
    print(f"X2 total: cells={total} BAD={BAD}")
    return BAD


if __name__ == "__main__":
    bad = 0
    bad += x1_rerun()
    bad += x2_grids()
    print("XCHECK ALL PASS" if bad == 0 else "XCHECK FAILED")
