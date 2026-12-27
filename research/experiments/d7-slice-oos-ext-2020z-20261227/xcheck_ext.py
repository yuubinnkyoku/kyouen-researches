#!/usr/bin/env python3
"""Independent cross-check for the D7-SLICE OOS-EXTENSION kit (this work, 1956z).

Separate code path from verify_ext.js:
- H is re-implemented directly from the game definition (raw recursion + global
  cache; empty X falls out of the move loop, C still applies).
- The v7 D7 claim is re-implemented from the law statement in report.md, not
  copied from claims_d7.js.
Batteries:
  X1: v7 claim vs Python H, census s=1..12, k=1..12 (all families).
  X2: v7 claim vs Python H, all 160 probe families (s=25..42 band), k=1..20.
      (k<=20 covers every deviation window in the law: max bound is
      B([m]) = m-8 <= 19; JS verify_ext.js additionally covers k<=40.)
  X3: FALSIFICATION audit: the published 1937z [3^j,2^2] rule (j>=5:
      k~sigma, k<=j-4 -> flip) must DISAGREE with the engine at j=7..10,
      and the v7 mR-formula must agree (positive+negative test).
  X4: unified signature law audit: for mR/mY=8..11 families, the bound
      B = m-3-(m~sigma?0:1) and the k=B -> 2 exception (m~sigma) are
      checked directly against the engine.
  X5: exception spot audit: every encoded v7 exception is a real engine
      deviation with the claimed value.
Deterministic; prints a summary; exit 0 iff all checks pass.
"""
import sys
from functools import lru_cache

sys.setrecursionlimit(1000000)


