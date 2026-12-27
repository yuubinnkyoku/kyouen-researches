#!/usr/bin/env python3
# Python port of the D8-SLICE LAW claim function (claims_d8.js, this work).
# Mechanical translation; equivalence with the JS is machine-verified over the
# full census domain (s=1..18 k=1..30, s=19..23 k=1..24, s=24 k=1..20;
# 179,364 points, 0 mismatches) by the eqcheck run recorded in report.md.
def d8claim(s, X, k):
    base = s % 2
    flip = (s + 1) % 2
    sig = s % 2
    X = list(X)
    r = sum(1 for x in X if x == 1)
    Y = [x for x in X if x != 1]
    ks = '[' + ','.join(str(x) for x in X) + ']'

    if r == len(X):                                  # all-ones
        if s == 6:
            return 1 if k == 1 else base
        if s == 7:
            return 0 if k == 3 else base
        if sig == 0:
            if s >= 8 and (k == 1 or k == 5) and k <= s - 3:
                return 1
            if s >= 10 and k == 9:
                return 2
        else:
            if s >= 9 and (k == 3 or k == 7) and k <= s - 2:
                return 0
        return base

    # ---------- r = 0 (1-free) ----------
    if r == 0:
        if len(Y) == 1:                              # [m]
            m = Y[0]
            if m <= 9:
                return base
            return flip if (k % 2 != sig and k <= m - 9) else base
        mu = Y[-1]
        if mu >= 5:                                   # unified mu>=5
            u = mu
            T = u - 4 if u % 2 != sig else u - 5
            if k % 2 != sig and k <= T:
                if k == T and u % 2 != sig:
                    return 2
                return flip
            return base
        if mu == 4:                                   # no 2s/3s, min=4
            if all(y == 4 for y in Y):
                j = len(Y)
                if j == 3 and s == 12:
                    return 1 if (k == 2 or k == 4) else base
                if j == 4 and s == 16:
                    return 2 if (k == 7 or k == 9) else base
            return base                               # other mu=4: clean
        if mu == 3:
            n3 = sum(1 for y in Y if y == 3)
            n2 = sum(1 for y in Y if y == 2)
            R = [y for y in Y if y >= 4]
            if n3 == len(Y):                          # [3^j]
                j = n3
                if j == 3 and s == 9:
                    return 0 if k == 1 else base
                if j == 4 and s == 12:
                    return 2 if k == 1 else (1 if (k == 3 or k == 5) else base)
                if j == 5 and s == 15:
                    return 2 if k == 2 else (0 if k == 9 else base)
                if j == 6 and s == 18:
                    return 2 if (k == 1 or k == 3 or k == 13) else base
                if j == 7 and s == 21:
                    return 2 if k == 2 else base
                if j == 8 and s == 24:
                    return 2 if k == 1 else (1 if k == 3 else base)
                return base
            if n2 > 0 and len(R) == 0:                # [3^j,2^n2]
                j = n3
                if j == 1:
                    if n2 == 3 and s == 9:
                        return 0 if k == 2 else base
                    if n2 == 4 and s == 11:
                        return 0 if k == 5 else base
                    if n2 == 5 and s == 13:
                        return 2 if k == 8 else base
                    return base                       # n2<=2, n2>=6 clean
                if j == 2:
                    if n2 == 2 and s == 10:
                        return flip if (k % 2 != sig and k <= 3) else base
                    if n2 == 3 and s == 12:
                        return 2 if k == 1 else (1 if k == 6 else base)
                    if n2 == 4 and s == 14:
                        return 2 if (k == 1 or k == 9) else base
                    if n2 >= 5:
                        return 2 if k == 1 else base
                    return base                       # n2=1 clean
                if j == 3:
                    if n2 == 1 and s == 11:
                        return flip if (k % 2 != sig and k <= 4) else base
                    if n2 == 2 and s == 13:
                        return 2 if k == 2 else (0 if k == 7 else base)
                    if n2 == 3 and s == 15:
                        return 2 if k == 10 else base
                    return base                       # n2>=4 clean
                if j == 4:
                    if n2 == 1 and s == 14:
                        return 2 if k == 1 else (flip if k == 8 else base)
                    if n2 == 2 and s == 16:
                        return 2 if k == 1 else (2 if k == 11 else base)
                    if n2 >= 3:
                        return 2 if k == 1 else base  # census: n2=3..6 (s=18..24)
                    return base
                if j == 5:
                    if n2 == 1 and s == 17:
                        return 2 if k == 2 else (2 if k == 12 else base)
                    if n2 == 2 and s == 19:
                        return 2 if k == 2 else base
                    return base
                if j == 6:
                    if n2 == 1 and s == 20:
                        return 2 if k == 1 else base
                    if n2 == 2 and s == 22:
                        return 1 if k == 1 else base
                    if n2 == 3 and s == 24:
                        return 2 if k == 1 else base
                    return base
                if j == 7:
                    if n2 == 1 and s == 23:
                        return 0 if k == 2 else base
                return base
            if n3 == 1:                               # unified one-3
                if ks == '[4,4,4,3]':
                    return 2 if (k == 6 or k == 8) else base
                if ks == '[4,4,3]':
                    return flip if (k % 2 == sig and k <= 3) else base
                u = min(y for y in Y if y > 3)
                B = u - 4 if u % 2 == sig else u - 5
                return flip if (k % 2 == sig and k <= B) else base
            # n3 >= 2 with R (>=4 parts) and possibly 2s
            a = R[0]
            nR = len(R)
            if n2 == 0:
                if nR == 1 and a == 4:                # [4,3^j]
                    j = n3
                    if j == 1:
                        return base
                    if j == 2 and s == 10:
                        return 1 if k == 2 else base
                    if j >= 3:
                        T = 3 if j % 2 == 0 else 9 - j
                        return 2 if (k % 2 != sig and k <= T) else base
                    return base
                if nR == 2 and a == 4 and R[1] == 4:   # [4,4,3^j]
                    j = n3
                    if j == 2:
                        return 2 if (k % 2 != sig and 3 <= k <= 7) else base
                    if j == 3:
                        return 2 if k == 2 else base
                    if j == 4:
                        return 2 if k == 3 else base
                    if j == 5:
                        return 2 if k == 2 else base
                    return base
                if nR == 1 and a >= 5:                # [a,3^j]
                    j = n3
                    if j == 2:
                        return 2 if (k % 2 != sig and k <= a - 5) else base
                    if a >= 10 and j >= 3:
                        T = 2 + (1 if (a + j) % 2 == 0 else 0)
                        return 2 if (k % 2 != sig and k <= T) else base
                    if a <= 9 and j >= 3:              # census-fit: 17 instances s=14..24
                        if sig == 1:
                            return 2 if (a != 6 and k == 2) else base
                        if a == 5:
                            return 2 if k == 3 else base
                        if a == 6:
                            return 2 if (j >= 4 and (k == 1 or k == 3)) else base
                        if a == 7:
                            return 2 if k == 1 else base
                        return 2 if (k == 1 or k == 3) else base
                    return base
                if nR == 2 and a >= 5:                # [a,b,3^j], b>=4
                    b = R[1]
                    j = n3
                    if j == 2:
                        T = b - 1 + (1 if a % 2 == 1 else 0)   # a>=10
                        if a <= 9:
                            T = a + b - 9                     # a=5..9 regime
                        if ks == '[5,5,3,3]':
                            return 2 if (k == 1 or k == 5) else base
                        if ks == '[5,4,3,3]':
                            return 2 if k == 4 else base
                        return 2 if (k % 2 != sig and k <= T) else base
                    if j >= 3 and b >= 5:
                        if ks == '[5,5,3,3,3,3]':
                            return 2 if k == 1 else base
                        T = 3 + sig if a >= 10 else 3
                        return 2 if (k % 2 != sig and k <= T) else base
                    if b == 4 and j >= 3:              # [a,4,3^j] j>=3
                        if ks == '[6,4,3,3,3,3]':
                            return 2 if k == 1 else base   # s=22 quirk: k3 clean
                        if a >= 6:
                            return 2 if (k % 2 != sig and k <= 3) else base
                        if j % 2 == 1:
                            return 2 if (k % 2 != sig and k <= 3) else base
                        return base                    # a=5, j even: residue
                    return base                        # other b=4, j>=3: residue
                if nR >= 3:                            # [a,b,c,3^j]
                    j = n3
                    if j == 2:
                        c = R[nR - 1]
                        if ks == '[4,4,4,4,3,3]':
                            return 2 if k == 1 else base
                        if ks == '[5,4,4,4,3,3]':
                            return 2 if k == 2 else base
                        T = 3 + sig
                        Tq = 5 if (5 <= c <= 6 and sig == 0) else T
                        return 2 if (k % 2 != sig and k <= Tq) else base
                    if a == 4 and j == 3:
                        return base                    # [4^f,3^3] residue
                    if ks == '[5,4,4,3,3,3]':
                        return 2 if k == 1 else base   # s=22 quirk: k3 clean
                    T = 3                              # j>=3: W=3 (census-fit)
                    return 2 if (k % 2 != sig and k <= T) else base
                return base                            # a=5..9 clean
            # n3 >= 2, n2 >= 1
            if n2 == 1:
                if nR == 0:                            # [3^j,2]
                    j = n3
                    if j == 3 and s == 11:
                        return 2 if k == 1 else (1 if k == 3 else base)
                    if j == 4 and s == 14:
                        return 2 if k == 1 else (1 if k == 7 else base)
                    if j == 5 and s == 17:
                        return 2 if k == 2 else (2 if k == 12 else base)
                    if j == 6 and s == 20:
                        return 2 if k == 1 else base
                    if j == 7 and s == 23:
                        return 0 if k == 2 else base
                    return base
                if nR == 1 and a == 4:                 # [4,3^j,2]
                    j = n3
                    if j == 2 and s == 12:
                        return 2 if (k % 2 != sig and k <= 5) else base
                    if j >= 3:
                        k0 = 1 if sig == 0 else 2
                        return 2 if k == k0 else base
                    return base
                # [R,3^j,2] min(R)>=5 (or j>=3 with 4s): k0 -> 2
                k0 = 1 if sig == 0 else 2
                return 2 if k == k0 else base
            if n2 == 2:
                if nR == 0:                            # [3^j,2,2]
                    j = n3
                    if j == 2 and s == 13:
                        return 2 if k == 2 else (0 if k == 7 else base)
                    if j == 3 and s == 16:
                        return 2 if k == 1 else (2 if k == 11 else base)
                    if j == 4 and s == 19:
                        return 2 if k == 2 else base
                    if j == 5 and s == 22:
                        return 1 if k == 1 else base
                    if j == 6 and s == 24:
                        return 2 if k == 1 else base
                    return base                        # j=1 clean
                # [R,3^j,2,2]: k0 -> (sigma==1 ? 2 : flip)
                k0 = 1 if sig == 0 else 2
                if k == k0:
                    return 2 if sig == 1 else flip
                return base
            if n2 >= 3:                                # [R,3^j,2^n2], n2>=3
                if nR == 0:
                    j = n3
                    if j == 3 and s == 15:
                        return 2 if k == 10 else base
                    if j == 4 and s == 18:
                        return 2 if k == 1 else base
                    return base
                k0 = 1 if sig == 0 else 2
                return 2 if k == k0 else base           # sigma=0: k0->2
            return base
        # mu === 2
        n2 = sum(1 for y in Y if y == 2)
        R = [y for y in Y if y >= 3]
        t3 = sum(1 for y in R if y == 3)
        f4 = sum(1 for y in R if y == 4)
        Lp = [y for y in R if y >= 5]
        k0 = 1 if sig == 0 else 2
        if len(R) == 0:                                # [2^j]
            j = n2
            if j == 4:
                return 1 if k == 1 else base
            if j >= 5:
                if k == 1:
                    return 2
                if 5 <= j <= 7 and k == 3 * j - 11:
                    return 1
                if j == 8 and k == 13:
                    return 2
            return base
        if len(Lp) == 0 and t3 > 0 and f4 == 0:       # [3^j,2^n2]
            j = t3
            if j == 1:
                if n2 == 3 and s == 9:
                    return 0 if k == 2 else base
                if n2 == 4 and s == 11:
                    return 0 if k == 5 else base
                if n2 == 5 and s == 13:
                    return 2 if k == 8 else base
                return base                             # n2<=2, n2>=6 clean
            if j == 2:
                if n2 == 2 and s == 10:
                    return flip if (k % 2 != sig and k <= 3) else base
                if n2 == 3 and s == 12:
                    return 2 if k == 1 else (1 if k == 6 else base)
                if n2 == 4 and s == 14:
                    return 2 if (k == 1 or k == 9) else base
                if n2 >= 5:
                    return 2 if k == 1 else base
                return base                             # n2=1 clean
            if j == 3:
                if n2 == 1 and s == 11:
                    return flip if (k % 2 != sig and k <= 4) else base
                if n2 == 2 and s == 13:
                    return 2 if k == 2 else (0 if k == 7 else base)
                if n2 == 3 and s == 15:
                    return 2 if k == 10 else base
                return base                             # n2>=4 clean
            if j == 4:
                if n2 == 1 and s == 14:
                    return 2 if k == 1 else (flip if k == 8 else base)
                if n2 == 2 and s == 16:
                    return 2 if k == 1 else (2 if k == 11 else base)
                if n2 >= 3:
                    return 2 if k == 1 else base        # census: n2=3..6 (s=18..24)
                return base
            if j == 5:
                if n2 == 1 and s == 17:
                    return 2 if k == 2 else (2 if k == 12 else base)
                if n2 == 2 and s == 19:
                    return 2 if k == 2 else base
                return base
            if j == 6:
                if n2 == 1 and s == 20:
                    return 2 if k == 1 else base
                if n2 == 2 and s == 22:
                    return 1 if k == 1 else base
                if n2 == 3 and s == 24:
                    return 2 if k == 1 else base
                return base
            if j == 7 and n2 == 1 and s == 23:
                return 0 if k == 2 else base
            return base
        if len(Lp) == 0 and t3 == 0 and f4 > 0:       # [4^f,2^n2]
            f = f4
            if f == 1:                                  # [4,2^n2]
                if n2 == 3:
                    return 2 if (k == 1 or k == 3) else base
                if n2 >= 4:
                    return 2 if k == 1 else base
                return base                             # n2<=2 clean
            if f == 2:
                if n2 == 1:
                    return 1 if k == 2 else base         # [4,4,2]
                if n2 == 2:
                    return 2 if (k == 1 or k == 3 or k == 5) else base  # [4,4,2,2]
                if n2 >= 3:
                    return 2 if (k == 1 and sig == 0) else base
                return base
            if f == 3:
                if n2 == 1:
                    return 2 if (k % 2 != sig and 5 <= k <= 7) else base  # [4,4,4,2]
                if n2 == 2:
                    return (flip if k == 1 else (2 if k == 3 else base))  # [4,4,4,2,2]
                return 2 if k == k0 else base                                 # n2>=3 (s=18..24)
            if f >= 4:
                if n2 == 1:
                    return base                         # [4^f,2] f>=4 clean
                if n2 == 2:
                    return (flip if k == 1 else (2 if k == 3 else base))
                return 2 if k == k0 else base                                 # n2>=3 (s=22,24)
            return base
        if len(Lp) == 0 and t3 > 0 and f4 > 0:        # [4^f,3^j,2^n2] etc
            if n2 == 1:
                if ks == '[4,3,2]':
                    return 0 if k == 1 else base
                if t3 == 1 and f4 == 2:
                    return 2 if (k % 2 != sig and k <= 6) else base   # [4,4,3,2]
                if t3 == 1 and f4 >= 3:
                    return 2 if k == k0 else base                      # [4^f,3,2] f>=3
                if t3 == 2 and f4 == 1:
                    return 2 if (k % 2 != sig and k <= 5) else base   # [4,3,3,2]
                if f4 == 1 and t3 >= 3:                # [4,3^j,2] j>=3
                    if k == k0:
                        return 2
                    if t3 >= 4 and t3 % 2 == 0 and k == 3:
                        return 2                       # j=4,6 (sigma=0)
                    return base
                if t3 >= 2 and f4 >= 2:
                    return 2 if k == k0 else base       # [4^f,3^j,2] f>=2, j>=2
                return base
            if n2 == 2:
                if ks == '[4,3,2,2]':
                    return 2 if (k == 2 or k == 4) else base
                if f4 == 1 and t3 == 2:
                    return 2 if k == k0 else base       # [4,3,3,2,2]
                if k == k0:                             # census: t3 odd -> 2, even -> flip
                    return 2 if t3 % 2 == 1 else flip
                return base
            if n2 >= 3:
                if t3 >= 1 and sig == 0 and k == k0:
                    return 2
                return base
            return base
        if len(Lp) == 0:
            return base                                 # unreachable
        # Lp nonempty (parts >=5), possibly with 3s/4s
        a = Lp[0]
        b = Lp[1] if len(Lp) >= 2 else 0
        if t3 == 0 and f4 == 0:                         # only parts >=5
            if len(Lp) == 1:                            # [a,2^j]
                if n2 == 1:
                    return flip if (k % 2 == sig and k <= a - 6) else base
                if n2 == 2:
                    if a <= 5:
                        return base
                    if k % 2 != sig and k <= a - 5:
                        return 2 if k == a - 5 else flip
                    return base
                if n2 >= 3:
                    if sig == 0 and k == 1:
                        return 2
                return base
            if len(Lp) == 2:                            # [a,b,2^j]
                if n2 == 1:
                    T = b - 4 if a % 2 == 0 else b - 5
                    return flip if (k % 2 == sig and k <= T) else base
                if n2 == 2:
                    if ks == '[5,5,2,2]':
                        if k % 2 != sig and k <= 3:
                            return 2 if k == 3 else flip
                        return base
                    T = b - 1 if a % 2 == 0 else b - 2
                    if k % 2 != sig and k <= T:
                        if k == T:
                            return 2 if a % 2 == 0 else flip
                        return flip
                    return base
                if n2 >= 3:
                    if k == 1 and sig == 0:
                        return 2
                    return base
                return base
            if len(Lp) >= 3:                            # [a,b,c,...,2^j]
                if n2 == 1:
                    c = Lp[-1]
                    return flip if (k % 2 == sig and k <= c - 4) else base
                if n2 == 2:
                    c = Lp[-1]
                    T = 3 + sig
                    term2 = (c % 2 == sig)
                    if c == 6 and sig == 0:
                        T = 5
                        term2 = True
                    if k % 2 != sig and k <= T:
                        if k == T and term2:
                            return 2
                        return flip
                    return base
                if n2 >= 3:
                    if k == 1 and sig == 0:
                        return 2
                    return base
                return base
            return base
        # mixed: 3s/4s together with parts >=5
        if n2 == 1:
            if t3 >= 2:
                return 2 if k == k0 else base           # [L,3^j,2] j>=2 (any 4s)
            if t3 == 1 and f4 == 0:
                if len(Lp) == 1:                        # [a,3,2]
                    if a <= 6:
                        return base
                    return 2 if (k % 2 != sig and k <= a - 6) else base
                if len(Lp) == 2:                         # [a,b,3,2]
                    T = b - 1 if a % 2 == 1 else b - 2
                    return 2 if (k % 2 != sig and k <= T) else base
                if len(Lp) >= 3:                         # [a,b,c,3,2]
                    c = Lp[-1]
                    T = c - 1 if sig == 0 else 4
                    return 2 if (k % 2 != sig and k <= T) else base
                return base
            if t3 == 1 and f4 >= 1:                      # [a,4,3,2], [a,b,4,3,2], ...
                return 2 if (k % 2 != sig and k <= 3) else base
            return base
        if n2 == 2:
            if t3 >= 1:                                  # [R,3^j,2,2]: k0 -> (sigma==1?2:flip)
                if ks == '[5,3,2,2]':
                    return 2 if k == k0 else base
                if k == k0:
                    return 2 if sig == 1 else flip
                return base
            if t3 == 0 and f4 >= 1:                      # [a,4,2,2], [a,b,4,2,2], [a,4,4,2,2]
                if ks == '[5,4,2,2]':
                    return 2 if k == 2 else base
                if k == k0:
                    return flip
                if sig == 0 and k == 3:
                    return 2
                return base
            return base
        if n2 >= 3:
            return 2 if (sig == 0 and k == k0) else base  # [L,3^j/4^f,2^n2] n2>=3
        return base

    # ---------- r = 1 ----------
    if r == 1:
        if len(Y) == 1:                                  # [m,1] staircase d=8
            m = Y[0]
            if m <= 7:
                return base
            return flip if (k % 2 == sig and k <= m - 7) else base
        if ks == '[4,4,1]':
            return 0 if k == 1 else base
        if ks == '[4,4,4,1]':
            return 2 if (k % 2 != sig and 4 <= k <= 6) else base
        if ks == '[4,2,2,1]':
            return 2 if k == 2 else base                 # s=9 exact
        n2 = sum(1 for y in Y if y == 2)
        n3 = sum(1 for y in Y if y == 3)
        n4 = sum(1 for y in Y if y == 4)
        R = [y for y in Y if y >= 5]
        k0 = 1 if sig == 0 else 2
        if len(R) == 0 and n2 == len(Y):                 # [2^j,1]
            j = n2
            if j == 4 and s == 9:
                return 0 if k == 3 else base
            if j == 5 and s == 11:
                return 0 if k == 6 else base
            if j == 6 and s == 13:
                return 0 if k == 9 else base
            if j == 7 and s == 15:
                return 2 if k == 12 else base
            return base
        if len(R) == 0 and n3 == len(Y):                 # [3^j,1]
            j = n3
            if j == 3 and s == 10:
                return 1 if (k == 1 or k == 3) else base
            if j == 4 and s == 13:
                return 0 if k == 7 else base
            if j == 5 and s == 16:
                return 1 if k == 1 else (2 if k == 11 else base)
            if j == 7 and s == 22:
                return flip if k == 1 else base
            return base
        if len(R) == 0 and n3 >= 1 and n2 > 0 and n4 == 0:  # [3^j,2^n2,1]
            if n3 == 1:
                if n2 == 2 and s == 8:
                    return 1 if k == 1 else base
                if n2 == 3 and s == 10:
                    return 1 if k == 4 else base
                if n2 == 4 and s == 12:
                    return 2 if k == 7 else base
                return base
            if n3 == 2:
                if n2 == 1 and s == 9:
                    return 0 if k == 2 else base
                if n2 == 2 and s == 11:
                    return 0 if k == 5 else base
                if n2 == 3 and s == 13:
                    return 2 if k == 8 else base
                return base
            if n3 == 3:
                if n2 == 1 and s == 12:
                    return 2 if k == 1 else (1 if k == 6 else base)
                if n2 == 2 and s == 14:
                    return 2 if k == 9 else base
                return base
            if n3 == 4:
                if n2 == 1 and s == 15:
                    return 2 if k == 10 else base
                return base
            if n3 == 5:
                if n2 == 1 and s == 18:
                    return 2 if k == 1 else base
                return base
            if n3 == 6:
                return base                             # j=6 n2=1 s=21: clean (census)
            if n3 == 7:
                if n2 == 1 and s == 24:
                    return 2 if k == 1 else base
                return base
            return base
        # R nonempty
        a = R[0] if R else 0
        if n2 == 0 and n3 == 0 and n4 == 0:              # [R,1] pure
            if len(R) == 2:
                b = R[1]
                if ks == '[4,4,1]':
                    return 0 if k == 1 else base
                return flip if (k % 2 == sig and k <= b - 4) else base
            if len(R) >= 3:
                c = R[-1]
                return flip if (k % 2 == sig and k <= c - 4) else base
            return base
        if n2 == 1 and n3 == 0 and n4 == 0:              # [R,2,1]
            if len(R) == 1:
                if a <= 4:
                    return base
                if k % 2 != sig and k <= a - 4:
                    return 2 if k == a - 4 else flip
                return base
            if len(R) == 2:
                b = R[1]
                T = b - 2 if a % 2 == 0 else b - 3
                if k % 2 != sig and k <= T:
                    if k == T:
                        return 2 if a % 2 == 0 else flip
                    return flip
                return base
            if len(R) == 3:
                c = R[2]
                odd = ((c + sig) % 2 == 1)
                T = c - 2 if odd else 3 - sig
                if k % 2 != sig and k <= T:
                    if k == T and odd:
                        return 2
                    return flip
                return base
            if len(R) == 4:
                if sig == 0:
                    if k % 2 != sig and k <= 3:
                        return 2 if k == 3 else flip
                    return base
                return flip if k == 2 else base          # [5,5,5,5,2,1]@23 census
            return base
        if n2 == 2 and n3 == 0 and n4 == 0:              # [R,2,2,1]
            return base                                  # [a,2,2,1] a>=5 clean; small handled above
        if n2 == 0 and n3 == 1 and n4 == 0:              # [R,3,1]
            if len(R) == 1:
                if a <= 4:
                    return base
                return 2 if (k % 2 != sig and k <= a - 5) else base
            if len(R) == 2:
                b = R[1]
                T = b - 2 if a % 2 == 1 else b - 3
                return 2 if (k % 2 != sig and k <= T) else base
            if len(R) == 3:
                c = R[2]
                T = c - 2 if ((c + sig) % 2 == 1) else 3 - sig
                return 2 if (k % 2 != sig and k <= T) else base
            if len(R) >= 4:
                if sig == 0:
                    return 2 if (k % 2 != sig and k <= 3) else base
                return base
            return base
        if n2 == 1 and n3 >= 1:                          # [R,3^j,2,1]
            if len(R) == 0:
                j = n3
                if j == 3 and s == 12:
                    return 2 if k == 1 else (1 if k == 6 else base)
                if j == 4 and s == 15:
                    return 2 if k == 10 else base
                if j == 5 and s == 18:
                    return 2 if k == 1 else base
                if j == 7 and s == 24:
                    return 2 if k == 1 else base
                if ks == '[4,3,2,1]':
                    return 2 if (k == 1 or k == 3) else base   # s=10 exact
                if n4 >= 1:
                    return 2 if (sig == 0 and k == k0) else base  # [4^f,3^j,2,1]
                return base
            if sig == 0 and k == 1:
                return 2                                # [R,3^j,2,1]: sigma=0 -> k1=2
            return base
        if n2 == 0 and n3 >= 2:                         # [R,3^j,1]
            if len(R) == 0 and n4 == 1:                  # [4,3^j,1]
                j = n3
                if j == 2 and s == 11:
                    return 2 if (k % 2 != sig and k <= 4) else base
                if j >= 3:
                    return 2 if k == k0 else base
                return base                              # j=1: [4,3,1] clean
            if n4 >= 1 and len(R) >= 1:                  # [R,4,3^j,1]
                if sig == 0 and k == 1:
                    return 2
                return base
            if sig == 0 and k == 1:
                return 2                                # [R,3^j,1] min(R)>=5
            return base
        if n4 >= 1 and n3 >= 1 and n2 == 0:              # [R,4,3^j,1]
            if n3 == 1 and len(R) >= 1:
                return 2 if k == k0 else base            # [..,4,3,1] census-fit
            if ks == '[4,4,3,1]':
                return 2 if (k % 2 != sig and k <= 5) else base
            if len(R) == 0 and n3 == 1 and n4 == 1:
                return base                              # [4,3,1] clean
            if sig == 0 and k == 1:
                return 2
            return base
        if n4 >= 1 and n2 == 1 and n3 == 0:              # [R,4^f,2,1]
            if ks == '[4,2,1]':
                return base                              # s=7 clean (census)
            if ks == '[4,4,2,1]':
                return 2 if (k == 2 or k == 4) else base  # s=11 exact
            if k == k0:
                return 2 if sig == 1 else flip
            return base
        if n4 >= 1 and n2 == 0 and n3 == 0:
            return base                                  # [R,4,1]: clean
        if n4 >= 2 and n3 == 0 and n2 == 0:
            return base                                  # [R,4,4,1]: clean
        return base

    # ---------- r = 2 ----------
    if r == 2:
        if len(Y) == 1:                                  # [m,1,1]
            m = Y[0]
            if m <= 5:
                return base
            return flip if (k % 2 != sig and k <= m - 5) else base
        n2 = sum(1 for y in Y if y == 2)
        n3 = sum(1 for y in Y if y == 3)
        n4 = sum(1 for y in Y if y == 4)
        R = [y for y in Y if y >= 5]
        k0 = 1 if sig == 0 else 2
        if len(R) == 0 and n2 == len(Y):                 # [2^j,1,1]
            j = n2
            if j == 3 and s == 8:
                return 1 if k == 2 else base
            if j == 4 and s == 10:
                return 1 if k == 5 else base
            if j == 5 and s == 12:
                return 1 if k == 8 else base
            if j == 6 and s == 14:
                return 2 if k == 11 else base
            return base
        if ks == '[4,2,1,1]':
            return 2 if k == 1 else base                 # s=8 exact
        if ks == '[4,3,1,1]':
            return 2 if k == 2 else base                 # s=9 exact
        if len(R) == 0 and n3 >= 1 and n4 == 0:          # [3^j,2^n2,1,1]
            if n2 == 0:
                j = n3
                if j == 2 and s == 8:
                    return 1 if k == 1 else base
                if j == 3 and s == 11:
                    return 0 if k == 5 else base
                if j == 4 and s == 14:
                    return 2 if (k == 1 or k == 9) else base
                if j == 6 and s == 20:
                    return 2 if k == 1 else base
                return base
            if n3 == 1:
                if n2 == 2 and s == 9:
                    return 0 if k == 3 else base
                if n2 == 3 and s == 11:
                    return 2 if k == 6 else base
                return base
            if n3 == 2:
                if n2 == 1 and s == 10:
                    return 1 if k == 4 else base
                if n2 == 2 and s == 12:
                    return 2 if k == 7 else base
                return base
            if n3 == 3:
                if n2 == 1 and s == 13:
                    return 2 if k == 8 else base
                return base
            return base
        # R nonempty
        a = R[0] if R else 0
        if n2 == 0 and n3 == 0 and n4 == 0:              # [a,b,...,1,1]
            if len(R) == 2:
                b = R[1]
                T = b - 2 if a % 2 == 1 else b - 3
                if k % 2 != sig and k <= T:
                    if k == T:
                        return 2 if a % 2 == 1 else flip
                    return flip
                return base
            if len(R) >= 3:                              # [..,c,1,1]: flip at k!≡σ k<=c-2, term2 iff (c+σ) odd
                c = R[-1]
                T = c - 2
                if k % 2 != sig and k <= T:
                    if k == T and (c + sig) % 2 == 1:
                        return 2
                    return flip
                return base
            return base
        if n3 >= 1 and n2 == 0:                          # [R,3^j,(4^i),1,1]
            if sig == 0 and k == 1:
                return 2
            return base
        if n4 >= 1 and n3 == 0 and n2 == 0:              # [R,4^j,1,1]
            if len(R) == 0 and n4 == 2 and s == 10:
                if k % 2 != sig and k <= 3:
                    return 2 if k == 3 else flip
                return base
            if k == k0:
                return 2 if sig == 1 else flip
            return base
        if n4 >= 1 and n3 >= 1 and n2 == 0:              # [R,4^i,3^j,1,1]
            if sig == 0 and k == 1:
                return 2
            return base
        return base

    # ---------- r = 3 ----------
    if r == 3:
        if len(Y) == 1:                                  # [m,1,1,1]
            m = Y[0]
            if m <= 4:
                return base
            return flip if (k % 2 == sig and k <= m - 5) else base
        n2 = sum(1 for y in Y if y == 2)
        n3 = sum(1 for y in Y if y == 3)
        n4 = sum(1 for y in Y if y == 4)
        R = [y for y in Y if y >= 5]
        if len(R) == 0 and n2 == len(Y):                 # [2^j,1,1,1]
            j = n2
            if j == 2 and s == 7:
                return 0 if k == 1 else base
            if j == 3 and s == 9:
                return 0 if k == 4 else base
            if j == 4 and s == 11:
                return 0 if k == 7 else base
            if j == 5 and s == 13:
                return 2 if k == 10 else base
            return base
        if len(R) == 0 and n3 == 1 and n2 == 1 and s == 8:
            return 1 if k == 2 else base
        if len(R) == 0 and n3 == 1 and n2 == 2 and s == 10:
            return 2 if k == 5 else base
        if len(R) == 0 and n3 == 2 and n2 == 1 and s == 11:
            return 2 if k == 6 else base
        if len(R) == 0 and n3 >= 2 and n4 == 0:         # [3^j,(2),1,1,1]
            j = n3
            if n2 == 0:
                if j == 2 and s == 9:
                    return 0 if k == 3 else base
                if j == 3 and s == 12:
                    return 2 if k == 7 else base
                if j == 4 and s == 15:
                    return 0 if k == 1 else base
                if j == 6 and s == 21:
                    return 0 if k == 1 else base
                return base
            return base
        if n2 == 0 and n3 == 0 and n4 == 0:              # [R,1^3] pure
            if len(R) == 2:                              # [a,b,1^3]: flip k≡σ k<=W
                b = R[1]
                W = b - 2 if (b + sig) % 2 == 0 else b - 3
                return flip if (k % 2 == sig and k <= W) else base
            if len(R) >= 3:                              # [..,c,1^3]: flip k≡σ k<=W
                c = R[-1]
                W = c - 1 if (c + sig) % 2 == 0 else c - 2
                return flip if (k % 2 == sig and k <= W) else base
            return base
        # R nonempty or 4s: [R,3^j,4^i,1,1,1]
        if n2 == 0 and n4 >= 1 and n3 == 0:              # [R,4^j,1^3]: flip k≡σ k<=2
            return flip if (k % 2 == sig and k <= 2) else base
        if n2 == 0 and n3 >= 1:                          # [R,3^j,(4^i),1^3]
            if sig == 1 and k == 1:
                return flip
            return base
        return base                                      # [R,2^j,1^3] etc: checker

    # ---------- r = 4 ----------
    if r == 4:
        if len(Y) == 1:                                  # [m,1,1,1,1]
            m = Y[0]
            if m == 3:
                return 0 if k == 1 else base             # [3,1^4]@7 census
            if m <= 5:
                return base
            return 2 if (k % 2 != sig and k <= m - 5) else base
        n2 = sum(1 for y in Y if y == 2)
        n3 = sum(1 for y in Y if y == 3)
        n4 = sum(1 for y in Y if y == 4)
        R = [y for y in Y if y >= 5]
        k0 = 1 if sig == 0 else 2
        if len(R) == 0 and n2 == len(Y):                 # [2^j,1^4]
            j = n2
            if j == 2 and s == 8:
                return flip if k == 3 else base
            if j == 3 and s == 10:
                return 2 if k == 1 else (flip if k == 6 else base)
            if j == 4 and s == 12:
                return 2 if (k == 1 or k == 9) else base
            if j == 5 and s == 14:
                return 2 if k == 1 else base
            if j >= 6:
                return 2 if k == 1 else base
            return base
        if len(R) == 0 and n3 == 1 and n2 == 0 and s == 7:
            return 0 if k == 1 else base
        if len(R) == 0 and n3 == 1 and n2 == 1 and s == 9:
            return 2 if k == 4 else base
        if len(R) == 0 and n3 >= 2 and n4 == 0:         # [3^j,2^n2,1^4]
            if n2 == 0:
                j = n3
                if j == 2 and s == 10:
                    return 2 if (k == 1 or k == 5) else base
                if j == 3 and s == 13:
                    return 2 if k == 2 else base
                if j == 4 and s == 16:
                    return 2 if (k == 1 or k == 3) else base
                if j == 5 and s == 19:
                    return 2 if k == 2 else base
                if j == 6 and s == 22:
                    return 2 if (k == 1 or k == 3) else base
                if j == 7 and s == 25:
                    return 2 if k == 2 else base
                return base
            return 2 if k == k0 else base                # [3^j,2^n2,1^4] n2>=1
        if len(R) == 0 and n4 >= 1 and n3 >= 2 and n2 == 0:  # [4^f,3^j,1^4] f>=1, j>=2
            if k == k0:
                return 2
            if sig == 0 and k == 3:
                return 2                                # j even (s even)
            return base
        if len(R) == 0 and n4 >= 2 and n2 == 0 and n3 == 0:  # [4^f,1^4] f>=2
            return 2 if (k % 2 != sig and k <= 4) else base
        # R nonempty
        a = R[0] if R else 0
        if n2 == 0 and n3 == 0 and n4 == 0:              # [R,1^4] pure: 2 at k!≡σ k<=min(R)
            if len(R) == 2:
                return 2 if (k % 2 != sig and k <= R[1]) else base
            if len(R) >= 3:
                return 2 if (k % 2 != sig and k <= R[-1]) else base
            return base
        if n2 == 0 and n3 >= 1:                          # [R,3^j,(4^i),1^4]
            if n3 == 1:
                return 2 if (k % 2 != sig and k <= 3 - sig) else base
            if len(R) == 1:
                return 2 if (k % 2 != sig and k <= 3 - sig) else base
            if sig == 1 and len(R) >= 2 and (R[0] >= 6 or n3 >= 3) and k == k0:
                return 2
            if sig == 0:
                return 2 if (k % 2 != sig and k <= 3) else base   # [a,b,3,3,1^4]
            return base
        if n2 == 0 and n4 >= 1 and n3 == 0:              # [R,4^j,1^4]: 2 at k!≡σ k<=4
            return 2 if (k % 2 != sig and k <= 4) else base
        if n2 >= 1 and n3 >= 1:                          # [R,3^j,2^n2,1^4]
            return 2 if k == k0 else base
        if n2 >= 1 and n3 == 0:                          # [R,2^j,(4^i),1^4]
            return 2 if k == k0 else base
        return base

    # ---------- r >= 5 ----------
    if r >= 5:
        n2 = sum(1 for y in Y if y == 2)
        n3 = sum(1 for y in Y if y == 3)
        n4 = sum(1 for y in Y if y == 4)
        R = [y for y in Y if y >= 5]
        k0 = 1 if sig == 0 else 2
        if len(R) == 0 and n2 == len(Y):                 # [2^j,1^r]
            j = n2
            if r == 5:
                if j == 1 and s == 7:
                    return 0 if k == 2 else base
                if j == 2 and s == 9:
                    return 0 if (k == 1 or k == 5) else base
                if j == 3 and s == 11:
                    return 2 if k == 8 else base
                return base                              # j>=4: sigma=1 clean
            if r == 6:
                if j == 1 and s == 8:
                    return flip if k == 4 else base
                if j == 2 and s == 10:
                    return 2 if (k == 3 or k == 7) else base
                if j >= 3:
                    return 2 if (k == 1 and sig == 0) else base
                return base
            if r >= 7:                                   # [2^j,1^r] r>=7: j-regime
                if j == 1:
                    if sig == 0:
                        return 2 if k == 1 else (1 if k == 4 else base)
                    return flip if k == 2 else (2 if k == 6 else base)
                if j == 2:
                    if sig == 0:
                        return 2 if k == 3 else base
                    return flip if k == 1 else base
                return 2 if (k == 1 and sig == 0) else base   # j>=3
            return base
        if len(Y) == 1 and Y[0] == 3:                    # [3,1^r] r>=5
            if k == 1:
                return 0
            if sig == 0 and k == 3:
                return 2
            return base
        if sig == 0 and k == 1 and len(Y) > 0:
            return 2                                      # mixed [R,3^j,4^i,2^j,1^r]
        return base                                      # rest: checker

    return base