#!/usr/bin/env python3
"""Rmap.py - CONJECTURED COMPLETE CLOSED FORM for the twelve-pile family
R_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1,1,1,1), y), diagonal coords w = R - z (K3745 candidate).
j=10 step of the reference-row tower: (n,1^{j+1}), j=10.

Engine semantics (pin 447f639d) for X = (n,1^11):
  - stone removal from pile n (n>=2): child (n-1,1^11) at (R-1, z) -> R_{w-1}(n-1, y)
  - removal of a 1-pile:             child (n,1^10) at (R-1, z+1) -> Q_{w-2}(n, y+1)
    (Q = K3744 eleven-pile closed form, proved)
  - z-hand (y>=1):                   1 ^ R_w(n, y-1)

COMPLETE MAP (observed n<=26, -4<=w<=70, y<=150; to be proved by saturated
finite case verification + strong induction on R):

Let [n even] = 1 - n mod 2, B(n) = n + 11 + [n even], R = y + w.
SAT(B') denotes 2[R odd] if R < B' else [n even].

EXCEPTIONS (52 small-n breaks, all n<=11):
  (1,3): C(0)
  (1,5): Ones(10,0)
  (1,7): C(0)
  (1,9): Ones(8,0)
  (1,11): C(0)
  (1,13): Ones(6,0)
  (1,17): Ones(4,0)
  (1,21): Ones(2,0)
  (2,4): C(1)
  (2,6): Zeros(9,1)
  (2,8): C(1)
  (2,10): Zeros(7,1)
  (2,12): C(1)
  (2,14): Zeros(5,1)
  (2,18): Zeros(3,1)
  (2,22): SAT(24)
  (3,5): SAT(B(3))
  (3,7): Ones(8,0)
  (3,9): C(0)
  (3,11): Ones(6,0)
  (3,13): C(0)
  (3,15): Ones(4,0)
  (3,19): Ones(2,0)
  (3,23): SAT(24)
  (4,10): C(1)
  (4,12): Zeros(5,1)
  (4,14): C(1)
  (4,16): Zeros(3,1)
  (4,20): SAT(22)
  (5,11): C(0)
  (5,13): Ones(6,0)
  (5,15): C(0)
  (5,17): Ones(4,0)
  (5,21): Ones(2,0)
  (6,12): C(1)
  (6,14): Zeros(5,1)
  (6,16): C(1)
  (6,18): Zeros(3,1)
  (6,22): SAT(24)
  (7,13): SAT(B(7))
  (7,15): Ones(4,0)
  (7,17): C(0)
  (7,19): Ones(2,0)
  (7,23): SAT(24)
  (8,18): C(1)
  (8,20): SAT(22)
  (9,19): C(0)
  (9,21): Ones(2,0)
  (10,20): C(1)
  (10,22): SAT(24)
  (11,21): SAT(22)
  (11,23): SAT(24)

(A) w <= 0 or w in {2,3,4,6,7,8,10,11,12,14,15,16,18,19,20,22,23}   ["SAT law"]:
      R = SAT(B(n)) = 2[R odd] if R < B(n) else [n even]
(B) w in {1,5,9,13,17,21}  ["special 1 mod 4", w = 1+4i, i=0..5]:
      n even: R = 1
      n odd:  R = Ones(n+11-4i, 0)
(E) n even (n = j mod 2 -> Zeros type, ODD w), w >= 25, w odd:
      odd w, 25 <= w <= n+11: R = 0 (y<=n-13) / 2 (y=n-12) / 1 (y>=n-11)   [Zeros(n-12,1)]
      w = n+13:              R = 0 (y<=n-15) / 2 (y=n-14) / 1 (y>=n-13)  [Zeros(n-14,1)]
      w = n+15:              R = 0 (y<=n-17) / 2 (y=n-16) / 1 (y>=n-15)  [Zeros(n-16,1)]
      w = n+17:              R = 0 (y<=n-19) / 2 (y=n-18) / 1 (y>=n-17)  [Zeros(n-18,1)]
      w = n+19:              R = 0 (y<=n-21) / 2 (y=n-20) / 1 (y>=n-19)  [Zeros(n-20,1)]
      w = n+21:              R = 0 (y<=n-23) / 2 (y=n-22) / 1 (y>=n-21)  [Zeros(n-22,1)]
      otherwise (odd w > n+21, even w >= 24): R = 1
(F) n odd (n !≡ j(2) -> Ones type, EVEN w), w >= 24, w even:
      even w, 24 <= w <= n+11: R = 1 (y<=n-13) / 2 (y=n-12) / 0 (y>=n-11)   [Ones(n-12,0)]
      w = n+13:               R = 1 (y<=n-15) / 2 (y=n-14) / 0 (y>=n-13)  [Ones(n-14,0)]
      w = n+15:               R = 1 (y<=n-17) / 2 (y=n-16) / 0 (y>=n-15)  [Ones(n-16,0)]
      w = n+17:               R = 1 (y<=n-19) / 2 (y=n-18) / 0 (y>=n-17)  [Ones(n-18,0)]
      w = n+19:               R = 1 (y<=n-21) / 2 (y=n-20) / 0 (y>=n-19)  [Ones(n-20,0)]
      w = n+21:               R = 1 (y<=n-23) / 2 (y=n-22) / 0 (y>=n-21)  [Ones(n-22,0)]
      otherwise (even w > n+21, odd w >= 25): R = 0

Degenerate Ones/Zeros with negative k collapse to the constant tail and
reproduce the small-n constants. Base R=0: falls in (A) SAT with R=0 < B(n)
-> 0 = H(0,X,z). Consistent.

Meta-conjecture checks at j=10 (tower (n,1^(j+1))):
  B_j(n) = n+j+1+[n=j mod 2] -> n+11+[n even] CONFIRMED;
  SAT band {2,3,4} u ({6..2j+3} minus 1 mod 4) = {2,3,4,6,7,8,10,11,12,14,15,16,18,19,20,22,23} CONFIRMED;
  special w = 1 mod 4 below plateau start (2j+4=24) -> {1,5,9,13,17,21} CONFIRMED
  (same set as j=9: 2j+3=23 is 3 mod 4, next 1 mod 4 is 25 >= 24);
  staircase typing n≡j(2) -> Zeros(k,1), n!≡j(2) -> Ones(k,0) CONFIRMED;
  staircase rows sit at w !≡ n (mod 2) (as at j=8, j=9);
  plateau k = n-2*ceil((j+1)/2) = n-12, from w = 2j+4/2j+5 (24 even / 25 odd)
  up to n+2*floor(j/2)+1 = n+11 CONFIRMED;
  steps floor((j+1)/2) = 5 (n-14..n-22 at w = n+13..n+21) CONFIRMED;
  stabilization w >= n+2j+2 = n+22 CONFIRMED; stable value [n = j mod 2] = [n even] CONFIRMED.
  Exception count R:52 (F:3, G:6, I:13, J:10, L:16, M:23, N:26, P:32, Q:41, R:52).
  New at j=10: SAT(2j+4)=SAT(24) echo rows at (n,w)=(2,3,6,7,10,11 mod-cycle, w=22/23)
  and SAT(2j+2)=SAT(22) rows at (4,20),(8,20),(11,21).

Engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d).
Finite verification windows only; no 11x11 claim; verdicts untouched.
"""


