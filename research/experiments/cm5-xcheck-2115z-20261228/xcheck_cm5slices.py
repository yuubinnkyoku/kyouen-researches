#!/usr/bin/env python3
"""xcheck_cm5slices.py - third-party independent verification of K3698
(c=j-5 boundary slices A7/S6; prove_slices5.py in ../cm5-slices-2026z-20261228).

Independent lane (2115z, 2026-12-28). The verifier is NOT the K3698 author.

  (X1) rerun: execute the published prove_slices5.py verbatim. The local copy
       was sha256-verified against the published MANIFEST-sha256
       (4aab68d6e60114e00f5b07ff59e85e91bd0cb2ab014fc913953b56ac08c9684b)
       and runs on the pinned common engine blob
       (952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248).
  (X2) independent grids: raw engine vs claimA7/claimS6 on bounds DISJOINT
       from the author's cross_engine (k,m<=24, z<=40) and far_spots
       (z in {40,60,100,160}): here k<=40 x z<=60 (A7), m<=40 x z<=60 (S6),
       far z in {31,47,83,127,199} with rows {5,8,11,13,16,17,21,22,25,29,
       31,33,37,40}, plus all R=0 base cells. Catches grid-specific or
       spot-specific mistakes in the author's checkers.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SIB = os.path.join(HERE, "..", "cm5-slices-2026z-20261228")
sys.path.insert(0, SIB)
sys.setrecursionlimit(1000000)

from engine import H          # noqa: E402
from prove_slices5 import claimA7, claimS6  # noqa: E402


def x1_rerun():
    print("== X1: rerun of published prove_slices5.py (verbatim) ==")
    r = subprocess.run([sys.executable, os.path.join(SIB, "prove_slices5.py")],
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
    TOT = 0
    # A7: k in [0,40] x z in [0,60]  (author used k<=24, z<=40)
    for k in range(0, 41):
        for z in range(0, 61):
            R = 2 * k + z - 7
            if R < 0:
                continue
            TOT += 1
            if H(R, tuple([1] * k), z) != claimA7(k, z):
                BAD += 1
                print(f"X2-A7 k={k} z={z}")
    print(f"X2 A7 grid (k<=40, z<=60): cells={TOT} BAD={BAD}")
    # S6: m in [1,40] x z in [0,60]  (author used m<=24, z<=40)
    TOT2 = 0
    for m in range(1, 41):
        for z in range(0, 61):
            R = m + z - 6
            if R < 0:
                continue
            TOT2 += 1
            if H(R, (m,), z) != claimS6(m, z):
                BAD += 1
                print(f"X2-S6 m={m} z={z}")
    print(f"X2 S6 grid (m<=40, z<=60): cells={TOT2} BAD={BAD}")
    # far spots: disjoint z set and denser row set (author: z in {40,60,100,160})
    TOT3 = 0
    for k in [5, 8, 11, 13, 16, 17, 21, 22, 25, 29, 31, 33, 37, 40]:
        for z in [31, 47, 83, 127, 199]:
            R = 2 * k + z - 7
            if R < 0:
                continue
            TOT3 += 1
            if H(R, tuple([1] * k), z) != claimA7(k, z):
                BAD += 1
                print(f"X2-FAR-A7 k={k} z={z}")
    for m in [5, 8, 11, 13, 16, 17, 21, 22, 25, 29, 31, 33, 37, 40]:
        for z in [31, 47, 83, 127, 199]:
            R = m + z - 6
            if R < 0:
                continue
            TOT3 += 1
            if H(R, (m,), z) != claimS6(m, z):
                BAD += 1
                print(f"X2-FAR-S6 m={m} z={z}")
    print(f"X2 far spots (rows 5..40, z in {{31,47,83,127,199}}): cells={TOT3} BAD={BAD}")
    # R=0 base cells: claim must be 0 AND engine must be 0
    TOT4 = 0
    for k in range(0, 4):
        z = 7 - 2 * k
        TOT4 += 1
        if claimA7(k, z) != 0 or H(0, tuple([1] * k), z) != 0:
            BAD += 1
            print(f"X2-BASE-A7 k={k} z={z}")
    for m in range(0, 7):
        z = 6 - m
        TOT4 += 1
        if claimS6(m, z) != 0 or H(0, (m,), z) != 0:
            BAD += 1
            print(f"X2-BASE-S6 m={m} z={z}")
    print(f"X2 R=0 base cells: cells={TOT4} BAD={BAD}")
    total = TOT + TOT2 + TOT3 + TOT4
    print(f"X2 total: cells={total} BAD={BAD}")
    return BAD


if __name__ == "__main__":
    bad = 0
    bad += x1_rerun()
    bad += x2_grids()
    print("XCHECK ALL PASS" if bad == 0 else "XCHECK FAILED")
