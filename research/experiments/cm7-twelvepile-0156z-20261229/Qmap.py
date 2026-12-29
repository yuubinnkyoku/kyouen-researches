#!/usr/bin/env python3
"""Qmap.py - CONJECTURED COMPLETE CLOSED FORM for the eleven-pile family
Q_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1,1,1), y), diagonal coords w = R - z (K3744 candidate).
j=9 step of the reference-row tower: (n,1^{j+1}), j=9.

Engine semantics (pin 447f639d) for X = (n,1^10):
  - stone removal from pile n (n>=2): child (n-1,1^10) at (R-1, z) -> Q_{w-1}(n-1, y)
  - removal of a 1-pile:             child (n,1^9)  at (R-1, z+1) -> P_{w-2}(n, y+1)
    (P = K3743 ten-pile closed form, proved)
  - z-hand (y>=1):                   1 ^ Q_w(n, y-1)

COMPLETE MAP (observed n<=22, -4<=w<=60, y<=150; to be proved by saturated
finite case verification + strong induction on R):

Let [n odd] = n mod 2, B(n) = n + 10 + [n odd], R = y + w.
SAT(B') denotes 2[R odd] if R < B' else [n odd].

EXCEPTIONS (41 small-n breaks, all n<=11):
  (1,3): Zeros(10,1)
  (1,7): Zeros(8,1)
  (1,11): Zeros(6,1)
  (1,15): Zeros(4,1)
  (1,19): Zeros(2,1)
  (2,4): Ones(9,0)
  (2,6): C(0)
  (2,8): Ones(7,0)
  (2,10): C(0)
  (2,12): Ones(5,0)
  (2,13): C(0)
  (2,16): Ones(3,0)
  (2,20): Ones(1,0)
  (3,5): SAT(B(3))
  (3,7): C(1)
  (3,9): Zeros(6,1)
  (3,11): C(1)
  (3,13): Zeros(4,1)
  (3,17): Zeros(2,1)
  (3,21): SAT(22)
  (4,10): Ones(5,0)
  (4,12): C(0)
  (4,14): Ones(3,0)
  (4,18): Ones(1,0)
  (5,11): Zeros(6,1)
  (5,15): Zeros(4,1)
  (5,19): Zeros(2,1)
  (6,12): Ones(5,0)
  (6,14): C(0)
  (6,16): Ones(3,0)
  (6,17): C(0)
  (6,20): Ones(1,0)
  (7,13): SAT(B(7))
  (7,15): C(1)
  (7,17): Zeros(2,1)
  (7,21): SAT(22)
  (8,18): Ones(1,0)
  (9,19): Zeros(2,1)
  (10,20): Ones(1,0)
  (10,21): C(0)
  (11,21): SAT(22)

(A) w <= 0 or w in {2,3,4,6,7,8,10,11,12,14,15,16,18,19,20}   ["SAT law"]:
      Q = SAT(B(n)) = 2[R odd] if R < B(n) else [n odd]
(B) w in {1,5,9,13,17,21}  ["special 1 mod 4", w = 1+4i, i=0..5]:
      n odd:  Q = 1
      n even: Q = Ones(n+10-4i, 0)
(E) n odd (n = j mod 2 -> Zeros type, even w), w >= 22:
      even w, 22 <= w <= n+9:  Q = 0 (y<=n-11) / 2 (y=n-10) / 1 (y>=n-9)   [Zeros(n-10,1)]
      w = n+11:                Q = 0 (y<=n-13) / 2 (y=n-12) / 1 (y>=n-11)  [Zeros(n-12,1)]
      w = n+13:                Q = 0 (y<=n-15) / 2 (y=n-14) / 1 (y>=n-13)  [Zeros(n-14,1)]
      w = n+15:                Q = 0 (y<=n-17) / 2 (y=n-16) / 1 (y>=n-15)  [Zeros(n-16,1)]
      w = n+17:                Q = 0 (y<=n-19) / 2 (y=n-18) / 1 (y>=n-17)  [Zeros(n-18,1)]
      w = n+19:                Q = 0 (y<=n-21) / 2 (y=n-20) / 1 (y>=n-19)  [Zeros(n-20,1)]
      otherwise:               Q = 1
(F) n even (n !≡ j(2) -> Ones type, odd w), w >= 23:
      odd w, 23 <= w <= n+9:   Q = 1 (y<=n-11) / 2 (y=n-10) / 0 (y>=n-9)   [Ones(n-10,0)]
      w = n+11:                Q = 1 (y<=n-13) / 2 (y=n-12) / 0 (y>=n-11)  [Ones(n-12,0)]
      w = n+13:                Q = 1 (y<=n-15) / 2 (y=n-14) / 0 (y>=n-13)  [Ones(n-14,0)]
      w = n+15:                Q = 1 (y<=n-17) / 2 (y=n-16) / 0 (y>=n-15)  [Ones(n-16,0)]
      w = n+17:                Q = 1 (y<=n-19) / 2 (y=n-18) / 0 (y>=n-17)  [Ones(n-18,0)]
      w = n+19:                Q = 1 (y<=n-21) / 2 (y=n-20) / 0 (y>=n-19)  [Ones(n-20,0)]
      otherwise:               Q = 0

Degenerate Ones/Zeros with negative k collapse to the constant tail and
reproduce the small-n constants. Base R=0: falls in (A) SAT with R=0 < B(n)
-> 0 = H(0,X,z). Consistent.

Meta-conjecture checks at j=9 (tower (n,1^(j+1))):
  B_j(n) = n+j+1+[n=j mod 2] -> n+10+[n odd] CONFIRMED;
  SAT band {2,3,4} u ({6..2j+3} minus 1 mod 4) = {2,3,4,6,7,8,10,11,12,14,15,16,18,19,20} CONFIRMED;
  special w = 1 mod 4 below plateau start (2j+4=22) -> {1,5,9,13,17,21} CONFIRMED
  (w=21=2j+3 is special; its Ones(n-10,0) value coincides with the plateau
  value, as at j=7 w=17);
  staircase typing n≡j(2) -> Zeros(k,1), n!≡j(2) -> Ones(k,0) CONFIRMED;
  plateau k = n-2*ceil((j+1)/2) = n-10 at 2j+4=22 <= w <= n+2*floor(j/2)+1 = n+9 CONFIRMED;
  steps floor((j+1)/2) = 5 (n-12..n-20 at w = n+11..n+19) CONFIRMED;
  stabilization w >= n+2j+2 = n+20 CONFIRMED; stable value [n = j mod 2] = [n odd] CONFIRMED.
  Exception count Q:41 (F:3, G:6, I:13, J:10, L:16, M:23, N:26, P:32, Q:41).

Engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d).
Finite verification windows only; no 11x11 claim; verdicts untouched.
"""