def R_pred(w, n, y):
    """Twelve-pile closed form: H(y+w, (n,1,1,1,1,1,1,1,1,1,1,1), y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    c = 1 - n % 2              # [n even] = stable value / SAT tail
    B = n + 11 + c
    # exceptions
    if n == 1 and w == 3:
        return 0                                              # C(0)
    if n == 1 and w == 5:
        return 1 if y <= 9 else (2 if y == 10 else 0)          # Ones(10,0)
    if n == 1 and w == 7:
        return 0                                              # C(0)
    if n == 1 and w == 9:
        return 1 if y <= 7 else (2 if y == 8 else 0)          # Ones(8,0)
    if n == 1 and w == 11:
        return 0                                              # C(0)
    if n == 1 and w == 13:
        return 1 if y <= 5 else (2 if y == 6 else 0)          # Ones(6,0)
    if n == 1 and w == 17:
        return 1 if y <= 3 else (2 if y == 4 else 0)          # Ones(4,0)
    if n == 1 and w == 21:
        return 1 if y <= 1 else (2 if y == 2 else 0)          # Ones(2,0)
    if n == 2 and w == 4:
        return 1                                              # C(1)
    if n == 2 and w == 6:
        return 0 if y <= 8 else (2 if y == 9 else 1)          # Zeros(9,1)
    if n == 2 and w == 8:
        return 1                                              # C(1)
    if n == 2 and w == 10:
        return 0 if y <= 6 else (2 if y == 7 else 1)          # Zeros(7,1)
    if n == 2 and w == 12:
        return 1                                              # C(1)
    if n == 2 and w == 14:
        return 0 if y <= 4 else (2 if y == 5 else 1)          # Zeros(5,1)
    if n == 2 and w == 18:
        return 0 if y <= 2 else (2 if y == 3 else 1)          # Zeros(3,1)
    if n == 2 and w == 22:
        return 2 * (R % 2) if R < 24 else c                    # SAT(24)
    if n == 3 and w == 5:
        return 2 * (R % 2) if R < B else c                    # SAT(B(3))
    if n == 3 and w == 7:
        return 1 if y <= 7 else (2 if y == 8 else 0)          # Ones(8,0)
    if n == 3 and w == 9:
        return 0                                              # C(0)
    if n == 3 and w == 11:
        return 1 if y <= 5 else (2 if y == 6 else 0)          # Ones(6,0)
    if n == 3 and w == 13:
        return 0                                              # C(0)
    if n == 3 and w == 15:
        return 1 if y <= 3 else (2 if y == 4 else 0)          # Ones(4,0)
    if n == 3 and w == 19:
        return 1 if y <= 1 else (2 if y == 2 else 0)          # Ones(2,0)
    if n == 3 and w == 23:
        return 2 * (R % 2) if R < 24 else c                    # SAT(24)
    if n == 4 and w == 10:
        return 1                                              # C(1)
    if n == 4 and w == 12:
        return 0 if y <= 4 else (2 if y == 5 else 1)          # Zeros(5,1)
    if n == 4 and w == 14:
        return 1                                              # C(1)
    if n == 4 and w == 16:
        return 0 if y <= 2 else (2 if y == 3 else 1)          # Zeros(3,1)
    if n == 4 and w == 20:
        return 2 * (R % 2) if R < 22 else c                    # SAT(22)
    if n == 5 and w == 11:
        return 0                                              # C(0)
    if n == 5 and w == 13:
        return 1 if y <= 5 else (2 if y == 6 else 0)          # Ones(6,0)
    if n == 5 and w == 15:
        return 0                                              # C(0)
    if n == 5 and w == 17:
        return 1 if y <= 3 else (2 if y == 4 else 0)          # Ones(4,0)
    if n == 5 and w == 21:
        return 1 if y <= 1 else (2 if y == 2 else 0)          # Ones(2,0)
    if n == 6 and w == 12:
        return 1                                              # C(1)
    if n == 6 and w == 14:
        return 0 if y <= 4 else (2 if y == 5 else 1)          # Zeros(5,1)
    if n == 6 and w == 16:
        return 1                                              # C(1)
    if n == 6 and w == 18:
        return 0 if y <= 2 else (2 if y == 3 else 1)          # Zeros(3,1)
    if n == 6 and w == 22:
        return 2 * (R % 2) if R < 24 else c                    # SAT(24)
    if n == 7 and w == 13:
        return 2 * (R % 2) if R < B else c                    # SAT(B(7))
    if n == 7 and w == 15:
        return 1 if y <= 3 else (2 if y == 4 else 0)          # Ones(4,0)
    if n == 7 and w == 17:
        return 0                                              # C(0)
    if n == 7 and w == 19:
        return 1 if y <= 1 else (2 if y == 2 else 0)          # Ones(2,0)
    if n == 7 and w == 23:
        return 2 * (R % 2) if R < 24 else c                    # SAT(24)
    if n == 8 and w == 18:
        return 1                                              # C(1)
    if n == 8 and w == 20:
        return 2 * (R % 2) if R < 22 else c                    # SAT(22)
    if n == 9 and w == 19:
        return 0                                              # C(0)
    if n == 9 and w == 21:
        return 1 if y <= 1 else (2 if y == 2 else 0)          # Ones(2,0)
    if n == 10 and w == 20:
        return 1                                              # C(1)
    if n == 10 and w == 22:
        return 2 * (R % 2) if R < 24 else c                    # SAT(24)
    if n == 11 and w == 21:
        return 2 * (R % 2) if R < 22 else c                    # SAT(22)
    if n == 11 and w == 23:
        return 2 * (R % 2) if R < 24 else c                    # SAT(24)
    # (A) SAT region
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16, 18, 19, 20, 22, 23):
        return 2 * (R % 2) if R < B else c
    # (B) special w = 1 mod 4
    if w in (1, 5, 9, 13, 17, 21):
        if n % 2 == 0:
            return 1
        k = n + 11 - 4 * ((w - 1) // 4)     # n+11, n+7, n+3, n-1, n-5, n-9
        if y <= k - 1:
            return 1
        if y == k:
            return 2
        return 0                           # degenerate k<0 -> constant 0
    # (E) n even: Zeros type on odd w
    if n % 2 == 0:
        if w >= 25 and w % 2 == 1:
            if w <= n + 11:
                if y <= n - 13:
                    return 0
                if y == n - 12:
                    return 2
                return 1
            if w == n + 13:
                if y <= n - 15:
                    return 0
                if y == n - 14:
                    return 2
                return 1
            if w == n + 15:
                if y <= n - 17:
                    return 0
                if y == n - 16:
                    return 2
                return 1
            if w == n + 17:
                if y <= n - 19:
                    return 0
                if y == n - 18:
                    return 2
                return 1
            if w == n + 19:
                if y <= n - 21:
                    return 0
                if y == n - 20:
                    return 2
                return 1
            if w == n + 21:
                if y <= n - 23:
                    return 0
                if y == n - 22:
                    return 2
                return 1
        return 1
    # (F) n odd: Ones type on even w
    else:
        if w >= 24 and w % 2 == 0:
            if w <= n + 11:
                if y <= n - 13:
                    return 1
                if y == n - 12:
                    return 2
                return 0
            if w == n + 13:
                if y <= n - 15:
                    return 1
                if y == n - 14:
                    return 2
                return 0
            if w == n + 15:
                if y <= n - 17:
                    return 1
                if y == n - 16:
                    return 2
                return 0
            if w == n + 17:
                if y <= n - 19:
                    return 1
                if y == n - 18:
                    return 2
                return 0
            if w == n + 19:
                if y <= n - 21:
                    return 1
                if y == n - 20:
                    return 2
                return 0
            if w == n + 21:
                if y <= n - 23:
                    return 1
                if y == n - 22:
                    return 2
                return 0
        return 0


def R_path(w, n, y):
    """R_pred with decision-path trace. Returns (value, path)."""
    R = y + w
    if R < 0:
        return None, ("R<0",)
    c = 1 - n % 2
    B = n + 11 + c
    exc = {           (1, 3): "C0",
           (1, 5): "O10",
           (1, 7): "C0",
           (1, 9): "O8",
           (1, 11): "C0",
           (1, 13): "O6",
           (1, 17): "O4",
           (1, 21): "O2",
           (2, 4): "C1",
           (2, 6): "Z9",
           (2, 8): "C1",
           (2, 10): "Z7",
           (2, 12): "C1",
           (2, 14): "Z5",
           (2, 18): "Z3",
           (2, 22): "SAT24",
           (3, 5): "SATB",
           (3, 7): "O8",
           (3, 9): "C0",
           (3, 11): "O6",
           (3, 13): "C0",
           (3, 15): "O4",
           (3, 19): "O2",
           (3, 23): "SAT24",
           (4, 10): "C1",
           (4, 12): "Z5",
           (4, 14): "C1",
           (4, 16): "Z3",
           (4, 20): "SAT22",
           (5, 11): "C0",
           (5, 13): "O6",
           (5, 15): "C0",
           (5, 17): "O4",
           (5, 21): "O2",
           (6, 12): "C1",
           (6, 14): "Z5",
           (6, 16): "C1",
           (6, 18): "Z3",
           (6, 22): "SAT24",
           (7, 13): "SATB",
           (7, 15): "O4",
           (7, 17): "C0",
           (7, 19): "O2",
           (7, 23): "SAT24",
           (8, 18): "C1",
           (8, 20): "SAT22",
           (9, 19): "C0",
           (9, 21): "O2",
           (10, 20): "C1",
           (10, 22): "SAT24",
           (11, 21): "SAT22",
           (11, 23): "SAT24"}
    if (n, w) in exc:
        return R_pred(w, n, y), ("X", exc[(n, w)])
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16, 18, 19, 20, 22, 23):
        if R < B:
            return 2 * (R % 2), ("A", "ramp")
        return c, ("A", "tail")
    if w in (1, 5, 9, 13, 17, 21):
        if n % 2 == 0:
            return 1, ("B", "even")
        k = n + 11 - 4 * ((w - 1) // 4)
        if y <= k - 1:
            return 1, ("B", "odd", "y<k")
        if y == k:
            return 2, ("B", "odd", "y=k")
        return 0, ("B", "odd", "y>k")
    if n % 2 == 0:
        if w >= 25 and w % 2 == 1:
            if w <= n + 11:
                if y <= n - 13:
                    return 0, ("E", "Z12", "y<=n-13")
                if y == n - 12:
                    return 2, ("E", "Z12", "y=n-12")
                return 1, ("E", "Z12", "y>=n-11")
            if w == n + 13:
                if y <= n - 15:
                    return 0, ("E", "Z14", "y<=n-15")
                if y == n - 14:
                    return 2, ("E", "Z14", "y=n-14")
                return 1, ("E", "Z14", "y>=n-13")
            if w == n + 15:
                if y <= n - 17:
                    return 0, ("E", "Z16", "y<=n-17")
                if y == n - 16:
                    return 2, ("E", "Z16", "y=n-16")
                return 1, ("E", "Z16", "y>=n-15")
            if w == n + 17:
                if y <= n - 19:
                    return 0, ("E", "Z18", "y<=n-19")
                if y == n - 18:
                    return 2, ("E", "Z18", "y=n-18")
                return 1, ("E", "Z18", "y>=n-17")
            if w == n + 19:
                if y <= n - 21:
                    return 0, ("E", "Z20", "y<=n-21")
                if y == n - 20:
                    return 2, ("E", "Z20", "y=n-20")
                return 1, ("E", "Z20", "y>=n-19")
            if w == n + 21:
                if y <= n - 23:
                    return 0, ("E", "Z22", "y<=n-23")
                if y == n - 22:
                    return 2, ("E", "Z22", "y=n-22")
                return 1, ("E", "Z22", "y>=n-21")
        return 1, ("E", "else",)
    else:
        if w >= 24 and w % 2 == 0:
            if w <= n + 11:
                if y <= n - 13:
                    return 1, ("F", "O12", "y<=n-13")
                if y == n - 12:
                    return 2, ("F", "O12", "y=n-12")
                return 0, ("F", "O12", "y>=n-11")
            if w == n + 13:
                if y <= n - 15:
                    return 1, ("F", "O14", "y<=n-15")
                if y == n - 14:
                    return 2, ("F", "O14", "y=n-14")
                return 0, ("F", "O14", "y>=n-13")
            if w == n + 15:
                if y <= n - 17:
                    return 1, ("F", "O16", "y<=n-17")
                if y == n - 16:
                    return 2, ("F", "O16", "y=n-16")
                return 0, ("F", "O16", "y>=n-15")
            if w == n + 17:
                if y <= n - 19:
                    return 1, ("F", "O18", "y<=n-19")
                if y == n - 18:
                    return 2, ("F", "O18", "y=n-18")
                return 0, ("F", "O18", "y>=n-17")
            if w == n + 19:
                if y <= n - 21:
                    return 1, ("F", "O20", "y<=n-21")
                if y == n - 20:
                    return 2, ("F", "O20", "y=n-20")
                return 0, ("F", "O20", "y>=n-19")
            if w == n + 21:
                if y <= n - 23:
                    return 1, ("F", "O22", "y<=n-23")
                if y == n - 22:
                    return 2, ("F", "O22", "y=n-22")
                return 0, ("F", "O22", "y>=n-21")
        return 0, ("F", "else",)
