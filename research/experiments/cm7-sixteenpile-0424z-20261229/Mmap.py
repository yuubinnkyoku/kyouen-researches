#!/usr/bin/env python3
"""Mmap.py - CONJECTURED COMPLETE CLOSED FORM for the eight-pile family
M_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1), y), diagonal coords w = R - z (K3741 candidate).
j=6 step of the reference-row tower: (n,1^{j+1}), j=6.

Engine semantics (pin 447f639d) for X = (n,1^6):
  - stone removal from pile n (n>=2): child (n-1,1^6) at (R-1, z) -> M_{w-1}(n-1, y)
  - removal of a 1-pile:            child (n,1^5)  at (R-1, z+1) -> L_{w-2}(n, y+1)
    (L = K3740 seven-pile closed form, proved)
  - z-hand (y>=1):                  1 ^ M_w(n, y-1)

COMPLETE MAP (observed n<=22, -4<=w<=44, y<=150; to be proved by saturated
finite case verification + strong induction on R):

Let [n even] = 1 - n mod 2, B(n) = n + 7 + [n even], R = y + w.
SAT(B') denotes 2[R odd] if R < B' else [n even].

EXCEPTIONS (23 small-n breaks, all n<=7):
  (1,3): C(0)   (1,5): Ones(6,0)   (1,7): C(0)   (1,9): Ones(4,0)   (1,13): Ones(2,0)
  (2,4): C(1)   (2,6): Zeros(5,1)   (2,8): C(1)   (2,10): Zeros(3,1) (2,14): Zeros(1,1)
  (3,5): SAT(B(3))  (3,7): Ones(4,0)  (3,9): C(0)  (3,11): Ones(2,0)  (3,15): Ones(0,0)
  (4,10): C(1)  (4,12): SAT(14)
  (5,11): C(0)  (5,13): Ones(2,0)
  (6,12): C(1)  (6,14): SAT(16)
  (7,13): Ones(0,0)  (7,15): Ones(0,0)

(A) w <= 0 or w in {2,3,4,6,7,8,10,11,12,14,15}   ["SAT law"]:
      M = SAT(B(n)) = 2[R odd] if R < B(n) else [n even]
(B) w in {1,5,9,13}  ["special 1 mod 4"]:
      n odd:  M = Ones(n+7-4k, 0)  where w = 1+4k   (k=0,1,2,3)
      n even: M = 1
(E) n odd, w >= 16 (odd w -> else):
      even w, 16 <= w <= n+7:  M = 1 (y<=n-9) / 2 (y=n-8) / 0 (y>=n-7)   [Ones(n-8,0)]
      w = n+9:                 M = 1 (y<=n-11) / 2 (y=n-10) / 0 (y>=n-9)  [Ones(n-10,0)]
      w = n+11:                M = 1 (y<=n-13) / 2 (y=n-12) / 0 (y>=n-11) [Ones(n-12,0)]
      w = n+13:                M = 1 (y<=n-15) / 2 (y=n-14) / 0 (y>=n-13) [Ones(n-14,0)]
      otherwise:               M = 0
(F) n even, w >= 17 (even w -> else):
      odd w, 17 <= w <= n+7:   M = 0 (y<=n-9) / 2 (y=n-8) / 1 (y>=n-7)   [Zeros(n-8,1)]
      w = n+9:                 M = 0 (y<=n-11) / 2 (y=n-10) / 1 (y>=n-9) [Zeros(n-10,1)]
      w = n+11:                M = 0 (y<=n-13) / 2 (y=n-12) / 1 (y>=n-11) [Zeros(n-12,1)]
      w = n+13:                M = 0 (y<=n-15) / 2 (y=n-14) / 1 (y>=n-13) [Zeros(n-14,1)]
      otherwise:               M = 1

Degenerate Ones/Zeros with negative k collapse to the constant tail and
reproduce the small-n constants. Base R=0: falls in (A) SAT with R=0 < B(n)
-> 0 = H(0,X,z). Consistent.

Meta-conjecture checks confirmed at j=6 (tower (n,1^{j+1})):
  B_j(n) = n+j+1+[n=j mod 2]; SAT band {2,3,4} u ({6..2j+3} minus 1 mod 4);
  special w in {1,5,9,...} (1 mod 4, <= 2j+1); plateau k = n-2*ceil((j+1)/2)
  = n-8 at 2j+4 <= w <= n+2*floor(j/2)+1 = n+7; steps floor((j+1)/2) = 3
  (n-10, n-12, n-14 at w = n+9, n+11, n+13); stabilization w >= n+2j+2
  = n+14; stable value [n = j mod 2] = [n even].

Engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d).
Finite verification windows only; no 11x11 claim; verdicts untouched.
"""


