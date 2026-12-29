#!/usr/bin/env python3
"""Nmap.py - CONJECTURED COMPLETE CLOSED FORM for the nine-pile family
N_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1), y), diagonal coords w = R - z (K3742 candidate).
j=7 step of the reference-row tower: (n,1^{j+1}), j=7.

Engine semantics (pin 447f639d) for X = (n,1^8):
  - stone removal from pile n (n>=2): child (n-1,1^8) at (R-1, z) -> N_{w-1}(n-1, y)
  - removal of a 1-pile:            child (n,1^7)  at (R-1, z+1) -> M_{w-2}(n, y+1)
    (M = K3741 eight-pile closed form, proved)
  - z-hand (y>=1):                  1 ^ N_w(n, y-1)

COMPLETE MAP (observed n<=22, -4<=w<=50, y<=150; to be proved by saturated
finite case verification + strong induction on R):

Let [n odd] = n mod 2, B(n) = n + 8 + [n odd], R = y + w.
SAT(B') denotes 2[R odd] if R < B' else [n odd].

EXCEPTIONS (26 small-n breaks, all n<=8):
  (1,3): Zeros(8,1)  (1,7): Zeros(6,1)  (1,11): Zeros(4,1)  (1,15): Zeros(2,1)
  (2,4): Ones(7,0)  (2,6): C(0)  (2,8): Ones(5,0)  (2,12): Ones(3,0)  (2,16): Ones(1,0)
  (3,5): SAT(B(3))  (3,7): C(1)  (3,9): Zeros(4,1)  (3,11): C(1)  (3,13): Zeros(2,1)
  (3,17): SAT(18)
  (4,10): Ones(3,0)  (4,13): C(0)  (4,14): Ones(1,0)
  (5,11): Zeros(4,1)  (5,15): Zeros(2,1)
  (6,12): Ones(3,0)  (6,16): Ones(1,0)
  (7,13): SAT(B(7))  (7,15): C(1)  (7,17): SAT(18)
  (8,17): C(0)

(A) w <= 0 or w in {2,3,4,6,7,8,10,11,12,14,15,16}   ["SAT law"]:
      N = SAT(B(n)) = 2[R odd] if R < B(n) else [n odd]
(B) w in {1,5,9,13,17}  ["special 1 mod 4", w = 1+4i, i=0..4]:
      n odd:  N = 1
      n even: N = Ones(n+8-4i, 0)
(E) n odd, w >= 18:
      even w, 18 <= w <= n+7:  N = 0 (y<=n-9) / 2 (y=n-8) / 1 (y>=n-7)   [Zeros(n-8,1)]
      w = n+9:                 N = 0 (y<=n-11) / 2 (y=n-10) / 1 (y>=n-9)  [Zeros(n-10,1)]
      w = n+11:                N = 0 (y<=n-13) / 2 (y=n-12) / 1 (y>=n-11) [Zeros(n-12,1)]
      w = n+13:                N = 0 (y<=n-15) / 2 (y=n-14) / 1 (y>=n-13) [Zeros(n-14,1)]
      w = n+15:                N = 0 (y<=n-17) / 2 (y=n-16) / 1 (y>=n-15) [Zeros(n-16,1)]
      otherwise:               N = 1
(F) n even, w >= 19:
      odd w, 19 <= w <= n+7:   N = 1 (y<=n-9) / 2 (y=n-8) / 0 (y>=n-7)   [Ones(n-8,0)]
      w = n+9:                 N = 1 (y<=n-11) / 2 (y=n-10) / 0 (y>=n-9)  [Ones(n-10,0)]
      w = n+11:                N = 1 (y<=n-13) / 2 (y=n-12) / 0 (y>=n-11) [Ones(n-12,0)]
      w = n+13:                N = 1 (y<=n-15) / 2 (y=n-14) / 0 (y>=n-13) [Ones(n-14,0)]
      w = n+15:                N = 1 (y<=n-17) / 2 (y=n-16) / 0 (y>=n-15) [Ones(n-16,0)]
      otherwise:               N = 0

Degenerate Ones/Zeros with negative k collapse to the constant tail and
reproduce the small-n constants. Base R=0: falls in (A) SAT with R=0 < B(n)
-> 0 = H(0,X,z). Consistent.

Meta-conjecture checks at j=7 (tower (n,1^{j+1})):
  B_j(n) = n+j+1+[n=j mod 2] -> n+8+[n odd] CONFIRMED;
  SAT band {2,3,4} u ({6..2j+3} minus 1 mod 4) = {2,3,4,6,7,8,10,11,12,14,15,16} CONFIRMED;
  special w = 1 mod 4 up to 2j+3=17 -> {1,5,9,13,17} CONFIRMED
  (NOTE: the earlier "special w <= 2j+1" phrasing fails at j=7; the correct
  bound is the plateau start minus 2, i.e. 1 mod 4 below 2j+5);
  plateau k = n-2*ceil((j+1)/2) = n-8 at 2j+4=18 <= w <= n+2*floor(j/2)+1 = n+7 CONFIRMED;
  steps floor((j+1)/2) = 4 (n-10, n-12, n-14, n-16 at w = n+9, n+11, n+13, n+15) CONFIRMED;
  stabilization w >= n+2j+2 = n+16 CONFIRMED; stable value [n = j mod 2] = [n odd] CONFIRMED.
  Exception count N:26 (F:3, G:6, I:13, J:10, L:16, M:23, N:26).

Engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d).
Finite verification windows only; no 11x11 claim; verdicts untouched.
"""


