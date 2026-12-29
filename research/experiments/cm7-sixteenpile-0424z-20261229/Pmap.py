#!/usr/bin/env python3
"""Pmap.py - CONJECTURED COMPLETE CLOSED FORM for the ten-pile family
P_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1,1), y), diagonal coords w = R - z (K3743 candidate).
j=8 step of the reference-row tower: (n,1^{j+1}), j=8.

Engine semantics (pin 447f639d) for X = (n,1^9):
  - stone removal from pile n (n>=2): child (n-1,1^9) at (R-1, z) -> P_{w-1}(n-1, y)
  - removal of a 1-pile:            child (n,1^8)  at (R-1, z+1) -> N_{w-2}(n, y+1)
    (N = K3742 nine-pile closed form, proved)
  - z-hand (y>=1):                  1 ^ P_w(n, y-1)

COMPLETE MAP (observed n<=22, -4<=w<=56, y<=150; to be proved by saturated
finite case verification + strong induction on R):

Let [n even] = 1 - n mod 2, B(n) = n + 9 + [n even], R = y + w.
SAT(B') denotes 2[R odd] if R < B' else [n even].

EXCEPTIONS (32 small-n breaks, all n<=7):
  (1,3): C(0)  (1,5): Ones(8,0)  (1,7): C(0)  (1,9): Ones(6,0)
  (1,13): Ones(4,0)  (1,17): Ones(2,0)
  (2,4): C(1)  (2,6): Zeros(7,1)  (2,8): C(1)  (2,10): Zeros(5,1)
  (2,14): Zeros(3,1)  (2,18): Zeros(1,1)
  (3,5): SAT(B(3))  (3,7): Ones(6,0)  (3,9): C(0)  (3,11): Ones(4,0)
  (3,13): C(0)  (3,15): Ones(2,0)  (3,19): SAT(20)
  (4,10): C(1)  (4,12): Zeros(3,1)  (4,16): SAT(18)
  (5,11): C(0)  (5,13): Ones(4,0)  (5,17): Ones(2,0)
  (6,12): C(1)  (6,14): Zeros(3,1)  (6,18): SAT(20)
  (7,13): SAT(B(7))  (7,15): Ones(2,0)  (7,17): C(0)  (7,19): SAT(20)

(A) w <= 0 or w in {2,3,4,6,7,8,10,11,12,14,15,16,18,19}   ["SAT law"]:
      P = SAT(B(n)) = 2[R odd] if R < B(n) else [n even]
(B) w in {1,5,9,13,17}  ["special 1 mod 4", w = 1+4i, i=0..4]:
      n even: P = 1
      n odd:  P = Ones(n+9-4i, 0)
(E) n odd (n !≡ j(2) -> Ones type, even w), w >= 20:
      even w, 20 <= w <= n+9:  P = 1 (y<=n-11) / 2 (y=n-10) / 0 (y>=n-9)   [Ones(n-10,0)]
      w = n+11:                P = 1 (y<=n-13) / 2 (y=n-12) / 0 (y>=n-11)  [Ones(n-12,0)]
      w = n+13:                P = 1 (y<=n-15) / 2 (y=n-14) / 0 (y>=n-13)  [Ones(n-14,0)]
      w = n+15:                P = 1 (y<=n-17) / 2 (y=n-16) / 0 (y>=n-15) [Ones(n-16,0)]
      w = n+17:                P = 1 (y<=n-19) / 2 (y=n-18) / 0 (y>=n-17)  [Ones(n-18,0)]
      otherwise:               P = 0
(F) n even (n ≡ j(2) -> Zeros type, odd w), w >= 21:
      odd w, 21 <= w <= n+9:   P = 0 (y<=n-11) / 2 (y=n-10) / 1 (y>=n-9)   [Zeros(n-10,1)]
      w = n+11:                P = 0 (y<=n-13) / 2 (y=n-12) / 1 (y>=n-11)  [Zeros(n-12,1)]
      w = n+13:                P = 0 (y<=n-15) / 2 (y=n-14) / 1 (y>=n-13)  [Zeros(n-14,1)]
      w = n+15:                P = 0 (y<=n-17) / 2 (y=n-16) / 1 (y>=n-15) [Zeros(n-16,1)]
      w = n+17:                P = 0 (y<=n-19) / 2 (y=n-18) / 1 (y>=n-17)  [Zeros(n-18,1)]
      otherwise:               P = 1

Degenerate Ones/Zeros with negative k collapse to the constant tail and
reproduce the small-n constants. Base R=0: falls in (A) SAT with R=0 < B(n)
-> 0 = H(0,X,z). Consistent.

Meta-conjecture checks at j=8 (tower (n,1^{j+1})):
  B_j(n) = n+j+1+[n=j mod 2] -> n+9+[n even] CONFIRMED;
  SAT band {2,3,4} u ({6..2j+3} minus 1 mod 4) = {2,3,4,6,7,8,10,11,12,14,15,16,18,19} CONFIRMED;
  special w = 1 mod 4 below plateau start (2j+4=20) -> {1,5,9,13,17} CONFIRMED;
  staircase typing n≡j(2) -> Zeros(k,1), n!≡j(2) -> Ones(k,0) CONFIRMED
  (NOTE: the typing rule was accidentally transposed in the K3741/K3742
  NOTES meta sections; K3740's original statement is correct and j=8 data
  reconfirms it);
  plateau k = n-2*ceil((j+1)/2) = n-10 at 2j+4=20 <= w <= n+2*floor(j/2)+1 = n+9 CONFIRMED;
  steps floor((j+1)/2) = 4 (n-12, n-14, n-16, n-18 at w = n+11, n+13, n+15, n+17) CONFIRMED;
  stabilization w >= n+2j+2 = n+18 CONFIRMED; stable value [n = j mod 2] = [n even] CONFIRMED.
  Exception count P:32 (F:3, G:6, I:13, J:10, L:16, M:23, N:26, P:32).

Engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d).
Finite verification windows only; no 11x11 claim; verdicts untouched.
"""