def M_pred(w, n, y):
    """Eight-pile closed form: H(y+w, (n,1,1,1,1,1,1,1), y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    c = 1 - (n % 2)          # [n even] = stable value / SAT tail
    B = n + 7 + c
    # exceptions
    if n == 1 and w == 3:
        return 0
    if n == 1 and w == 5:
        return 1 if y <= 5 else (2 if y == 6 else 0)          # Ones(6,0)
    if n == 1 and w == 7:
        return 0
    if n == 1 and w == 9:
        return 1 if y <= 3 else (2 if y == 4 else 0)          # Ones(4,0)
    if n == 1 and w == 13:
        return 1 if y <= 1 else (2 if y == 2 else 0)          # Ones(2,0)
    if n == 2 and w == 4:
        return 1
    if n == 2 and w == 6:
        return 0 if y <= 4 else (2 if y == 5 else 1)          # Zeros(5,1)
    if n == 2 and w == 8:
        return 1
    if n == 2 and w == 10:
        return 0 if y <= 2 else (2 if y == 3 else 1)          # Zeros(3,1)
    if n == 2 and w == 14:
        return 0 if y <= 0 else (2 if y == 1 else 1)          # Zeros(1,1)
    if n == 3 and w == 5:
        return 2 * (R % 2) if R < B else c                    # SAT(B(3))
    if n == 3 and w == 7:
        return 1 if y <= 3 else (2 if y == 4 else 0)          # Ones(4,0)
    if n == 3 and w == 9:
        return 0
    if n == 3 and w == 11:
        return 1 if y <= 1 else (2 if y == 2 else 0)          # Ones(2,0)
    if n == 3 and w == 15:
        return 2 if y == 0 else 0                             # Ones(0,0)
    if n == 4 and w == 10:
        return 1
    if n == 4 and w == 12:
        return 2 * (R % 2) if R < 14 else c                    # SAT(14)
    if n == 5 and w == 11:
        return 0
    if n == 5 and w == 13:
        return 1 if y <= 1 else (2 if y == 2 else 0)          # Ones(2,0)
    if n == 6 and w == 12:
        return 1
    if n == 6 and w == 14:
        return 2 * (R % 2) if R < 16 else c                    # SAT(16)
    if n == 7 and w == 13:
        return 2 if y == 0 else 0                             # Ones(0,0)
    if n == 7 and w == 15:
        return 2 if y == 0 else 0                             # Ones(0,0)
    # (A) SAT region
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15):
        return 2 * (R % 2) if R < B else c
    # (B) special w = 1 mod 4
    if w in (1, 5, 9, 13):
        if n % 2 == 0:
            return 1
        k = n + 7 - 4 * ((w - 1) // 4)     # n+7, n+3, n-1, n-5
        if y <= k - 1:
            return 1
        if y == k:
            return 2
        return 0                           # degenerate k<0 -> constant 0
    # (E) n odd
    if n % 2 == 1:
        if w % 2 == 0 and 16 <= w <= n + 7:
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
        return 0
    # (F) n even
    else:
        if w % 2 == 1 and 17 <= w <= n + 7:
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
        return 1


def M_path(w, n, y):
    """M_pred with decision-path trace. Returns (value, path)."""
    R = y + w
    if R < 0:
        return None, ("R<0",)
    c = 1 - (n % 2)
    B = n + 7 + c
    exc = {(1, 3): "C0", (1, 5): "O6", (1, 7): "C0", (1, 9): "O4", (1, 13): "O2",
           (2, 4): "C1", (2, 6): "Z5", (2, 8): "C1", (2, 10): "Z3", (2, 14): "Z1",
           (3, 5): "SATB", (3, 7): "O4", (3, 9): "C0", (3, 11): "O2", (3, 15): "O0",
           (4, 10): "C1", (4, 12): "SAT14", (5, 11): "C0", (5, 13): "O2",
           (6, 12): "C1", (6, 14): "SAT16", (7, 13): "O0", (7, 15): "O0"}
    if (n, w) in exc:
        return M_pred(w, n, y), ("X", exc[(n, w)])
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15):
        if R < B:
            return 2 * (R % 2), ("A", "ramp")
        return c, ("A", "tail")
    if w in (1, 5, 9, 13):
        if n % 2 == 0:
            return 1, ("B", "even")
        k = n + 7 - 4 * ((w - 1) // 4)
        if y <= k - 1:
            return 1, ("B", "odd", "y<k")
        if y == k:
            return 2, ("B", "odd", "y=k")
        return 0, ("B", "odd", "y>k")
    if n % 2 == 1:
        if w % 2 == 0 and 16 <= w <= n + 7:
            if y <= n - 9:
                return 1, ("E", "O8", "y<=n-9")
            if y == n - 8:
                return 2, ("E", "O8", "y=n-8")
            return 0, ("E", "O8", "y>=n-7")
        if w == n + 9:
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
        return 0, ("E", "else",)
    else:
        if w % 2 == 1 and 17 <= w <= n + 7:
            if y <= n - 9:
                return 0, ("F", "Z8", "y<=n-9")
            if y == n - 8:
                return 2, ("F", "Z8", "y=n-8")
            return 1, ("F", "Z8", "y>=n-7")
        if w == n + 9:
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
        return 1, ("F", "else",)
