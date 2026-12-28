#!/usr/bin/env python3
"""Python port of claims_d10.js (OFF0-D10 LAW, this work) for independent
cross-check. Machine-checked against the JS claim + engine over
s=1..24 census and s=25,26 OOS by xcheck_d10.py (both sides equal the
engine on every checked point, hence equivalent on that envelope).
EXC rows are census-specific exact families (s=9..11).
"""

EXC = {
    ("9", "3,2,2,2"): 0,        # mu2a r0 j3
    ("9", "3,2,1,1,1,1"): 1,    # mu2a r4
    ("9", "5,3,1"): 2,          # mu3n1 r1
    ("9", "4,3,1,1"): 0,        # mu3n1 r2
    ("10", "4,3,3"): 1,         # mu3R r0 (j=2 only)
    ("11", "5,3,3"): 1,         # mu3R r0 (j=2 only)
}


def off0d10par(s, X):
    key = (str(s), ",".join(str(x) for x in X))
    if key in EXC:
        return EXC[key]
    sp = s % 2
    r = sum(1 for x in X if x == 1)
    if r == len(X):                              # all-ones [1^s]
        return 0 if sp == 0 else (1 if s <= 9 else 2)
    Y = [x for x in X if x != 1]
    mu = Y[-1]
    n2 = sum(1 for y in Y if y == 2)
    n3 = sum(1 for y in Y if y == 3)
    if len(Y) == 1:                              # [m,1^r]
        m = Y[0]
        if m == 2:
            return 1 if r in (1, 3) else 0
        if m == 3:
            return 0 if r % 2 == 1 else (1 if r <= 6 else 2)
        if m == 4:
            return 0 if r in (0, 2) else 1
        if m == 5:
            if r == 0:
                return 1
            if r == 1:
                return 0
            return 1 if r <= 3 else 2 * sp
        if m == 6:
            if r == 0:
                return 0
            return 1 if r in (1, 3) else 2 * sp
        if m == 7:
            if r in (0, 3):
                return 1
            return 0 if r <= 5 else 2 * sp
        if r == 0:
            return 1 if m == 9 else 0
        if r in (1, 3):
            return 1
        if r in (2, 4):
            return 0
        return 2 * sp
    if all(y == 2 for y in Y):                   # [2^j,1^r]
        j = n2
        if j == 2:
            if r % 2 == 0:
                return 0
            return 1 if r <= 5 else 2
        if j == 3:
            return 0 if r == 0 else 1
        if r == 1:
            return 1
        return 0 if r % 2 == 0 else 2            # j >= 4
    if all(y == 3 for y in Y):                   # [3^j,1^r]
        j = n3
        if j == 2:
            if r % 2 == 0:
                return 0
            return 1 if r <= 3 else 2
        if j == 3:
            if r == 0:
                return 1
            if r == 3:
                return 1
            if r == 2:
                return 2
            if r >= 6 and r % 2 == 0:
                return 2
            return 0
        if j == 4:
            if r % 2 == 0:
                return 0
            return 1 if r == 3 else 2
        if r == 0:
            return 0
        if r == 3:
            return 1
        if r == 4:
            return 0
        return 2 * sp
    if mu >= 5:                                  # mu5+
        if r == 0:
            return 2 * sp if mu == 5 else 0
        if r in (1, 3):
            return 1
        if r in (2, 4):
            return 0
        return 2 * sp
    if mu == 4:                                  # mu4
        n4 = sum(1 for y in Y if y == 4)
        if r == 0:
            if n4 == 1:
                return 1
            if n4 >= 2 and len(Y) == n4 + 1 and Y[0] == 5:
                return 1
            if len(Y) == 3 and n4 == 3:
                return 1
            return 2 * sp
        if r == 1:
            if len(Y) == 2 and Y[0] in (4, 5):
                return 1
            return 2 * sp
        if r == 3:
            return 1
        if r in (2, 4):
            return 0
        return 2 * sp
    if mu == 3:
        n4 = sum(1 for y in Y if y == 4)
        if n3 == 1:                              # mu3n1
            if r == 0:
                if n4 == 0:
                    return 0 if (len(Y) == 2 and Y[0] == 5) else 1
                if n4 == 1:
                    if len(Y) == 2:
                        return 1                 # [4,3]
                    if len(Y) == 3 and Y[0] == 5:
                        return 1                 # [5,4,3]
                    return 2 * sp
                if n4 == 2:
                    return 1 if len(Y) == 3 else 2 * sp   # [4,4,3]
                return 2 * sp
            if r == 1:
                return 0
            if r == 3:
                return 1
            if r == 4:
                return 0
            return 2 * sp                        # r==2 (EXC [4,3,1,1]) and r>=5
        # mu3R (n3 >= 2)
        if r == 0:
            is_spine = (Y[0] == 6 and n3 == len(Y) - 1) or \
                      (Y[0] == 5 and Y[1] == 4 and n3 == len(Y) - 2) or \
                      (len(Y) == n3 + 3 and Y[0] == 4 and Y[1] == 4 and Y[2] == 4)
            if is_spine:
                return 2 if s % 6 == 3 else 0
            return 0
        if r == 1:
            return 0 if (Y[0] == 4 and n3 == len(Y) - 1) else 2 * sp  # [4,3^j,1] -> 0
        if r == 3:
            return 1
        if r == 4:
            return 0
        return 2 * sp                            # r==2, r>=5
    # mu == 2
    R = [y for y in Y if y != 2]
    j = n2
    if len(R) == 1:                              # mu2a [a,2^j,1^r]
        a = R[0]
        if r == 0:
            if j == 1:
                return 0 if a in (4, 6) else 1
            if j == 2:
                return 1 if a == 3 else (2 if a == 5 else 0)
            return 2 * sp                        # j >= 3 (EXC [3,2^3] -> 0)
        if r == 1:
            if j == 1:
                return 1 if a == 4 else 0
            if j == 2:
                return 1 if a >= 6 else 0
            return 0 if a == 5 else 1            # j >= 3
        if r == 2:
            if j == 1:
                return 1 if a == 3 else (2 * sp if a <= 5 else 1)
            return 1 if a == 3 else 2 * sp       # j >= 2
        if r == 3:
            if j == 1:
                return 1 if a in (3, 4) else 2 * sp
            return 2 * sp
        if r == 4:
            return 0                             # EXC [3,2,1^4] -> 1
        if j == 1:
            return 1 if a == 3 else 2 * sp       # r >= 5 spine [3,2,1^r]
        return 2 * sp
    if len(R) == 2:                              # mu2ab [a,b,2^j,1^r], a>=b>=3
        a, b = R[0], R[1]
        if r == 0:
            if j == 1:
                if b == 3:
                    if a in (4, 5):
                        return 1
                    if a >= 8:
                        return 0
                    return 2 * sp
                if b == 4:
                    return 1 if a <= 5 else 2 * sp
                return 1                         # b >= 5
            if j == 2:
                return 0
            return 2 * sp                        # j >= 3
        if r == 1:
            if j == 1:
                return 2 * sp if (b == 3 and a >= 4) else 0
            return 0 if (a == 4 and b == 3) else 1   # j >= 2
        if r == 2:
            if j == 1:
                return 1
            return 2 * sp                        # j >= 2
        if r == 4:
            return 0
        return 2 * sp                            # r==3, r>=5
    # mu2R3: |R| >= 3
    minR = min(R)
    if r == 0:
        if j == 1:
            return 0 if minR == 3 else (2 * sp if minR == 4 else 1)
        if j == 2:
            return 0
        return 2 * sp                            # j >= 3
    if r == 1:
        if j == 1:
            return 2 * sp if minR == 3 else 0
        if minR == 3 and len(R) == 3 and all(x == 3 for x in R):
            return 0                              # [3,3,3,2^j,1]
        return 1                                 # j >= 2
    if r == 2:
        if j == 1:
            return 1
        return 2 * sp                            # j >= 2
    if r == 3:
        return 2 * sp
    if r == 4:
        return 0
    return 2 * sp                                # r >= 5