def P_pred(w, n, y):
    """Ten-pile closed form: H(y+w, (n,1,1,1,1,1,1,1,1,1), y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    c = 1 - (n % 2)           # [n even] = stable value / SAT tail
    B = n + 9 + c
    # exceptions
    if n == 1 and w == 3:
        return 0                                              # C(0)
    if n == 1 and w == 5:
        return 1 if y <= 7 else (2 if y == 8 else 0)          # Ones(8,0)
    if n == 1 and w == 7:
        return 0                                              # C(0)
    if n == 1 and w == 9:
        return 1 if y <= 5 else (2 if y == 6 else 0)          # Ones(6,0)
    if n == 1 and w == 13:
        return 1 if y <= 3 else (2 if y == 4 else 0)          # Ones(4,0)
    if n == 1 and w == 17:
        return 1 if y <= 1 else (2 if y == 2 else 0)          # Ones(2,0)
    if n == 2 and w == 4:
        return 1                                              # C(1)
    if n == 2 and w == 6:
        return 0 if y <= 6 else (2 if y == 7 else 1)          # Zeros(7,1)
    if n == 2 and w == 8:
        return 1                                              # C(1)
    if n == 2 and w == 10:
        return 0 if y <= 4 else (2 if y == 5 else 1)          # Zeros(5,1)
    if n == 2 and w == 14:
        return 0 if y <= 2 else (2 if y == 3 else 1)          # Zeros(3,1)
    if n == 2 and w == 18:
        return 0 if y <= 0 else (2 if y == 1 else 1)          # Zeros(1,1)
    if n == 3 and w == 5:
        return 2 * (R % 2) if R < B else c                    # SAT(B(3))
    if n == 3 and w == 7:
        return 1 if y <= 5 else (2 if y == 6 else 0)          # Ones(6,0)
    if n == 3 and w == 9:
        return 0                                              # C(0)
    if n == 3 and w == 11:
        return 1 if y <= 3 else (2 if y == 4 else 0)          # Ones(4,0)
    if n == 3 and w == 13:
        return 0                                              # C(0)
    if n == 3 and w == 15:
        return 1 if y <= 1 else (2 if y == 2 else 0)          # Ones(2,0)
    if n == 3 and w == 19:
        return 2 * (R % 2) if R < 20 else c                    # SAT(20)
    if n == 4 and w == 10:
        return 1                                              # C(1)
    if n == 4 and w == 12:
        return 0 if y <= 2 else (2 if y == 3 else 1)          # Zeros(3,1)
    if n == 4 and w == 16:
        return 2 * (R % 2) if R < 18 else c                    # SAT(18)
    if n == 5 and w == 11:
        return 0                                              # C(0)
    if n == 5 and w == 13:
        return 1 if y <= 3 else (2 if y == 4 else 0)          # Ones(4,0)
    if n == 5 and w == 17:
        return 1 if y <= 1 else (2 if y == 2 else 0)          # Ones(2,0)
    if n == 6 and w == 12:
        return 1                                              # C(1)
    if n == 6 and w == 14:
        return 0 if y <= 2 else (2 if y == 3 else 1)          # Zeros(3,1)
    if n == 6 and w == 18:
        return 2 * (R % 2) if R < 20 else c                    # SAT(20)
    if n == 7 and w == 13:
        return 2 * (R % 2) if R < B else c                    # SAT(B(7))
    if n == 7 and w == 15:
        return 1 if y <= 1 else (2 if y == 2 else 0)          # Ones(2,0)
    if n == 7 and w == 17:
        return 0                                              # C(0)
    if n == 7 and w == 19:
        return 2 * (R % 2) if R < 20 else c                    # SAT(20)
    # (A) SAT region
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16, 18, 19):
        return 2 * (R % 2) if R < B else c
    # (B) special w = 1 mod 4
    if w in (1, 5, 9, 13, 17):
        if n % 2 == 0:
            return 1
        k = n + 9 - 4 * ((w - 1) // 4)     # n+9, n+5, n+1, n-3, n-7
        if y <= k - 1:
            return 1
        if y == k:
            return 2
        return 0                           # degenerate k<0 -> constant 0
    # (E) n odd: Ones type on even w
    if n % 2 == 1:
        if w >= 20:
            if w % 2 == 0 and w <= n + 9:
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
        return 0
    # (F) n even: Zeros type on odd w
    else:
        if w >= 21:
            if w % 2 == 1 and w <= n + 9:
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
        return 1


def P_path(w, n, y):
    """P_pred with decision-path trace. Returns (value, path)."""
    R = y + w
    if R < 0:
        return None, ("R<0",)
    c = 1 - (n % 2)
    B = n + 9 + c
    exc = {(1, 3): "C0", (1, 5): "O8", (1, 7): "C0", (1, 9): "O6", (1, 13): "O4",
           (1, 17): "O2",
           (2, 4): "C1", (2, 6): "Z7", (2, 8): "C1", (2, 10): "Z5", (2, 14): "Z3",
           (2, 18): "Z1",
           (3, 5): "SATB", (3, 7): "O6", (3, 9): "C0", (3, 11): "O4", (3, 13): "C0",
           (3, 15): "O2", (3, 19): "SAT20",
           (4, 10): "C1", (4, 12): "Z3", (4, 16): "SAT18",
           (5, 11): "C0", (5, 13): "O4", (5, 17): "O2",
           (6, 12): "C1", (6, 14): "Z3", (6, 18): "SAT20",
           (7, 13): "SATB", (7, 15): "O2", (7, 17): "C0", (7, 19): "SAT20"}
    if (n, w) in exc:
        return P_pred(w, n, y), ("X", exc[(n, w)])
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16, 18, 19):
        if R < B:
            return 2 * (R % 2), ("A", "ramp")
        return c, ("A", "tail")
    if w in (1, 5, 9, 13, 17):
        if n % 2 == 0:
            return 1, ("B", "even")
        k = n + 9 - 4 * ((w - 1) // 4)
        if y <= k - 1:
            return 1, ("B", "odd", "y<k")
        if y == k:
            return 2, ("B", "odd", "y=k")
        return 0, ("B", "odd", "y>k")
    if n % 2 == 1:
        if w >= 20:
            if w % 2 == 0 and w <= n + 9:
                if y <= n - 11:
                    return 1, ("E", "O10", "y<=n-11")
                if y == n - 10:
                    return 2, ("E", "O10", "y=n-10")
                return 0, ("E", "O10", "y>=n-9")
            if w == n + 11:
                if y <= n - 13:
                    return 1, ("E", "O12", "y<=n-13")
                if y == n - 12:
                    return 2, ("E", "O12", "y=n-12")
                return 0, ("E", "O12", "y>=n-11")
            if w == n + 13:
                if y <= n - 15:
                    return 1, ("E", "O14", "y<=n-15")
                if y == n - 14:
                    return 2, ("E", "O14", "y=n-14")
                return 0, ("E", "O14", "y>=n-13")
            if w == n + 15:
                if y <= n - 17:
                    return 1, ("E", "O16", "y<=n-17")
                if y == n - 16:
                    return 2, ("E", "O16", "y=n-16")
                return 0, ("E", "O16", "y>=n-15")
            if w == n + 17:
                if y <= n - 19:
                    return 1, ("E", "O18", "y<=n-19")
                if y == n - 18:
                    return 2, ("E", "O18", "y=n-18")
                return 0, ("E", "O18", "y>=n-17")
        return 0, ("E", "else",)
    else:
        if w >= 21:
            if w % 2 == 1 and w <= n + 9:
                if y <= n - 11:
                    return 0, ("F", "Z10", "y<=n-11")
                if y == n - 10:
                    return 2, ("F", "Z10", "y=n-10")
                return 1, ("F", "Z10", "y>=n-9")
            if w == n + 11:
                if y <= n - 13:
                    return 0, ("F", "Z12", "y<=n-13")
                if y == n - 12:
                    return 2, ("F", "Z12", "y=n-12")
                return 1, ("F", "Z12", "y>=n-11")
            if w == n + 13:
                if y <= n - 15:
                    return 0, ("F", "Z14", "y<=n-15")
                if y == n - 14:
                    return 2, ("F", "Z14", "y=n-14")
                return 1, ("F", "Z14", "y>=n-13")
            if w == n + 15:
                if y <= n - 17:
                    return 0, ("F", "Z16", "y<=n-17")
                if y == n - 16:
                    return 2, ("F", "Z16", "y=n-16")
                return 1, ("F", "Z16", "y>=n-15")
            if w == n + 17:
                if y <= n - 19:
                    return 0, ("F", "Z18", "y<=n-19")
                if y == n - 18:
                    return 2, ("F", "Z18", "y=n-18")
                return 1, ("F", "Z18", "y>=n-17")
        return 1, ("F", "else",)
