#!/usr/bin/env python3
"""x2_diffcheck.py - independent cross-check of the two c=j-6 classifiers.

Lane 2200z (this lane) wrote prove_cm6.py with its own classifier claim6(b,m,j,z)
(extracted from K3701's verify_cm6law.py engine-fit, A8/S7 slices kept separate).
Lane 2026z published K3703 with claim(m,b,j,z) (A8 embedded as the (1,1) row).

X2: compare the two classifiers cell-by-cell over a wide grid, and compare
BOTH against the raw engine H (byte-exact engine.py, sha256 952fcdae...) on a
sampled subgrid. Any mismatch => at least one classifier is wrong.
"""
import sys
sys.setrecursionlimit(1000000)
sys.path.insert(0, ".")           # my prove_cm6 (claim6, claimA8, claimS7)
sys.path.insert(1, "their-verbatim")  # their prove_cm6 (claim, claimS7 as theirs)

import importlib.util

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

mine = load("mine", "prove_cm6.py")
# their module imports 'engine' at top level only inside check_engine_model,
# so loading is safe from any cwd that has engine.py; run from repo kit root.
theirs = load("theirs", "their-verbatim/prove_cm6.py")

from engine import H

def Rof(m, b, j, z):
    return m + b + 2 * j + z - 6

BAD = 0; TOT = 0

# (1) classifier-vs-classifier over a wide (m,b,j,z) grid, in-domain cells.
#     mine: claim6(b,m,j,z); theirs: claim(m,b,j,z). Both claim R>=0 cells.
for b in range(1, 13):
    for m in range(max(b, 2), 41):
        for j in range(0, 33):
            for z in range(0, 33):
                if Rof(m, b, j, z) < 0:
                    continue
                TOT += 1
                v1 = mine.claim6(b, m, j, z)
                v2 = theirs.claim(m, b, j, z)
                if v1 != v2:
                    BAD += 1
                    if BAD <= 20:
                        print(f"DIFF m={m} b={b} j={j} z={z}: mine={v1} theirs={v2}")
print(f"classifier diff: cells={TOT} DIFF={BAD}")

# (2) A8 slice: mine.claimA8(k,z) vs theirs.claim(1,1,k-2,z) for k>=2.
BAD2 = 0; TOT2 = 0
for k in range(2, 40):
    for z in range(0, 40):
        if Rof(1, 1, k - 2, z) < 0:
            continue
        TOT2 += 1
        v1 = mine.claimA8(k, z)
        v2 = theirs.claim(1, 1, k - 2, z)
        if v1 != v2:
            BAD2 += 1
            if BAD2 <= 10:
                print(f"A8DIFF k={k} z={z}: mine={v1} theirs={v2}")
print(f"A8 slice diff: cells={TOT2} DIFF={BAD2}")

# (3) S7 slice: mine.claimS7(m,z) vs theirs.claimS7(m,z).
BAD3 = 0; TOT3 = 0
for m in range(0, 45):
    for z in range(0, 45):
        if m + z - 7 < 0:
            continue
        TOT3 += 1
        if mine.claimS7(m, z) != theirs.claimS7(m, z):
            BAD3 += 1
            if BAD3 <= 10:
                print(f"S7DIFF m={m} z={z}")
print(f"S7 slice diff: cells={TOT3} DIFF={BAD3}")

# (4) both classifiers vs the RAW ENGINE on a sampled subgrid (triple check).
BAD4 = 0; TOT4 = 0
for b in range(1, 7):
    for m in range(max(b, 2), 25):
        for j in range(0, 13):
            for z in range(0, 25):
                R = Rof(m, b, j, z)
                if R < 0:
                    continue
                TOT4 += 1
                X = tuple(sorted((m, b) + (1,) * j, reverse=True))
                eng = H(R, X, z)
                v1 = mine.claim6(b, m, j, z)
                v2 = theirs.claim(m, b, j, z)
                if eng != v1 or eng != v2:
                    BAD4 += 1
                    if BAD4 <= 15:
                        print(f"ENG m={m} b={b} j={j} z={z}: eng={eng} mine={v1} theirs={v2}")
print(f"engine triple: cells={TOT4} BAD={BAD4}")

# (5) all-ones rows vs engine (A8 slice, both classifiers).
BAD5 = 0; TOT5 = 0
for k in range(2, 20):
    for z in range(0, 20):
        R = 2 * k + z - 8
        if R < 0:
            continue
        TOT5 += 1
        eng = H(R, (k,), z) if k == 1 else H(R, tuple([1] * k), z)
        v1 = mine.claimA8(k, z)
        v2 = theirs.claim(1, 1, k - 2, z)
        if eng != v1 or eng != v2:
            BAD5 += 1
            if BAD5 <= 10:
                print(f"A8ENG k={k} z={z}: eng={eng} mine={v1} theirs={v2}")
print(f"A8 engine triple: cells={TOT5} BAD={BAD5}")

total_bad = BAD + BAD2 + BAD3 + BAD4 + BAD5
print("X2 ALL PASS" if total_bad == 0 else f"X2 FAILED ({total_bad})")
