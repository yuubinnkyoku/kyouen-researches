#!/usr/bin/env python3
"""verify_tower_count.py - for j=17,18,19 (no published map): count the
engine's exception rows vs the PURE GENERIC clauses (law overrides
disabled) within the window n<=22, -4<=w<=2j+14, y<=60, and compare with
the K3754 quasipolynomial count(j) and the per-clause law predictions.
tower_pred == engine is BAD=0 in the same window (verify_tower_engine.py),
so engine-vs-generic counts are well-defined here."""
import math
from engine import H
from tower import zrow, orow, fam_k
import sys
sys.path.insert(0, "/home/user/work/kyouen/w16")


def generic_only(w, n, y, j):
    """tower_pred with the K3749 law overrides disabled."""
    R = y + w
    if R < 0:
        return None
    c = 1 if n % 2 == j % 2 else 0
    B = n + j + 1 + c
    if w <= 0 or (2 <= w <= 4) or (6 <= w <= 2 * j + 3 and w % 4 != 1):
        return 2 * (R % 2) if R < B else c
    if w % 4 == 1 and w <= 2 * j + 3:
        if n % 2 == j % 2:
            return 1
        k = n + j + 1 - 4 * ((w - 1) // 4)
        return orow(k, y)
    zw = (j + 1) % 2
    stairs = (j + 1) // 2
    pk = n - 2 * math.ceil((j + 1) / 2)
    pend = n + 2 * (j // 2) + 1
    if w >= 2 * j + 4 and w % 2 == (zw if n % 2 == j % 2 else 1 - zw):
        if w <= pend:
            return (zrow if n % 2 == j % 2 else orow)(pk, y)
        for s in range(stairs):
            if w == pend + 2 + 2 * s:
                return (zrow if n % 2 == j % 2 else orow)(pk - 2 - 2 * s, y)
    return c


def classify(n, w, j):
    c = 1 if n % 2 == j % 2 else 0
    B = n + j + 1 + c
    if n % 4 == 3 and w == 2 * n - 1 and w < B:
        return "SATB"
    if j % 2 == 1 and n <= j + 1 and n % 4 == (-j - 1) % 4 and w == n + j + 2:
        return "STEP0"
    if w % 4 == (n + 2 * (j % 2)) % 4 and 2 * n + (1 - j % 2) <= w <= 2 * j + 3:
        k = fam_k(n, w, j)
        if k is not None:
            return "FAM"
    if w % 4 == (n + 2 * (1 - j % 2)) % 4 and w >= 2 * n + (j % 2):
        return "CROW"
    return "?"


# K3754 quasipolynomial (from exc_count.py, engine-free)
def count_quasi(j):
    r = j % 4
    if r == 0:
        return j * (3 * j + 8) // 8
    if r == 1:
        return (11 * j * j + 38 * j + 79) // 32
    if r == 2:
        return (3 * j * j + 10 * j + 16) // 8
    return (11 * j * j + 34 * j + 55) // 32


for j in [17, 18, 19]:
    whi = 2 * j + 14
    exc = {}
    for n in range(1, 23):
        for w in range(-4, whi + 1):
            for y in range(0, 61):
                R = y + w
                if R < 0:
                    continue
                if H(R, (n,) + (1,) * (j + 1), y) != generic_only(w, n, y, j):
                    exc[(n, w)] = classify(n, w, j)
                    break
        H.cache_clear()
    from collections import Counter
    cnt = Counter(exc.values())
    total = len(exc)
    q = count_quasi(j)
    print(f"j={j}: engine exception rows in window = {total} "
          f"(by clause: {dict(cnt)}); K3754 quasipolynomial count({j}) = {q}; "
          f"{'MATCH' if total == q else 'MISMATCH'}", flush=True)
    unknown = [(n, w) for (n, w), t in exc.items() if t == "?"]
    if unknown:
        print("   UNCLASSIFIED:", unknown[:10])
