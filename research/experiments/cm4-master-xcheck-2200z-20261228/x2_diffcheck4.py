#!/usr/bin/env python3
"""x2_diffcheck4.py - independent engine ground-truth check of the K3699
c=j-4 MASTER THEOREM claim (lane 2200z, NOT the author).

The K3699 program (prove_cm4.py) has NO engine-model section: child_opts
was never sampled against the raw engine inside the master kit (unlike the
cm5/cm6 master programs), and the K3696 classifier was engine-verified only
in the earlier exploration kit. This diffcheck compares the K3699 claim
(classify) DIRECTLY against the raw engine H (byte-exact engine.py, sha256
952fcdae...) on a broad fresh grid plus deep spots, which simultaneously
validates the child model and the claim against ground truth.
"""
import sys
sys.setrecursionlimit(1000000)
import importlib.util

spec = importlib.util.spec_from_file_location("theirs", "their-verbatim/prove_cm4.py")
theirs = importlib.util.module_from_spec(spec)
sys.modules["theirs"] = theirs
spec.loader.exec_module(theirs)

from engine import H

def Rof(b, m, j, z):
    return m + b + 2 * j + z - 4

BAD = 0; TOT = 0

def chk(b, m, j, z):
    global BAD, TOT
    R = Rof(b, m, j, z)
    if R < 0 or m < b or m < 2:
        return
    TOT += 1
    X = tuple(sorted((m, b) + (1,) * j, reverse=True))
    eng = H(R, X, z)
    cl = theirs.classify(b, m, j, z)
    if eng != cl:
        BAD += 1
        if BAD <= 20:
            print(f"ENG-BAD b={b} m={m} j={j} z={z}: engine={eng} claim={cl}")

# (1) broad grid: b<=8, m<=30, j<=14, z<=26
for b in range(1, 9):
    for m in range(max(b, 2), 31):
        for j in range(0, 15):
            for z in range(0, 27):
                chk(b, m, j, z)
print(f"broad grid: cells={TOT} BAD={BAD}")

# (2) A6 all-ones slice rows vs engine (k = j+2, R = k+k+z-6... A6: c=k-6,
#     X = 1^k, R = 2k+z-6? kit header says A6 all-ones c=k-6; the engine
#     resource for X=1^k with z is R = 2k+z-6 per the slice convention)
t2 = 0; b2 = 0
for k in range(2, 22):
    for z in range(0, 24):
        R = 2 * k + z - 6
        if R < 0:
            continue
        t2 += 1
        eng = H(R, tuple([1] * k), z)
        cl = theirs.claimA6(k, z)
        if eng != cl:
            b2 += 1
            if b2 <= 10: print(f"A6-BAD k={k} z={z}: eng={eng} claim={cl}")
print(f"A6 slice: cells={t2} BAD={b2}")

# (3) S5 single-token slice vs engine (c=-5: R = m+z-5)
t3 = 0; b3 = 0
for m in range(0, 26):
    for z in range(0, 26):
        R = m + z - 5
        if R < 0:
            continue
        t3 += 1
        eng = H(R, (m,), z) if m >= 1 else H(R, (), z)
        cl = theirs.claimS5(m, z)
        if eng != cl:
            b3 += 1
            if b3 <= 10: print(f"S5-BAD m={m} z={z}: eng={eng} claim={cl}")
print(f"S5 slice: cells={t3} BAD={b3}")

# (4) deep spots: large law (FIT tails), deep dead (law<=-7), core deep j,
#     large z tails - beyond the author's verified bands
spots = []
# deep-FIT: large law rows, j in {0..3} and j>=4 regimes
for j in [0, 1, 3, 5, 9, 15]:
    for law in [15, 25, 40, 60, 90]:
        for b in [1, 2, 4]:
            d = law + (1 + 2 * (j // 2) if j <= 3 else 2 * j - 3)
            m = d + b
            for z in range(0, min(law + 12, 40)):
                spots.append((b, m, j, z))
# deep dead: j>=4, law <= -7
for j in [4, 7, 12, 20]:
    for law in [-7, -12, -25, -40]:
        for b in [1, 2, 5]:
            d = law + 2 * j - 3
            m = d + b
            if m < max(b, 2):
                continue
            for z in range(0, 14):
                spots.append((b, m, j, z))
# core deep j
for (b, m) in [(1, 2), (1, 3), (2, 2), (2, 3), (3, 3)]:
    for j in [45, 60, 80]:
        for z in range(0, 16):
            spots.append((b, m, j, z))
# large z tails (past all structural positions)
for (b, m, j) in [(1, 10, 0), (2, 12, 2), (1, 8, 5), (3, 15, 4), (2, 9, 1), (1, 6, 0)]:
    for z in range(26, 70):
        spots.append((b, m, j, z))
t4 = 0; b4 = 0
for (b, m, j, z) in spots:
    R = Rof(b, m, j, z)
    if R < 0 or m < b or m < 2:
        continue
    t4 += 1
    X = tuple(sorted((m, b) + (1,) * j, reverse=True))
    eng = H(R, X, z)
    cl = theirs.classify(b, m, j, z)
    if eng != cl:
        b4 += 1
        if b4 <= 15: print(f"SPOT-BAD b={b} m={m} j={j} z={z}: eng={eng} claim={cl}")
print(f"deep spots: cells={t4} BAD={b4}")

total_bad = BAD + b2 + b3 + b4
print("X4 ALL PASS" if total_bad == 0 else f"X4 FAILED ({total_bad})")
