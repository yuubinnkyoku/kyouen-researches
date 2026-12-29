#!/usr/bin/env python3
"""naive_engine.py - independent re-implementation of the game recursion
(explicit dict memo, list-based move enumeration), for differential-testing
the pinned engine blob (447f639d) itself.

Differential sample:
  - 4000 random family states (m<=12, b<=m, j<=6, z<=20, R offset 0..6)
  - all-ones slice states (k<=9, z<=17, R offset 0..4)
  - single-token slice states (m<=11, z<=17, R offset 0..4)
"""
import sys
sys.setrecursionlimit(1000000)
memo = {}


def H2(R, X, z):
    if R == 0:
        return 0
    key = (R, X, z)
    if key in memo:
        return memo[key]
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            lst = list(X)
            lst[i] = x - 1
            Y = tuple(sorted(lst, reverse=True))
            opts.add(H2(R - 1, Y, z))
        else:
            lst = list(X)
            del lst[i]
            Y = tuple(sorted(lst, reverse=True))
            opts.add(H2(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H2(R - 1, X, z - 1))
    g = 0
    while g in opts:
        g += 1
    memo[key] = g
    return g


if __name__ == "__main__":
    from engine import H
    import random
    random.seed(20261229)
    BAD = 0
    TOT = 0
    for trial in range(4000):
        m = random.randint(2, 12)
        b = random.randint(1, m)
        j = random.randint(0, 6)
        z = random.randint(0, 20)
        R = m + b + 2 * j + z - 3 + random.randint(0, 6)
        if R < 0:
            continue
        X = tuple(sorted((m, b) + (1,) * j, reverse=True))
        a = H(R, X, z)
        c = H2(R, X, z)
        TOT += 1
        if a != c:
            BAD += 1
            if BAD <= 10:
                print(f"DIFF R={R} X={X} z={z}: pinned={a} naive={c}")
    for k in range(0, 10):
        for z in range(0, 18):
            R = 2 * k + z - 5 + random.randint(0, 4)
            if R < 0:
                continue
            X = tuple([1] * k)
            TOT += 1
            if H(R, X, z) != H2(R, X, z):
                BAD += 1
                print(f"DIFF-A R={R} k={k} z={z}")
    for m in range(1, 12):
        for z in range(0, 18):
            R = m + z - 4 + random.randint(0, 4)
            if R < 0:
                continue
            TOT += 1
            if H(R, (m,), z) != H2(R, (m,), z):
                BAD += 1
                print(f"DIFF-S R={R} m={m} z={z}")
    print(f"engine differential: states={TOT} BAD={BAD}")
    print("ALL PASS" if BAD == 0 else "FAILED")
