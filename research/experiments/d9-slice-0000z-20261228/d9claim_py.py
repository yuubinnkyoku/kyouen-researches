#!/usr/bin/env python3
# Python port of the D9-SLICE LAW claim (claims_d9slice.js, this work) and the
# OFF0-D9 claim (claims_d9.js). Mechanical translation; equivalence with the JS
# is machine-verified over the full envelope (census s=1..18 k=1..30,
# OOS s=19..23 k=1..24, s=24 k=1..20, holdout s=25,26 k=1..8; 214,516 points,
# 0 mismatches) by the eqcheck run recorded in report.md.
# EXC exception table is loaded from d9slice_exc.json (dump of d9slice_exc.js).
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
try:
    with open(os.path.join(_HERE, 'd9slice_exc.json')) as f:
        EXC = json.load(f)
except FileNotFoundError:
    EXC = {}


def off0d9claim(s, X):
    # OFF0-D9: H(s; X; s-9), complete class laws (ported from claims_d9.js).
    base = s % 2
    r = sum(1 for x in X if x == 1)
    if r == len(X):
        return 1 if s >= 5 else base
    Y = [x for x in X if x != 1]
    if len(Y) == 1:
        m = Y[0]
        if r == 0:
            return 1 if m >= 10 else base
        if r == 1:
            return 0 if m >= 8 else base
        if r == 2:
            return 1 if m >= 6 else base
        if r == 3:
            return 1 if m == 2 else (2 if m == 4 else 0)
        if r == 4:
            return 1 if m >= 5 else 0
        if r == 5:
            return 0 if m == 3 else 1
        if r == 6:
            return 1 if m >= 4 else 0
        return 0 if m == 3 else 1
    mu = Y[-1]
    n2 = sum(1 for y in Y if y == 2)
    n3 = sum(1 for y in Y if y == 3)
    if all(y == 2 for y in Y):
        j = n2
        if r == 0:
            return 1 if j >= 4 else base
        if r == 1:
            return 2 if j >= 4 else base
        if r == 2:
            return base
        if r == 3:
            return 2 if j >= 3 else 0
        return 1 if j >= 3 else 0
    if all(y == 3 for y in Y):
        j = n3
        if r == 0:
            return base if j <= 2 else (0 if j == 3 else 1)
        if r == 3:
            return 2 if j == 2 else 0
        return 1
    if mu >= 5:
        if r in (1, 3):
            return 0
        return 1
    if mu == 4:
        if r == 0:
            return 2 if s % 2 == 1 else 0
        if r == 1:
            return 0 if (len(Y) == 2 and Y[0] == 4 and Y[1] == 4) else (2 if s % 2 == 1 else 0)
        if r == 3:
            return 0
        return 1
    if mu == 3:
        if n3 == 1:
            if r == 0:
                if len(Y) == 2 and Y[0] == 4:
                    return 1
                return 2 if (s % 2 == 1 and any(y == 4 for y in Y) and s >= 13) else 0
            if r == 1:
                return 0 if s == 8 else (2 if s == 9 else 1)
            if r == 3:
                return 0
            return 1
        if r == 0:
            j = n3
            is53 = len(Y) == j + 1 and Y[0] == 5
            is443 = len(Y) == j + 2 and Y[0] == 4 and Y[1] == 4
            if is53 or is443:
                return 2 if s % 2 == 1 else 0
            if len(Y) == 3 and Y[0] == 4:
                return 0
            return 1
        if r == 3:
            return 0
        return 1
    # mu == 2
    R = [y for y in Y if y != 2]
    if len(R) == 1:
        a = R[0]
        if r == 0:
            if n2 == 1:
                return 1 if a in (3, 5) else 0
            if n2 == 2:
                return 0 if a == 4 else (2 if a == 5 else 1)
            return 1
        if r == 1:
            if n2 == 1:
                return 0 if a == 3 else 1
            if a == 3:
                return 1 if n2 == 2 else 0
            if a == 4:
                return 1
            return 2 if s % 2 == 1 else 0
        if r == 2:
            if n2 == 1 and a <= 4:
                return 1
            return 2 if s % 2 == 1 else 0
        if r == 3:
            return 2 if s % 2 == 1 else 0
        return 1
    if len(R) == 2:
        a, b = R
        if r == 0:
            if n2 == 1:
                if b == 3:
                    return 1 if a >= 6 else 0
                if b == 4:
                    return 2 if a % 2 == 1 else 0
                return 0
            return 1
        if r == 1:
            if n2 == 1:
                return 1
            if a == 3 and b == 3:
                return 1
            return 2 if s % 2 == 1 else 0
        if r in (2, 3):
            return 2 if s % 2 == 1 else 0
        return 1
    if r == 0:
        if n2 == 1:
            if any(y == 3 for y in R):
                return 1
            return 2 if (s % 2 == 1 and any(y == 4 for y in R)) else 0
        return 1
    if r == 1:
        return 1 if n2 == 1 else (2 if s % 2 == 1 else 0)
    if r in (2, 3):
        return 2 if s % 2 == 1 else 0
    return 1


