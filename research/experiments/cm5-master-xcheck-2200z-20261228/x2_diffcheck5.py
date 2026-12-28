#!/usr/bin/env python3
"""x2_diffcheck5.py - independent engine ground-truth check of the K3704
c=j-5 MASTER THEOREM claim (lane 2200z, NOT the author).

The author's kit checked child_opts vs the raw engine on 3,422 sampled
cells (check_engine_model) and claim vs the K3697 verifier classifier on
392,024 cells (diffcheck5). This diffcheck compares the K3704 claim
DIRECTLY against the raw engine H (byte-exact engine.py, sha256
952fcdae...) on a broad fresh grid plus deep spots, including cells
outside every grid the author's program sampled.
"""
import sys
sys.setrecursionlimit(1000000)
import importlib.util

spec = importlib.util.spec_from_file_location("theirs", "their-verbatim/prove_cm5.py")
theirs = importlib.util.module_from_spec(spec)
sys.modules["theirs"] = theirs
spec.loader.exec_module(theirs)

from engine import H

def Rof(m, b, j, z):
    return m + b + 2 * j + z - 5

BAD = 0; TOT = 0

def chk(m, b, j, z):
    global BAD, TOT
    R = Rof(m, b, j, z)
    if R < 0 or m < b or m < 2:
        return
    TOT += 1
    X = tuple(sorted((m, b) + (1,) * j, reverse=True))
    eng = H(R, X, z)
    cl = theirs.claim(m, b, j, z)
    if eng != cl:
        BAD += 1
        if BAD <= 20:
            print(f"ENG-BAD m={m} b={b} j={j} z={z}: engine={eng} claim={cl}")

# (1) broad grid: b<=8, m<=30, j<=14, z<=26
for b in range(1, 9):
    for m in range(max(b, 2), 31):
        for j in range(0, 15):
            for z in range(0, 27):
                chk(m, b, j, z)
print(f"broad grid: cells={TOT} BAD={BAD}")

# (2) A7 all-ones slice rows vs engine (k = j+2, R = 2k+z-7)
t2 = 0; b2 = 0
for k in range(2, 22):
    for z in range(0, 24):
        R = 2 * k + z - 7
        if R < 0:
            continue
        t2 += 1
        eng = H(R, tuple([1] * k), z)
        cl = theirs.claimA7(k, z)
        if eng != cl:
            b2 += 1
            if b2 <= 10: print(f"A7-BAD k={k} z={z}: eng={eng} claim={cl}")
print(f"A7 slice: cells={t2} BAD={b2}")

# (3) S6 single-token slice vs engine (R = m+z-6)
t3 = 0; b3 = 0
for m in range(0, 26):
    for z in range(0, 26):
        R = m + z - 6
        if R < 0:
            continue
        t3 += 1
        eng = H(R, (m,), z) if m >= 1 else H(R, (), z)
        cl = theirs.claimS6(m, z)
        if eng != cl:
            b3 += 1
            if b3 <= 10: print(f"S6-BAD m={m} z={z}: eng={eng} claim={cl}")
print(f"S6 slice: cells={t3} BAD={b3}")

# (4) deep spots: large d (dead), large b (band), large j (plateau),
#     large z (tails) - beyond the author's sampled zones
spots = []
for d in [13, 17, 25, 33]:
    for b in [1, 3, 9, 16]:
        for j in [0, 2, 5, 9, 17, 31]:
            for z in range(0, 14):
                spots.append((b + d, b, j, z))
for d in range(0, 7):
    for b in [12, 22, 35]:
        for j in [0, 4, 6, 13, 27]:
            for z in range(0, 14):
                spots.append((b + d, b, j, z))
for (m, b) in [(10, 4), (7, 1), (5, 5), (9, 3), (2, 1), (12, 5), (13, 6), (8, 1)]:
    for j in [5, 23, 47, 71]:
        for z in range(0, 14):
            spots.append((m, b, j, z))
for (m, b) in [(10, 4), (7, 1), (5, 5), (20, 14), (13, 6), (2, 1)]:
    for j in [0, 3, 5, 12]:
        for z in range(11, 70):
            spots.append((m, b, j, z))
t4 = 0; b4 = 0
for (m, b, j, z) in spots:
    R = Rof(m, b, j, z)
    if R < 0 or m < b or m < 2:
        continue
    t4 += 1
    X = tuple(sorted((m, b) + (1,) * j, reverse=True))
    eng = H(R, X, z)
    cl = theirs.claim(m, b, j, z)
    if eng != cl:
        b4 += 1
        if b4 <= 15: print(f"SPOT-BAD m={m} b={b} j={j} z={z}: eng={eng} claim={cl}")
print(f"deep spots: cells={t4} BAD={b4}")

total_bad = BAD + b2 + b3 + b4
print("X5 ALL PASS" if total_bad == 0 else f"X5 FAILED ({total_bad})")
