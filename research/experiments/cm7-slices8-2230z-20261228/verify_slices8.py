#!/usr/bin/env python3
"""verify_slices8.py - independent deep verification of the S9/A10 claims
(prove_slices8.py proved them via closure grid m,k<=300 z<=700 + uniform
algebras; this script checks the REAL ENGINE against the claim formulas
far outside that grid, plus the base-row tail identity instances for the
K3712 slices S8/A9 whose write-up lacked the explicit tail-uniformity
lemma - same trivial arithmetic, verified here empirically at deep z).

ENGINE DEPTH CAP (operational discovery): the pinned engine's H is
lru_cached; CPython 3.12 counts each lru_cache call against the fixed
C-recursion budget, so H cannot compute cells with R >~ 3300 directly
(RecursionError "maximum recursion depth exceeded" regardless of
sys.setrecursionlimit; measured break at depth ~3333). Deep checks here
are therefore bounded to R <= ~1500, which is still 1.5x beyond the
closure grid's max R (~991). The uniform algebras of prove_slices8.py
carry the proof beyond any finite grid; the engine checks validate the
child model, which is depth-independent.

Checks:
  V1 structured block: S9 m=1..60 x z=0..400, A10 k=0..60 x z=0..400
     (engine vs claim; beyond prove_slices8's cross_engine z<=70).
  V2 randomized: 2000 cells with R<=1200 (m,k<=1200, z<=1200).
  V3 sandwich spots: S9 m in {300,500,700,800} x dz in {-2,-1,0,1,2,50}
     around z=m; thin deep rows m in {2,3,5,9,10,11} x z in {800,1200};
     A10 k in {300,500,800} x z in {0,1,5,50,500,1200} and thin deep
     rows k in {2,5,8,9,10,11} x z in {800,1200}.
  V4 K3712 base-tail instances: S8 rows m=1..8 and A9 rows k=1..4 at
     z in {701, 2000}: engine vs the K3712 claims (formulas duplicated
     verbatim from prove_slices7.py) - the tail regime where the K3712
     closure grid stopped at z<=700. (z=10^6 is beyond the engine depth
     cap; that regime is closed by the piecewise-constant arithmetic of
     base_tail_uniformity in prove_slices8.py, not by engine spots.)
"""
import sys
sys.setrecursionlimit(1000000)
import random
from engine import H
from prove_slices8 import claimS9, claimA10


def claimS8(m, z):
    if m == 0:
        return 0
    if m <= 8:
        if z <= 8:
            return 2 if (z - m) % 2 else 0
        return m % 2
    return m % 2


def claimA9(k, z):
    if k == 0:
        return 0
    if k == 1:
        if z == 7:
            return 0
        if z == 8:
            return 2
        return 1
    if k == 2:
        return 2 if z == 6 else 0
    if k == 3:
        if z in (4, 6):
            return 2
        if z in (3, 5):
            return 0
        return 1
    if k == 4:
        return 2 if z in (2, 4) else 0
    return k % 2


def main():
    random.seed(20261228)
    BAD = 0
    TOT = 0

    # V1 structured block
    for m in range(1, 61):
        for z in range(0, 401):
            R = m + z - 9
            if R < 0:
                continue
            TOT += 1
            if H(R, (m,), z) != claimS9(m, z):
                BAD += 1
                print(f"V1-S9 m={m} z={z}")
    for k in range(0, 61):
        for z in range(0, 401):
            R = 2 * k + z - 10
            if R < 0:
                continue
            TOT += 1
            if H(R, tuple([1] * k), z) != claimA10(k, z):
                BAD += 1
                print(f"V1-A10 k={k} z={z}")
    print(f"V1 structured (S9 m<=60 z<=400, A10 k<=60 z<=400): cells={TOT} BAD={BAD}")

    # V2 randomized deep (R<=1200 to bound both depth and ancestor memory)
    T2 = 0
    B2 = 0
    while T2 < 2000:
        if random.random() < 0.5:
            m = random.randint(1, 1200)
            z = random.randint(0, 1200)
            R = m + z - 9
            if R < 0 or R > 1200:
                continue
            T2 += 1
            if H(R, (m,), z) != claimS9(m, z):
                B2 += 1
                print(f"V2-S9 m={m} z={z}")
        else:
            k = random.randint(0, 600)
            z = random.randint(0, 1200)
            R = 2 * k + z - 10
            if R < 0 or R > 1200:
                continue
            T2 += 1
            if H(R, tuple([1] * k), z) != claimA10(k, z):
                B2 += 1
                print(f"V2-A10 k={k} z={z}")
    TOT += T2
    BAD += B2
    print(f"V2 randomized (R<=1200): cells={T2} BAD={B2}")

    # V3 sandwich / deep spots
    T3 = 0
    B3 = 0
    for m in [300, 500, 700, 800]:
        for dz in [-2, -1, 0, 1, 2, 50]:
            z = m + dz
            R = m + z - 9
            if z < 0 or R < 0:
                continue
            T3 += 1
            if H(R, (m,), z) != claimS9(m, z):
                B3 += 1
                print(f"V3-S9 m={m} z={z}")
    for m in [2, 3, 5, 9, 10, 11]:
        for z in [800, 1200]:
            R = m + z - 9
            T3 += 1
            if H(R, (m,), z) != claimS9(m, z):
                B3 += 1
                print(f"V3-S9-thin m={m} z={z}")
    for k in [300, 500, 800]:
        for z in [0, 1, 5, 50, 500, 1200]:
            R = 2 * k + z - 10
            if R < 0:
                continue
            T3 += 1
            if H(R, tuple([1] * k), z) != claimA10(k, z):
                B3 += 1
                print(f"V3-A10 k={k} z={z}")
    for k in [2, 5, 8, 9, 10, 11]:
        for z in [800, 1200]:
            R = 2 * k + z - 10
            if R < 0:
                continue
            T3 += 1
            if H(R, tuple([1] * k), z) != claimA10(k, z):
                B3 += 1
                print(f"V3-A10-thin k={k} z={z}")
    TOT += T3
    BAD += B3
    print(f"V3 sandwich/deep spots: cells={T3} BAD={B3}")

    # V4 K3712 base-tail instances (S8 m<=8, A9 k<=4, engine at deep z)
    T4 = 0
    B4 = 0
    for z in [701, 2000]:
        for m in range(1, 9):
            R = m + z - 8
            T4 += 1
            if H(R, (m,), z) != claimS8(m, z):
                B4 += 1
                print(f"V4-S8 m={m} z={z}")
        for k in range(1, 5):
            R = 2 * k + z - 9
            T4 += 1
            if H(R, tuple([1] * k), z) != claimA9(k, z):
                B4 += 1
                print(f"V4-A9 k={k} z={z}")
    TOT += T4
    BAD += B4
    print(f"V4 K3712 base-tail instances (S8 m=1..8, A9 k=1..4, z=701/2000): cells={T4} BAD={B4}")

    print(f"TOTAL: cells={TOT} BAD={BAD}")
    print("ALL PASS" if BAD == 0 else "FAILED")
    return BAD


if __name__ == "__main__":
    sys.exit(0 if main() == 0 else 1)