def d9par(s, X, k, base, flip, sig, r, Y):
    # ---------- all-ones [1^s] ----------
    if len(Y) == 0:
        if sig == 1:
            if s >= 7 and k in (2, 6):
                return flip
            if s >= 11 and k == 10:
                return 2
        else:
            if s >= 8 and k in (4, 8):
                return flip
        return base

    # ---------- r = 0 (1-free) ----------
    if r == 0:
        if len(Y) == 1:
            m = Y[0]
            if m >= 11 and k % 2 == sig and k <= m - 10:
                return flip
            return base
        mu = Y[-1]
        n2 = sum(1 for y in Y if y == 2)
        n3 = sum(1 for y in Y if y == 3)
        if n2 == len(Y):
            j = n2
            if 5 <= j <= 8 and k == 3 * j - 12:
                return 1
            if j == 9 and k == 15:
                return 2
            return base
        if n3 == len(Y):
            j = n3
            if j == 4 and k % 2 != sig and k <= 3:
                return flip
            if j in (5, 6) and k in (1, 3 * j - 7):
                return flip
            if j == 7 and k == 1:
                return flip
            if j == 7 and k == 16:
                return 2
            if j == 8 and k == 2:
                return flip
            return base
        if mu >= 5:
            if len(Y) == 2:
                a, b = Y
                T = b - 5 - (1 if a % 2 == 0 else 0)
                if k % 2 == sig and k <= T:
                    return flip
            elif len(Y) == 3 and mu >= 6 and Y[0] >= 7:
                if k % 2 == sig and k <= 2:
                    return flip
            return base
        if mu == 4:
            if len(Y) == 2 and Y[1] == 4:
                m = Y[0]
                if m >= 6 and k % 2 != sig and k <= m - 5:
                    return 2
            return base
        if mu == 3:
            if n3 == 1 and len(Y) == 2:
                m = Y[0]
                if m >= 7 and k % 2 != sig and k <= m - 6:
                    return flip
                return base
            if n3 >= 2 and len(Y) == 3 and Y[1] == 3 and Y[2] == 3:
                m = Y[0]
                if m >= 7 and k % 2 == sig and k <= m - 6:
                    return flip
            return base
        # mu == 2
        R = [y for y in Y if y != 2]
        if len(R) == 1:
            a = R[0]
            j = n2
            if j == 1 and a >= 8 and k % 2 != sig and k <= a - 7:
                return flip
            if j == 2 and a >= 7 and k % 2 == sig and k <= a - 6:
                return flip
            if 3 <= j <= 7 and a == 3 and k == 3 * j - 8:
                return 2 if j >= 6 else 0
            if a == 4 and j == 3 and k == 2:
                return flip
            if a == 4 and j == 4 and k == 5:
                return 2
            return base
        if len(R) == 2:
            a, b = R
            j = n2
            if j == 1:
                if b == 3 and a >= 8 and k % 2 == sig and k <= a - 7:
                    return flip
                if b == 5 and a % 2 == 1 and k == 1:
                    return 2
                if b == 6:
                    if a % 2 == 0:
                        if k == 1:
                            return flip
                    else:
                        if k == 2:
                            return 2
                if b == 7:
                    if a % 2 == 1 and a <= 9:
                        if k == 1:
                            return flip
                        if k == 2:
                            return 2
                    elif a % 2 == 0:
                        if k == 2:
                            return flip
                elif b >= 8:
                    if a % 2 == 0:
                        if k % 2 != sig and k <= b - 5:
                            return flip
                    else:
                        if k % 2 != sig and k <= b - 6:
                            return flip
                        if k == b - 4:
                            return 2
            if n2 == 2:
                if k % 2 == sig and k <= (b - 2 if a % 2 == 0 else b - 3):
                    return flip
            return base
        if len(R) == 3 and R[2] == 3 and n2 == 1:
            a, b = R[0], R[1]
            if k % 2 == sig and k <= b - 3 + (a % 2):
                return flip
        return base

    # ---------- r = 1 ----------
    if r == 1:
        if len(Y) == 1:
            m = Y[0]
            if m >= 9 and k % 2 != sig and k <= m - 7:
                return flip
            return base
        mu = Y[-1]
        n2 = sum(1 for y in Y if y == 2)
        n3 = sum(1 for y in Y if y == 3)
        if n2 == len(Y):
            j = n2
            if 4 <= j <= 7 and k == 3 * j - 10:
                return flip
            if j == 8 and k == 14:
                return 2
            return base
        if n3 == len(Y):
            if n3 == 6 and k == 14:
                return 2
            return base
        if mu == 2:
            R = [y for y in Y if y != 2]
            if len(R) == 1:
                a = R[0]
                j = n2
                if j == 1 and a >= 6 and k % 2 == sig and k <= a - 5:
                    return flip
                if j == 2 and a >= 7 and k % 2 != sig and k <= a - 6:
                    return 2
                if j >= 3 and a % 2 == 1 and a != 5 and s % 2 == 0 and k == 1:
                    return 2
                return base
            if len(R) == 2:
                a, b = R
                j = n2
                if j == 1 and b >= 4 and k % 2 == sig and k <= (b - 3 if a % 2 == 0 else b - 4):
                    return flip
                if j == 2 and k % 2 != sig and k <= (b - 2 if a % 2 == 0 else b - 1):
                    return 2
            return base
        if mu == 3:
            if n3 == 1 and len(Y) == 2:
                m = Y[0]
                if m >= 7 and k % 2 == sig and k <= m - 6:
                    return flip
            return base
        if mu >= 5:
            if len(Y) == 2:
                a, b = Y
                if b == 5:
                    if a == 5:
                        if k == 2:
                            return 2
                    elif a % 2 == 0:
                        if k == 1:
                            return 2
                elif b == 6:
                    if a % 2 == 0:
                        if k == 2:
                            return 2
                    else:
                        if k == 1:
                            return flip
                elif b == 7:
                    if a % 2 == 0:
                        if k == 1:
                            return flip
                        if k == 2:
                            return 2
                    else:
                        if k == 2:
                            return flip
                elif b >= 8:
                    if k % 2 == (a + b) % 2 and k <= b - 5:
                        return flip
                    if a % 2 == 0 and k == b - 4:
                        return 2
            elif len(Y) == 3:
                if s % 2 == 0:
                    if k == 1:
                        return flip
                    if mu >= 7 and k == 3:
                        return 2
                else:
                    if k == 2:
                        return 2
            return base
        return base

    # ---------- r = 2 ----------
    if r == 2:
        if len(Y) == 1:
            m = Y[0]
            if m >= 7 and k % 2 == sig and k <= m - 6:
                return flip
            return base
        mu = Y[-1]
        n2 = sum(1 for y in Y if y == 2)
        if n2 == len(Y):
            j = n2
            if 3 <= j <= 6 and k == 3 * j - 8:
                return flip
            if j == 7 and k == 13:
                return 2
            return base
        if mu == 2:
            R = [y for y in Y if y != 2]
            if len(R) == 1:
                a = R[0]
                j = n2
                if j == 1 and a >= 6 and k % 2 != sig and k <= a - 5:
                    return 2
                if a == 3 and j == 2 and k == 2:
                    return flip
                if a == 3 and j == 3 and k == 5:
                    return flip
                if a == 3 and j == 4 and k == 8:
                    return 2
                if a == 4 and j == 2 and k == 3:
                    return 2
                return base
            if len(R) == 2 and n2 == 1:
                a, b = R
                T = b - 3 + (a % 2)
                if T >= 1 and k % 2 != sig and k <= T:
                    return 2
                return base
            return base
        if mu == 4:
            ysum = sum(Y)
            if ysum % 2 == 1 and k == 1:
                return flip
            return base
        if mu >= 5:
            if len(Y) == 2:
                a, b = Y
                T = b - 4 + (a % 2)
                if k % 2 == sig and k <= T:
                    return flip
            elif k % 2 == sig and k <= 2:
                return flip
            return base
        return base

    # ---------- r = 3 ----------
    if r == 3:
        if len(Y) == 1:
            m = Y[0]
            if m >= 7 and k % 2 != sig and k <= m - 6:
                return flip
            if m >= 5 and m != 7 and k == m - 4:
                return 2
            if m == 7 and k == 2:
                return 2
            return base
        mu = Y[-1]
        n3 = sum(1 for y in Y if y == 3)
        if mu == 3:
            if n3 == len(Y):
                return base
            if s % 2 == 0 and k == 1:
                return 2
            return base
        if mu == 4:
            ysum = sum(Y)
            if ysum % 2 == 1:
                if k == 1:
                    return flip
            else:
                if k == 2:
                    return 2
            return base
        if mu >= 5:
            if len(Y) == 2:
                a, b = Y
                if a % 2 == 0:
                    if b == 5:
                        if k == 1:
                            return flip
                        if k == 2:
                            return 2
                    elif b >= 6:
                        if k % 2 == b % 2 and k <= b - 4:
                            return flip
                        if k == b - 2:
                            return 2
                else:
                    if b % 2 == 1:
                        if k % 2 == 0 and k <= b - 3:
                            return flip
                    elif b == 6:
                        if k % 2 == 1 and k <= 3:
                            return flip
                    elif b >= 8:
                        if k % 2 == 1 and k <= b - 5:
                            return flip
                        if k == b - 3:
                            return 2
            return base
        return base

    # ---------- r = 4 ----------
    if r == 4:
        if len(Y) == 1:
            m = Y[0]
            if m >= 7 and k % 2 == sig and k <= m - 6:
                return flip
            if m == 4 and k == 1:
                return 2
            return base
        mu = Y[-1]
        n3 = sum(1 for y in Y if y == 3)
        if mu == 3:
            if n3 == len(Y):
                return base
            if k % 2 == sig and k <= 2:
                return flip
            return base
        if mu == 4:
            ysum = sum(Y)
            if k % 2 == sig and k <= (3 if ysum % 2 == 1 else 2):
                return flip
            return base
        if mu >= 5:
            if len(Y) == 2:
                a, b = Y
                T = b - 2 + (a % 2)
                if k % 2 == sig and k <= T:
                    return flip
            elif len(Y) >= 3:
                if s == 17:
                    if k == 1:
                        return flip
                elif s >= 19 and k % 2 == sig and k <= (4 if s % 2 == 0 else 3):
                    return flip
            return base
        if mu == 2:
            if s % 2 == 1 and k == 1:
                return flip
            return base
        return base

    # ---------- r >= 5 tail ----------
    if len(Y) == 1:
        m = Y[0]
        if m == 2:
            if r % 2 == 1:
                if k <= r - 2 and k in (1, 5):
                    return flip
            else:
                if r >= 6 and k == 3:
                    return flip
                if r >= 8 and k == 7:
                    return 2
            return base
        if m == 3:
            if r == 5:
                if k == 2:
                    return 2
                return base
            if r % 2 == 1:
                if k == 2:
                    return flip
            else:
                if k == 4:
                    return 2
            return base
        if m == 4:
            if r % 2 == 0 and k == 1:
                return 2
            return base
        if m == 5:
            if r % 2 == 0 and r >= 6 and k == 2:
                return 2
            return base
        return base
    mu = Y[-1]
    n2 = sum(1 for y in Y if y == 2)
    n3 = sum(1 for y in Y if y == 3)
    if n2 == len(Y):
        j = n2
        if j == 2:
            if r % 2 == 1:
                if r >= 7 and k == 4:
                    return 2
            else:
                if k == 2:
                    return flip
            return base
        if j == 3:
            if r % 2 == 0 and r >= 6 and k == 1:
                return 2
            return base
        if j == 4:
            if r % 2 == 1 and k == 2:
                return 2
            return base
        return base
    if n3 == len(Y) and n3 == 2:
        if r % 2 == 1 and k == 2:
            return 2
        return base
    if mu == 2:
        R = [y for y in Y if y != 2]
        if len(R) == 1 and n2 == 1:
            a = R[0]
            if a == 3 and r % 2 == 1 and k == 1:
                return 2
            if a == 4 and r % 2 == 1 and k == 2:
                return 2
            if a == 5 and r % 2 == 0 and r <= 10 and k == 1:
                return 2
            return base
        if len(R) == 1 and R[0] == 3 and n2 == 2:
            if r % 2 == 0 and r >= 6 and k == 2:
                return 2
            return base
        return base
    return base


def d9claim(s, X, k):
    if k <= 0:
        return off0d9claim(s, X)
    base = s % 2
    flip = 1 - base
    sig = base
    r = sum(1 for x in X if x == 1)
    Y = [x for x in X if x != 1]
    key = '[' + ','.join(str(x) for x in X) + ']'
    v = d9par(s, X, k, base, flip, sig, r, Y)
    if key in EXC and str(k) in EXC[key]:
        return EXC[key][str(k)]
    return v