@lru_cache(maxsize=None)
def _g(R, X, z):
    # X: tuple, descending. Moves: A (x>=2 -> x-1), B (1 -> remove, z+1),
    # C (z>=1 -> z-1, xor 1). Raw recursion; empty X falls out of the loop.
    if R == 0:
        return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True))
            opts.add(_g(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i + 1:], reverse=True))
            opts.add(_g(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ _g(R - 1, X, z - 1))
    m = 0
    while m in opts:
        m += 1
    return m


def H(R, X, z):
    return _g(R, tuple(sorted(X, reverse=True)), z)


def parts(n, cap=None):
    if n == 0:
        yield ()
        return
    hi = n if cap is None else min(n, cap)
    for x in range(hi, 0, -1):
        for p in parts(n - x, x):
            yield (x,) + p


def sp(a, b):
    """same parity"""
    return (a - b) % 2 == 0


# ---- v7 D7 claim, re-implemented from the report statement ----
def d7claim(s, X, k):
    base = s % 2
    flip = 1 - base
    if s <= 5:
        return base
    r = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    n2 = sum(1 for y in Y if y == 2)
    R = tuple(y for y in Y if y >= 3)
    mY = Y[-1] if Y else 0
    mR = R[-1] if R else 0
    ks = '[' + ','.join(map(str, X)) + ']'

    # all-ones
    if r == len(X):
        if s == 6:
            return 1 if k == 2 else base
        if s == 7:
            return 0 if k == 4 else base
        if s % 2 == 0:
            return 1 if k in (2, 6) else base
        return 0 if k == 4 else (2 if k == 8 else base)

    # [2^j,1^r] unified, j>=2
    if len(R) == 0 and n2 >= 2:
        j = n2
        k0 = 3 * j + 2 * r - 10
        if k0 >= 1 and k == k0:
            if j + r <= 6:
                return flip
            if j + r == 7:
                return 2
        if j == 2 and r >= 5 and r % 2 == 1 and k == 2:
            return 2
        return base

    # r = 0
    if r == 0:
        if len(Y) == 1:  # [m]
            m = Y[0]
            if m <= 8:
                return base
            return flip if (sp(k, s) and k <= m - 8) else base
        if n2 == 0:
            if R and all(x == 3 for x in R):  # [3^j]
                j = len(R)
                if j == 3 and s == 9:
                    return flip if k == 2 else base
                if j == 4 and s == 12:
                    return flip if k in (4, 6) else base
                if j == 5 and s == 15:
                    return 2 if k == 10 else base
                if j % 2 == 0 and j >= 8:
                    return flip if k == 4 else base
                return base
            mu = mY
            if mu >= 5:
                B = mu - 4 if sp(mu, s) else mu - 5
                return flip if (sp(k, s) and k <= B) else base
            if mu == 4:
                if ks == '[4,4,4]' and s == 12:
                    return 2 if k in (3, 5) else base
                return base
            # mu == 3
            if len(R) == 2:  # [m,3]
                m = R[0]
                return 2 if (not sp(k, s) and k <= m - 4) else base
            above = tuple(x for x in R if x > 3)
            b = above[-1] if above else 3
            t = len(R) - len(above)
            if t == 1:
                if ks == '[4,4,3]' and s == 11:
                    return 2 if (not sp(k, s) and k <= 4) else base
                B = b - 3 if sp(b, s) else b - 4
                return 2 if (not sp(k, s) and k <= B) else base
            if t % 2 == 0 and len(above) == 1 and above[0] == 4:
                B = 3 if t == 2 else 1
                return 2 if (not sp(k, s) and k <= B) else base
            return base
        # n2 >= 1
        if len(R) == 1:  # [m,2^j]
            m, j = R[0], n2
            if j == 1:
                return flip if (not sp(k, s) and k <= m - 5) else base
            if j == 2:
                if ks == '[4,2,2]' and s == 8:
                    return 2 if k == 1 else base
                return flip if (sp(k, s) and k <= m - 6) else base
            if m == 3:
                if j == 3:
                    return flip if k in (1, 3) else base
                if j == 4:
                    return flip if k == 1 else (2 if k == 6 else base)
                return flip if k == 1 else base
            if m % 2 == 1 and m >= 7:
                return flip if k == 1 else base
            return base
        if len(R) == 2:  # [a,b,2^j]
            a, b, j = R[0], R[1], n2
            if j == 1:
                if b == 3:
                    if ks == '[3,3,2]' and s == 8:
                        return flip if k == 1 else base
                    if ks == '[4,3,2]' and s == 9:
                        return 2 if k == 2 else base
                    return base
                B1 = b - 4 - (1 if sp(b, s) else 0)
                B2 = b - 4 + (1 if sp(b, s) else 0)
                if ks == '[4,4,2]' and s == 10:
                    B2 = 3
                if not sp(k, s):
                    if k <= B1:
                        return flip
                    if k <= B2:
                        return 2
                return base
            if j == 2:
                if ks == '[3,3,2,2]' and s == 10:
                    return flip if k in (2, 4) else base
                B = min(b - 1 - (1 if sp(b, s) else 0), a + b - 8)
                return flip if (sp(k, s) and k <= B) else base
            if ks == '[3,3,2,2,2]' and s == 12:
                return 2 if k == 7 else base
            if a == 3 and b == 3:
                return base
            if s % 2 == 1 and a + b >= 8:
                return flip if k == 1 else base
            return base
        # |R| >= 3
        j = n2
        if j == 1:
            if mR == 3:
                if ks == '[3,3,3,2]' and s == 11:
                    return flip if k in (3, 5) else base
                if ks == '[3,3,3,3,2]' and s == 14:
                    return 2 if k == 9 else base
                if all(x == 3 for x in R) and len(R) >= 7 and len(R) % 2 == 1:
                    return flip if k == 3 else base
                return base
            B = mR - 3 - (0 if sp(mR, s) else 1)
            if not sp(k, s) and k <= B:
                return 2 if (sp(mR, s) and k == B) else flip
            return base
        if j == 2:
            if ks == '[3,3,3,2,2]' and s == 13:
                return 2 if k == 8 else base
            if ks == '[3,3,3,3,2,2]' and s == 16:
                return base
            B = min(mR - 1 - (1 if sp(mR, s) else 0), s - 13)
            return flip if (sp(k, s) and k <= B) else base
        if s % 2 == 1 and (R[0] >= 4 or (all(x == 3 for x in R) and len(R) >= 5)):
            return flip if k == 1 else base
        return base

    # r = 1
    if r == 1:
        if len(Y) == 1:  # [m,1]
            m = Y[0]
            if m <= 6:
                return base
            return flip if (not sp(k, s) and k <= m - 6) else base
        if n2 == 0:
            if len(R) == 2:  # [a,b,1]
                b = R[1]
                if b == 3:
                    if ks == '[4,3,1]' and s == 8:
                        return 2 if k == 1 else base
                    return base
                if ks == '[4,4,1]' and s == 9:
                    return 2 if k == 2 else base
                B1 = b - 4 - (1 if sp(b, s) else 0)
                B2 = b - 4 + (1 if sp(b, s) else 0)
                if not sp(k, s):
                    if k <= B1:
                        return flip
                    if k <= B2:
                        return 2
                return base
            if mY == 3:
                if all(x == 3 for x in R):  # [3^j,1]
                    j = len(R)
                    if j == 3 and s == 10:
                        return flip if k in (2, 4) else base
                    if j == 4 and s == 13:
                        return 2 if k == 8 else base
                    if j >= 5 and j % 2 == 1:
                        return flip if k == 2 else base
                    return base
                return base
            B = mY - 3 - (0 if sp(mY, s) else 1)
            if not sp(k, s) and k <= B:
                return 2 if (sp(mY, s) and k == B) else flip
            return base
        if len(R) == 1:  # [m,2^j,1]
            m, j = R[0], n2
            if j == 1:
                return flip if (sp(k, s) and k <= m - 5) else base
            if ks == '[3,2,2,1]' and s == 8:
                return flip if k == 2 else base
            if ks == '[3,2,2,2,1]' and s == 10:
                return 2 if k == 5 else base
            return base
        if len(R) == 2:  # [a,b,2^j,1]
            b, j = R[1], n2
            if j == 1:
                if ks == '[3,3,2,1]' and s == 9:
                    return flip if (sp(k, s) and k <= 3) else base
                B = b - 2 - (0 if sp(b, s) else 1)
                return flip if (sp(k, s) and k <= B) else base
            if ks == '[3,3,2,2,1]' and s == 11:
                return 2 if k == 6 else base
            return base
        if n2 >= 2:
            return base
        if ks == '[3,3,3,2,1]' and s == 12:
            return 2 if k == 7 else base
        if mR == 3:
            return flip if (s % 2 == 1 and k == 1) else base
        k0 = 1 if s % 2 == 1 else 2
        f = s - 16 if s % 2 == 1 else s - 18
        B = max(k0, min(mR - 2, f))
        return flip if (sp(k, s) and k <= B) else base

    # r = 2
    if r == 2:
        if len(Y) == 1:  # [m,1,1]
            m = Y[0]
            if m <= 4:
                return base
            return flip if (sp(k, s) and k <= m - 4) else base
        if n2 == 0:
            if len(R) == 2:  # [a,b,1,1]
                b = R[1]
                if ks == '[3,3,1,1]' and s == 8:
                    return flip if (sp(k, s) and k <= 2) else base
                B = b - 2 - (0 if sp(b, s) else 1)
                return flip if (sp(k, s) and k <= B) else base
            if ks == '[3,3,3,1,1]' and s == 11:
                return flip if k == 1 else (2 if k == 6 else base)
            B = mY - 2 - (0 if sp(mY, s) else 1)
            return flip if (sp(k, s) and k <= B) else base
        if len(R) == 1:
            if ks == '[3,2,1,1]' and s == 7:
                return flip if k == 1 else base
            if ks == '[3,2,2,1,1]' and s == 9:
                return 2 if k == 4 else base
            return base
        if len(R) == 2:
            if ks == '[3,3,2,1,1]' and s == 10:
                return 2 if k == 5 else base
            return base
        return base

    # r >= 3
    if len(Y) == 1:  # [m,1^r]
        m = Y[0]
        if m == 2:
            if r == 3:
                return base
            if r == 4:
                return flip if k == 1 else base
            if r % 2 == 1:
                return flip if k == 3 else base
            return flip if k == 1 else (2 if k == 5 else base)
        if m == 3:
            if r == 3:
                return base
            return 2 if (r % 2 == 0 and k == 2) else base
        if r == 3:
            if m <= 4:
                return base
            return 2 if (not sp(k, s) and k <= m - 4) else base
        return base
    if r == 3:
        if n2 == 0:
            if ks == '[3,3,1,1,1]' and s == 9:
                return 2 if k == 4 else base
            B = mY - 2 + (1 if sp(mY, s) else 0)
            return 2 if (not sp(k, s) and k <= B) else base
        if len(R) == 1:  # [m,2^j,1,1,1]
            m, j = R[0], n2
            if m == 3:
                if j == 1:
                    return 2 if k == 3 else base
                return 2 if (s % 2 == 0 and k == 1) else base
            if j == 1:
                return 2 if (m % 2 == 1 and m >= 5 and k == 1) else base
            return 2 if (s % 2 == 0 and k == 1) else base
        return 2 if (s % 2 == 0 and k == 1) else base
    return base


# ---- probe families (same list as probes_ext.js) ----
def P3(j):
    return (3,) * j


PROBES = [
    (26, (8, 8, 8, 2)), (27, (9, 8, 8, 2)), (28, (10, 8, 8, 2)), (29, (9, 9, 9, 2)), (30, (10, 9, 9, 2)),
    (25, (8, 8, 8, 1)), (26, (9, 8, 8, 1)), (27, (10, 8, 8, 1)), (28, (9, 9, 9, 1)), (29, (10, 9, 9, 1)), (30, (11, 9, 9, 1)),
    (32, (10, 10, 10, 2)), (33, (11, 10, 10, 2)), (31, (10, 10, 10, 1)), (32, (11, 10, 10, 1)),
    (35, (11, 11, 11, 2)), (36, (12, 11, 11, 2)), (34, (11, 11, 11, 1)), (35, (12, 11, 11, 1)),
    (31, (11, 9, 9, 2)), (32, (12, 9, 9, 2)), (31, (12, 9, 9, 1)), (32, (13, 9, 9, 1)),
    (34, (12, 10, 10, 2)), (34, (13, 10, 10, 1)), (35, (13, 10, 10, 2)), (35, (14, 10, 10, 1)),
    (25, (10, 6, 6, 2, 1)), (25, (12, 5, 5, 2, 1)), (26, (11, 6, 6, 2, 1)), (26, (13, 5, 5, 2, 1)), (26, (9, 7, 7, 2, 1)),
    (27, (12, 6, 6, 2, 1)), (27, (14, 5, 5, 2, 1)), (27, (16, 4, 4, 2, 1)), (27, (10, 7, 7, 2, 1)),
    (28, (13, 6, 6, 2, 1)), (28, (15, 5, 5, 2, 1)), (28, (17, 4, 4, 2, 1)), (28, (11, 7, 7, 2, 1)),
    (29, (14, 6, 6, 2, 1)), (29, (16, 5, 5, 2, 1)), (29, (18, 4, 4, 2, 1)), (29, (12, 7, 7, 2, 1)),
    (30, (15, 6, 6, 2, 1)), (30, (17, 5, 5, 2, 1)), (30, (19, 4, 4, 2, 1)), (30, (13, 7, 7, 2, 1)),
    (25, (13, 4, 4, 2, 2)), (25, (11, 5, 5, 2, 2)), (25, (9, 6, 6, 2, 2)), (25, (7, 7, 7, 2, 2)),
    (26, (14, 4, 4, 2, 2)), (26, (12, 5, 5, 2, 2)), (26, (10, 6, 6, 2, 2)),
    (27, (15, 4, 4, 2, 2)), (27, (13, 5, 5, 2, 2)), (27, (11, 6, 6, 2, 2)), (27, (9, 7, 7, 2, 2)),
    (28, (16, 4, 4, 2, 2)), (28, (14, 5, 5, 2, 2)), (28, (12, 6, 6, 2, 2)), (28, (10, 7, 7, 2, 2)),
    (29, (17, 4, 4, 2, 2)), (29, (15, 5, 5, 2, 2)), (29, (13, 6, 6, 2, 2)), (29, (11, 7, 7, 2, 2)),
    (30, (18, 4, 4, 2, 2)), (30, (16, 5, 5, 2, 2)), (30, (14, 6, 6, 2, 2)), (30, (12, 7, 7, 2, 2)),
    (27, P3(9)), (30, P3(10)), (33, P3(11)), (36, P3(12)), (39, P3(13)), (42, P3(14)),
    (26, P3(8) + (2,)), (29, P3(9) + (2,)), (32, P3(10) + (2,)), (35, P3(11) + (2,)), (38, P3(12) + (2,)), (41, P3(13) + (2,)),
    (25, P3(8) + (1,)), (28, P3(9) + (1,)), (31, P3(10) + (1,)), (34, P3(11) + (1,)), (37, P3(12) + (1,)), (40, P3(13) + (1,)),
    (19, P3(5) + (2, 2)), (22, P3(6) + (2, 2)), (25, P3(7) + (2, 2)), (28, P3(8) + (2, 2)), (31, P3(9) + (2, 2)), (34, P3(10) + (2, 2)),
    (21, P3(5) + (2, 2, 2)), (27, P3(7) + (2, 2, 2)), (30, P3(8) + (2, 2, 2)),
    (23, P3(5) + (2, 2, 2, 2)), (26, P3(6) + (2, 2, 2, 2)), (29, P3(7) + (2, 2, 2, 2)), (28, P3(6) + (2, 2, 2, 2, 2)),
    (25, (4,) + P3(7)), (28, (4,) + P3(8)), (34, (4,) + P3(10)),
    (28, (18, 8, 2)), (28, (19, 8, 1)), (28, (18, 8, 1, 1)), (30, (18, 8,2, 2)), (28, (17, 8, 2, 1)),
    (25, (16, 7, 2)), (26, (17, 7, 2)), (25, (15, 7, 2, 1)), (26, (16, 7, 2, 1)), (26, (15, 7, 2, 2)), (27, (16, 7, 2, 2)),
    (25, (16, 7, 1, 1)), (31, (21, 7, 3)),
    (25, (5,) * 5), (28, (4,) * 7), (30, (6,) * 5), (28, (7,) * 4), (29, (7, 7, 7, 7, 1)), (30, (5,) * 6),
    (29, (23, 3, 3)), (25, (22, 3)),
    (25, (25,)), (26, (26,)), (27, (27,)), (25, (23, 2)), (27, (23, 2, 2)), (25, (23, 1, 1)), (26, (23, 2, 1)),
    (25, (22, 1, 1, 1)), (26, (23, 1, 1, 1)), (27, (24, 1, 1, 1)), (26, (8, 8, 8, 1, 1)), (29, (9, 9, 9, 1, 1)),
    (27, (8, 8, 8, 1, 1, 1)), (26, (21, 2, 2, 1)),
    (25, (1,) * 25), (26, (1,) * 26),
    (16, (2,) * 8), (18, (2,) * 9), (20, (2,) * 10),
    (15, (2,) * 7 + (1,)), (17, (2,) * 8 + (1,)), (19, (2,) * 9 + (1,)),
    (19, (2, 2) + (1,) * 15), (15, (2, 2, 2, 2) + (1,) * 7),
    (16, (2, 2, 2, 2, 2) + (1,) * 6), (17, (2, 2, 2, 2, 2, 2) + (1,) * 5), (15, (2, 2, 2) + (1,) * 9),
    (23, (4, 3) + (2,) * 8), (25, (4, 3) + (2,) * 9), (25, (13, 4) + (2,) * 4), (26, (14, 4) + (2,) * 4),
    (26, (13, 4, 4, 2, 2, 1)), (26, (15, 3, 3, 2, 2, 1)), (26, (21, 2, 2, 1)),
]


def main():
    bad = 0
    fails = []

    def check(tag, cond, msg):
        nonlocal bad
        if not cond:
            bad += 1
            fails.append(f'{tag}: {msg}')

    # X1: census s=1..12, k=1..12
    x1 = 0
    for s in range(1, 13):
        for X in parts(s):
            for k in range(1, 13):
                x1 += 1
                e = H(s + k, X, s - 7)
                c = d7claim(s, X, k)
                check('X1', e == c, f's={s} X={X} k={k} eng={e} clm={c}')

    # X2: probes k=1..20
    x2 = 0
    for s, X in PROBES:
        assert sum(X) == s, f'probe sum mismatch {s} {X}'
        for k in range(1, 21):
            x2 += 1
            e = H(s + k, X, s - 7)
            c = d7claim(s, X, k)
            check('X2', e == c, f's={s} X={X} k={k} eng={e} clm={c}')

    # X3: falsification of the published [3^j,2^2] j-4 rule at j=7..10.
    # Published rule (1937z v4.2): j>=5, k~sigma, k<=j-4 -> flip. We show the
    # engine does NOT flip there (rule falsified), and v7 agrees with engine.
    x3 = 0
    for j in (7, 8, 9, 10):
        s = 3 * j + 4
        X = P3(j) + (2, 2)
        # the published rule OVERPREDICTS: its last window point k=j-4 must be
        # base (engine does not flip there) -> rule falsified
        x3 += 1
        e = H(s + (j - 4), X, s - 7)
        check('X3', e == s % 2, f'j-4 rule not falsified at j={j} k={j-4}: eng={e}')
        # the true deviation is k=1 (sigma odd) / k=2 (sigma even) only
        kdev = 1 if s % 2 == 1 else 2
        x3 += 1
        e = H(s + kdev, X, s - 7)
        check('X3', e == 1 - s % 2, f'true deviation missing at j={j} k={kdev}: eng={e}')
        for k in range(1, 21):
            x3 += 1
            e = H(s + k, X, s - 7)
            c = d7claim(s, X, k)
            check('X3', e == c, f'v7 mismatch [3^{j},2,2] k={k} eng={e} clm={c}')
    # and the rule DOES hold at j=5,6 (in-sample), confirming the test sees it
    for j in (5, 6):
        s = 3 * j + 4
        X = P3(j) + (2, 2)
        k = j - 4
        if sp(k, s):
            x3 += 1
            e = H(s + k, X, s - 7)
            check('X3', e == 1 - s % 2, f'j-4 rule should flip at j={j} k={k}: eng={e}')

    # X4: unified signature law audit (mR/mY = 8..11)
    x4 = 0
    sig = [(26, (8, 8, 8, 2)), (29, (9, 9, 9, 2)), (32, (10, 10, 10, 2)), (35, (11, 11, 11, 2)),
           (25, (8, 8, 8, 1)), (28, (9, 9, 9, 1)), (31, (10, 10, 10, 1)), (34, (11, 11, 11, 1))]
    for s, X in sig:
        m = X[-1] if X[-1] >= 3 else X[0]
        B = m - 3 - (0 if sp(m, s) else 1)
        for k in range(1, B + 2):
            x4 += 1
            e = H(s + k, X, s - 7)
            c = d7claim(s, X, k)
            check('X4', e == c, f'sig s={s} X={X} k={k} eng={e} clm={c}')
        # window interior (k<B, k!~s) must be flip; at k=B: 2 iff m~sigma, else flip
        for k in range(1, B):
            if not sp(k, s):
                x4 += 1
                check('X4', H(s + k, X, s - 7) == 1 - s % 2, f'sig interior s={s} k={k} not flip')
        if sp(m, s):
            x4 += 1
            check('X4', H(s + B, X, s - 7) == 2, f'sig B s={s} not 2 (m~sigma case)')
        else:
            x4 += 1
            check('X4', H(s + B, X, s - 7) == 1 - s % 2, f'sig B s={s} not flip')

    # X5: exception spot audit (family, s, k, expected value)
    spots = [
        ((1,) * 6, 6, 2, 1), ((1,) * 7, 7, 4, 0), ((1,) * 9, 9, 8, 2),
        ((3, 3, 3), 9, 2, 0), ((3, 3, 3, 3), 12, 4, 1), ((3, 3, 3, 3), 12, 6, 1),
        ((3,) * 5, 15, 10, 2), ((3,) * 8, 24, 4, 1),
        ((4, 4, 4), 12, 3, 2), ((4, 4, 4), 12, 5, 2),
        ((4, 4, 3), 11, 2, 2),  # k=2: !sp(2,11), k<=4 -> 2
        ((4, 2, 2), 8, 1, 2), ((3, 3, 2), 8, 1, 1), ((4, 3, 2), 9, 2, 2),
        ((3, 3, 2, 2), 10, 2, 1), ((3, 3, 2, 2), 10, 4, 1),
        ((3, 3, 2, 2, 2), 12, 7, 2), ((4, 4, 2), 10, 3, 2),
        ((3, 3, 3, 2), 11, 3, 0), ((3, 3, 3, 2), 11, 5, 0), ((3, 3, 3, 3, 2), 14, 9, 2),
        ((3,) * 7 + (2,), 23, 3, 0),
        ((3, 3, 3, 2, 2), 13, 8, 2),
        ((4, 3, 1), 8, 1, 2), ((4, 4, 1), 9, 2, 2),
        ((3, 3, 3, 1), 10, 2, 1), ((3, 3, 3, 1), 10, 4, 1), ((3, 3, 3, 3, 1), 13, 8, 2),
        ((3,) * 5 + (1,), 16, 2, 1),
        ((3, 2, 2, 1), 8, 2, 1), ((3, 2, 2, 2, 1), 10, 5, 2),
        ((3, 3, 2, 1), 9, 1, 0), ((3, 3, 2, 2, 1), 11, 6, 2), ((3, 3, 3, 2, 1), 12, 7, 2),
        ((3, 3, 1, 1), 8, 2, 1), ((3, 3, 3, 1, 1), 11, 1, 0), ((3, 3, 3, 1, 1), 11, 6, 2),
        ((3, 2, 1, 1), 7, 1, 0), ((3, 2, 2, 1, 1), 9, 4, 2), ((3, 3, 2, 1, 1), 10, 5, 2),
        ((3, 3, 1, 1, 1), 9, 4, 2), ((3, 2, 1, 1, 1), 8, 3, 2),
        ((2,) + (1,) * 4, 6, 1, 1), ((2,) + (1,) * 5, 7, 3, 0),
        ((2,) + (1,) * 6, 8, 5, 2), ((3,) + (1,) * 4, 7, 2, 2),
        ((5, 1, 1, 1), 8, 1, 2),
        ((2, 2) + (1,) * 5, 9, 2, 2),
    ]
    x5 = 0
    for X, s, k, exp in spots:
        x5 += 1
        v = H(s + k, X, s - 7)
        check('X5', v == exp, f'X={X} k={k} got={v} exp={exp}')

    print(f"X1 census s1-12 k1-12 : {x1} checks")
    print(f"X2 probes k1-20       : {x2} checks")
    print(f"X3 falsification      : {x3} checks")
    print(f"X4 signature law      : {x4} checks")
    print(f"X5 exception spots    : {x5} checks")
    for f in fails[:40]:
        print('FAIL:', f)
    print(f'TOTAL bad={bad}')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