def Q_pred(w, n, y):
    """Eleven-pile closed form: H(y+w, (n,1,1,1,1,1,1,1,1,1,1), y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    c = n % 2                 # [n odd] = stable value / SAT tail
    B = n + 10 + c
    # exceptions
    if n == 1 and w == 3:
        return 0 if y <= 9 else (2 if y == 10 else 1)          # Zeros(10,1)
    if n == 1 and w == 7:
        return 0 if y <= 7 else (2 if y == 8 else 1)          # Zeros(8,1)
    if n == 1 and w == 11:
        return 0 if y <= 5 else (2 if y == 6 else 1)          # Zeros(6,1)
    if n == 1 and w == 15:
        return 0 if y <= 3 else (2 if y == 4 else 1)          # Zeros(4,1)
    if n == 1 and w == 19:
        return 0 if y <= 1 else (2 if y == 2 else 1)          # Zeros(2,1)
    if n == 2 and w == 4:
        return 1 if y <= 8 else (2 if y == 9 else 0)          # Ones(9,0)
    if n == 2 and w == 6:
        return 0                                              # C(0)
    if n == 2 and w == 8:
        return 1 if y <= 6 else (2 if y == 7 else 0)          # Ones(7,0)
    if n == 2 and w == 10:
        return 0                                              # C(0)
    if n == 2 and w == 12:
        return 1 if y <= 4 else (2 if y == 5 else 0)          # Ones(5,0)
    if n == 2 and w == 13:
        return 0                                              # C(0)
    if n == 2 and w == 16:
        return 1 if y <= 2 else (2 if y == 3 else 0)          # Ones(3,0)
    if n == 2 and w == 20:
        return 1 if y <= 0 else (2 if y == 1 else 0)          # Ones(1,0)
    if n == 3 and w == 5:
        return 2 * (R % 2) if R < B else c                    # SAT(B(3))
    if n == 3 and w == 7:
        return 1                                              # C(1)
    if n == 3 and w == 9:
        return 0 if y <= 5 else (2 if y == 6 else 1)          # Zeros(6,1)
    if n == 3 and w == 11:
        return 1                                              # C(1)
    if n == 3 and w == 13:
        return 0 if y <= 3 else (2 if y == 4 else 1)          # Zeros(4,1)
    if n == 3 and w == 17:
        return 0 if y <= 1 else (2 if y == 2 else 1)          # Zeros(2,1)
    if n == 3 and w == 21:
        return 2 * (R % 2) if R < 22 else c                    # SAT(22)
    if n == 4 and w == 10:
        return 1 if y <= 4 else (2 if y == 5 else 0)          # Ones(5,0)
    if n == 4 and w == 12:
        return 0                                              # C(0)
    if n == 4 and w == 14:
        return 1 if y <= 2 else (2 if y == 3 else 0)          # Ones(3,0)
    if n == 4 and w == 18:
        return 1 if y <= 0 else (2 if y == 1 else 0)          # Ones(1,0)
    if n == 5 and w == 11:
        return 0 if y <= 5 else (2 if y == 6 else 1)          # Zeros(6,1)
    if n == 5 and w == 15:
        return 0 if y <= 3 else (2 if y == 4 else 1)          # Zeros(4,1)
    if n == 5 and w == 19:
        return 0 if y <= 1 else (2 if y == 2 else 1)          # Zeros(2,1)
    if n == 6 and w == 12:
        return 1 if y <= 4 else (2 if y == 5 else 0)          # Ones(5,0)
    if n == 6 and w == 14:
        return 0                                              # C(0)
    if n == 6 and w == 16:
        return 1 if y <= 2 else (2 if y == 3 else 0)          # Ones(3,0)
    if n == 6 and w == 17:
        return 0                                              # C(0)
    if n == 6 and w == 20:
        return 1 if y <= 0 else (2 if y == 1 else 0)          # Ones(1,0)
    if n == 7 and w == 13:
        return 2 * (R % 2) if R < B else c                    # SAT(B(7))
    if n == 7 and w == 15:
        return 1                                              # C(1)
    if n == 7 and w == 17:
        return 0 if y <= 1 else (2 if y == 2 else 1)          # Zeros(2,1)
    if n == 7 and w == 21:
        return 2 * (R % 2) if R < 22 else c                    # SAT(22)
    if n == 8 and w == 18:
        return 1 if y <= 0 else (2 if y == 1 else 0)          # Ones(1,0)
    if n == 9 and w == 19:
        return 0 if y <= 1 else (2 if y == 2 else 1)          # Zeros(2,1)
    if n == 10 and w == 20:
        return 1 if y <= 0 else (2 if y == 1 else 0)          # Ones(1,0)
    if n == 10 and w == 21:
        return 0                                              # C(0)
    if n == 11 and w == 21:
        return 2 * (R % 2) if R < 22 else c                    # SAT(22)
    # (A) SAT region
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16, 18, 19, 20):
        return 2 * (R % 2) if R < B else c
    # (B) special w = 1 mod 4
    if w in (1, 5, 9, 13, 17, 21):
        if n % 2 == 1:
            return 1
        k = n + 10 - 4 * ((w - 1) // 4)     # n+10, n+6, n+2, n-2, n-6, n-10
        if y <= k - 1:
            return 1
        if y == k:
            return 2
        return 0                           # degenerate k<0 -> constant 0
    # (E) n odd: Zeros type on even w
    if n % 2 == 1:
        if w >= 22:
            if w % 2 == 0 and w <= n + 9:
                if y <= n - 11:
                    return 0
                if y == n - 10:
                    return 2
                return 1
            if w == n + 11:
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
        return 1
    # (F) n even: Ones type on odd w
    else:
        if w >= 23:
            if w % 2 == 1 and w <= n + 9:
                if y <= n - 11:
                    return 1
                if y == n - 10:
                    return 2
                return 0
            if w == n + 11:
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
        return 0


def Q_path(w, n, y):
    """Q_pred with decision-path trace. Returns (value, path)."""
    R = y + w
    if R < 0:
        return None, ("R<0",)
    c = n % 2
    B = n + 10 + c
    exc = {           (1, 3): "Z10",
           (1, 7): "Z8",
           (1, 11): "Z6",
           (1, 15): "Z4",
           (1, 19): "Z2",
           (2, 4): "O9",
           (2, 6): "C0",
           (2, 8): "O7",
           (2, 10): "C0",
           (2, 12): "O5",
           (2, 13): "C0",
           (2, 16): "O3",
           (2, 20): "O1",
           (3, 5): "SATB",
           (3, 7): "C1",
           (3, 9): "Z6",
           (3, 11): "C1",
           (3, 13): "Z4",
           (3, 17): "Z2",
           (3, 21): "SAT22",
           (4, 10): "O5",
           (4, 12): "C0",
           (4, 14): "O3",
           (4, 18): "O1",
           (5, 11): "Z6",
           (5, 15): "Z4",
           (5, 19): "Z2",
           (6, 12): "O5",
           (6, 14): "C0",
           (6, 16): "O3",
           (6, 17): "C0",
           (6, 20): "O1",
           (7, 13): "SATB",
           (7, 15): "C1",
           (7, 17): "Z2",
           (7, 21): "SAT22",
           (8, 18): "O1",
           (9, 19): "Z2",
           (10, 20): "O1",
           (10, 21): "C0",
           (11, 21): "SAT22"}
    if (n, w) in exc:
        return Q_pred(w, n, y), ("X", exc[(n, w)])
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16, 18, 19, 20):
        if R < B:
            return 2 * (R % 2), ("A", "ramp")
        return c, ("A", "tail")
    if w in (1, 5, 9, 13, 17, 21):
        if n % 2 == 1:
            return 1, ("B", "odd")
        k = n + 10 - 4 * ((w - 1) // 4)
        if y <= k - 1:
            return 1, ("B", "even", "y<k")
        if y == k:
            return 2, ("B", "even", "y=k")
        return 0, ("B", "even", "y>k")
    if n % 2 == 1:
        if w >= 22:
            if w % 2 == 0 and w <= n + 9:
                if y <= n - 11:
                    return 0, ("E", "Z10", "y<=n-11")
                if y == n - 10:
                    return 2, ("E", "Z10", "y=n-10")
                return 1, ("E", "Z10", "y>=n-9")
            if w == n + 11:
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
        return 1, ("E", "else",)
    else:
        if w >= 23:
            if w % 2 == 1 and w <= n + 9:
                if y <= n - 11:
                    return 1, ("F", "O10", "y<=n-11")
                if y == n - 10:
                    return 2, ("F", "O10", "y=n-10")
                return 0, ("F", "O10", "y>=n-9")
            if w == n + 11:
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
        return 0, ("F", "else",)