def N_pred(w, n, y):
    """Nine-pile closed form: H(y+w, (n,1,1,1,1,1,1,1,1), y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    c = n % 2                 # [n odd] = stable value / SAT tail
    B = n + 8 + c
    # exceptions
    if n == 1 and w == 3:
        return 0 if y <= 7 else (2 if y == 8 else 1)          # Zeros(8,1)
    if n == 1 and w == 7:
        return 0 if y <= 5 else (2 if y == 6 else 1)          # Zeros(6,1)
    if n == 1 and w == 11:
        return 0 if y <= 3 else (2 if y == 4 else 1)          # Zeros(4,1)
    if n == 1 and w == 15:
        return 0 if y <= 1 else (2 if y == 2 else 1)          # Zeros(2,1)
    if n == 2 and w == 4:
        return 1 if y <= 6 else (2 if y == 7 else 0)          # Ones(7,0)
    if n == 2 and w == 6:
        return 0                                              # C(0)
    if n == 2 and w == 8:
        return 1 if y <= 4 else (2 if y == 5 else 0)          # Ones(5,0)
    if n == 2 and w == 12:
        return 1 if y <= 2 else (2 if y == 3 else 0)          # Ones(3,0)
    if n == 2 and w == 16:
        return 1 if y <= 0 else (2 if y == 1 else 0)          # Ones(1,0)
    if n == 3 and w == 5:
        return 2 * (R % 2) if R < B else c                    # SAT(B(3))
    if n == 3 and w == 7:
        return 1                                              # C(1)
    if n == 3 and w == 9:
        return 0 if y <= 3 else (2 if y == 4 else 1)          # Zeros(4,1)
    if n == 3 and w == 11:
        return 1                                              # C(1)
    if n == 3 and w == 13:
        return 0 if y <= 1 else (2 if y == 2 else 1)          # Zeros(2,1)
    if n == 3 and w == 17:
        return 2 * (R % 2) if R < 18 else c                    # SAT(18)
    if n == 4 and w == 10:
        return 1 if y <= 2 else (2 if y == 3 else 0)          # Ones(3,0)
    if n == 4 and w == 13:
        return 0                                              # C(0)
    if n == 4 and w == 14:
        return 1 if y <= 0 else (2 if y == 1 else 0)          # Ones(1,0)
    if n == 5 and w == 11:
        return 0 if y <= 3 else (2 if y == 4 else 1)          # Zeros(4,1)
    if n == 5 and w == 15:
        return 0 if y <= 1 else (2 if y == 2 else 1)          # Zeros(2,1)
    if n == 6 and w == 12:
        return 1 if y <= 2 else (2 if y == 3 else 0)          # Ones(3,0)
    if n == 6 and w == 16:
        return 1 if y <= 0 else (2 if y == 1 else 0)          # Ones(1,0)
    if n == 7 and w == 13:
        return 2 * (R % 2) if R < B else c                    # SAT(B(7))
    if n == 7 and w == 15:
        return 1                                              # C(1)
    if n == 7 and w == 17:
        return 2 * (R % 2) if R < 18 else c                    # SAT(18)
    if n == 8 and w == 17:
        return 0                                              # C(0)
    # (A) SAT region
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16):
        return 2 * (R % 2) if R < B else c
    # (B) special w = 1 mod 4
    if w in (1, 5, 9, 13, 17):
        if n % 2 == 1:
            return 1
        k = n + 8 - 4 * ((w - 1) // 4)     # n+8, n+4, n, n-4, n-8
        if y <= k - 1:
            return 1
        if y == k:
            return 2
        return 0                           # degenerate k<0 -> constant 0
    # (E) n odd
    if n % 2 == 1:
        if w >= 18:
            if w % 2 == 0 and w <= n + 7:
                if y <= n - 9:
                    return 0
                if y == n - 8:
                    return 2
                return 1
            if w == n + 9:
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
        return 1
    # (F) n even
    else:
        if w >= 19:
            if w % 2 == 1 and w <= n + 7:
                if y <= n - 9:
                    return 1
                if y == n - 8:
                    return 2
                return 0
            if w == n + 9:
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
        return 0


def N_path(w, n, y):
    """N_pred with decision-path trace. Returns (value, path)."""
    R = y + w
    if R < 0:
        return None, ("R<0",)
    c = n % 2
    B = n + 8 + c
    exc = {(1, 3): "Z8", (1, 7): "Z6", (1, 11): "Z4", (1, 15): "Z2",
           (2, 4): "O7", (2, 6): "C0", (2, 8): "O5", (2, 12): "O3", (2, 16): "O1",
           (3, 5): "SATB", (3, 7): "C1", (3, 9): "Z4", (3, 11): "C1", (3, 13): "Z2",
           (3, 17): "SAT18",
           (4, 10): "O3", (4, 13): "C0", (4, 14): "O1",
           (5, 11): "Z4", (5, 15): "Z2",
           (6, 12): "O3", (6, 16): "O1",
           (7, 13): "SATB", (7, 15): "C1", (7, 17): "SAT18",
           (8, 17): "C0"}
    if (n, w) in exc:
        return N_pred(w, n, y), ("X", exc[(n, w)])
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15, 16):
        if R < B:
            return 2 * (R % 2), ("A", "ramp")
        return c, ("A", "tail")
    if w in (1, 5, 9, 13, 17):
        if n % 2 == 1:
            return 1, ("B", "odd")
        k = n + 8 - 4 * ((w - 1) // 4)
        if y <= k - 1:
            return 1, ("B", "even", "y<k")
        if y == k:
            return 2, ("B", "even", "y=k")
        return 0, ("B", "even", "y>k")
    if n % 2 == 1:
        if w >= 18:
            if w % 2 == 0 and w <= n + 7:
                if y <= n - 9:
                    return 0, ("E", "Z8", "y<=n-9")
                if y == n - 8:
                    return 2, ("E", "Z8", "y=n-8")
                return 1, ("E", "Z8", "y>=n-7")
            if w == n + 9:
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
        return 1, ("E", "else",)
    else:
        if w >= 19:
            if w % 2 == 1 and w <= n + 7:
                if y <= n - 9:
                    return 1, ("F", "O8", "y<=n-9")
                if y == n - 8:
                    return 2, ("F", "O8", "y=n-8")
                return 0, ("F", "O8", "y>=n-7")
            if w == n + 9:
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
        return 0, ("F", "else",)
