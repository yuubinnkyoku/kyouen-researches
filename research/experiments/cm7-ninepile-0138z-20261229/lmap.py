#!/usr/bin/env python3
"""lmap.py - CONJECTURED COMPLETE CLOSED FORM for the seven-pile family
L_w(n,y) = H(y+w, (n,1,1,1,1,1,1), y), diagonal coords w = R - z (K3740 candidate).
j=5 step of the reference-row tower: (n,1^{j+1}), j=5.

Engine semantics (pin 447f639d) for X = (n,1^5):
  - stone removal from pile n (n>=2): child (n-1,1^5) at (R-1, z) -> L_{w-1}(n-1, y)
  - removal of a 1-pile:            child (n,1^4)  at (R-1, z+1) -> J_{w-2}(n, y+1)
    (J = K3739 six-pile closed form, proved)
  - z-hand (y>=1):                  1 ^ L_w(n, y-1)

COMPLETE MAP (observed n<=22, -4<=w<=40, y<=150; to be proved by saturated
finite case verification + strong induction on R):

Let [n odd] = n mod 2, B(n) = n + 6 + [n odd], R = y + w.

EXCEPTIONS (16 small-n breaks):
  (1,3): Zeros(6,1)  (1,7): Zeros(4,1)  (1,11): Zeros(2,1)
  (2,4): Ones(5,0)   (2,6): C(0)  (2,8): Ones(3,0)  (2,9): C(0)  (2,12): Ones(1,0)
  (3,5): SAT(B(3))   (3,7): C(1)  (3,9): Zeros(2,1)  (3,13): SAT(14)
  (4,10): Ones(1,0)  (5,11): Zeros(2,1)  (6,12): Ones(1,0)  (7,13): SAT(B(7))

(A) w <= 0 or w in {2,3,4,6,7,8,10,11,12}   ["SAT law"]:
      L = 2[R odd] if R < B(n) else [n odd]
(B) w = 1:
      n odd:  L = 1
      n even: L = 1 (y<=n+5) / 2 (y=n+6) / 0 (y>=n+7)          [Ones(n+6)]
(C) w = 5:
      n odd:  L = 1
      n even: L = 1 (y<=n+1) / 2 (y=n+2) / 0 (y>=n+3)          [Ones(n+2)]
(D) w = 9:
      n odd:  L = 1
      n even: L = 1 (y<=n-3) / 2 (y=n-2) / 0 (y>=n-1)          [Ones(n-2)]
(E) n odd, w >= 14 even (odd w -> else):
      even w, 14 <= w <= n+5:  L = 0 (y<=n-7) / 2 (y=n-6) / 1 (y>=n-5)  [Zeros(n-6)]
      w = n+7:                 L = 0 (y<=n-9) / 2 (y=n-8) / 1 (y>=n-7)  [Zeros(n-8)]
      w = n+9:                 L = 0 (y<=n-11) / 2 (y=n-10) / 1 (y>=n-9) [Zeros(n-10)]
      w = n+11:                L = 0 (y<=n-13) / 2 (y=n-12) / 1 (y>=n-11) [Zeros(n-12)]
      otherwise:               L = 1
(F) n even, w >= 13 odd (even w -> else):
      odd w, 13 <= w <= n+5:   L = 1 (y<=n-7) / 2 (y=n-6) / 0 (y>=n-5)  [Ones(n-6)]
      w = n+7:                 L = 1 (y<=n-9) / 2 (y=n-8) / 0 (y>=n-7)  [Ones(n-8)]
      w = n+9:                 L = 1 (y<=n-11) / 2 (y=n-10) / 0 (y>=n-9) [Ones(n-10)]
      w = n+11:                L = 1 (y<=n-13) / 2 (y=n-12) / 0 (y>=n-11) [Ones(n-12)]
      otherwise:               L = 0

Degenerate Ones/Zeros with negative k and empty SAT ramps (w >= B(n))
collapse to the constant tail and reproduce the small-n constants.

Base R=0: falls in (A) SAT with R=0 < B(n) -> 0 = H(0,X,z). Consistent.

Engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d).
Finite verification windows only; no 11x11 claim; verdicts untouched.
"""


def L_pred(w, n, y):
    """Seven-pile closed form: H(y+w, (n,1,1,1,1,1,1), y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    c = n % 2
    B = n + 6 + c
    # exceptions
    if n == 1 and w == 3:
        return 0 if y <= 5 else (2 if y == 6 else 1)          # Zeros(6,1)
    if n == 1 and w == 7:
        return 0 if y <= 3 else (2 if y == 4 else 1)          # Zeros(4,1)
    if n == 1 and w == 11:
        return 0 if y <= 1 else (2 if y == 2 else 1)          # Zeros(2,1)
    if n == 2 and w == 4:
        return 1 if y <= 4 else (2 if y == 5 else 0)          # Ones(5,0)
    if n == 2 and w == 6:
        return 0
    if n == 2 and w == 8:
        return 1 if y <= 2 else (2 if y == 3 else 0)          # Ones(3,0)
    if n == 2 and w == 9:
        return 0
    if n == 2 and w == 12:
        return 1 if y <= 0 else (2 if y == 1 else 0)          # Ones(1,0)
    if n == 3 and w == 5:
        return 2 * (R % 2) if R < B else c                    # SAT(B(3))
    if n == 3 and w == 7:
        return 1
    if n == 3 and w == 9:
        return 0 if y <= 1 else (2 if y == 2 else 1)          # Zeros(2,1)
    if n == 3 and w == 13:
        return 2 * (R % 2) if R < 14 else c                    # SAT(14)
    if n == 4 and w == 10:
        return 1 if y <= 0 else (2 if y == 1 else 0)          # Ones(1,0)
    if n == 5 and w == 11:
        return 0 if y <= 1 else (2 if y == 2 else 1)          # Zeros(2,1)
    if n == 6 and w == 12:
        return 1 if y <= 0 else (2 if y == 1 else 0)          # Ones(1,0)
    if n == 7 and w == 13:
        return 2 * (R % 2) if R < B else c                    # SAT(B(7))
    # (A) SAT region
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12):
        return 2 * (R % 2) if R < B else c
    # (B) w = 1
    if w == 1:
        if n % 2 == 1:
            return 1
        if y <= n + 5:
            return 1
        if y == n + 6:
            return 2
        return 0
    # (C) w = 5
    if w == 5:
        if n % 2 == 1:
            return 1
        if y <= n + 1:
            return 1
        if y == n + 2:
            return 2
        return 0
    # (D) w = 9
    if w == 9:
        if n % 2 == 1:
            return 1
        if y <= n - 3:
            return 1
        if y == n - 2:
            return 2
        return 0
    # (E) n odd
    if n % 2 == 1:
        if w % 2 == 0 and 14 <= w <= n + 5:
            if y <= n - 7:
                return 0
            if y == n - 6:
                return 2
            return 1
        if w == n + 7:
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
        return 1
    # (F) n even
    else:
        if w % 2 == 1 and 13 <= w <= n + 5:
            if y <= n - 7:
                return 1
            if y == n - 6:
                return 2
            return 0
        if w == n + 7:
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
        return 0


def L_path(w, n, y):
    """L_pred with decision-path trace. Returns (value, path)."""
    R = y + w
    if R < 0:
        return None, ("R<0",)
    c = n % 2
    B = n + 6 + c
    if n == 1 and w == 3:
        return (0 if y <= 5 else (2 if y == 6 else 1)), ("X", "1,3")
    if n == 1 and w == 7:
        return (0 if y <= 3 else (2 if y == 4 else 1)), ("X", "1,7")
    if n == 1 and w == 11:
        return (0 if y <= 1 else (2 if y == 2 else 1)), ("X", "1,11")
    if n == 2 and w == 4:
        return (1 if y <= 4 else (2 if y == 5 else 0)), ("X", "2,4")
    if n == 2 and w == 6:
        return 0, ("X", "2,6")
    if n == 2 and w == 8:
        return (1 if y <= 2 else (2 if y == 3 else 0)), ("X", "2,8")
    if n == 2 and w == 9:
        return 0, ("X", "2,9")
    if n == 2 and w == 12:
        return (1 if y <= 0 else (2 if y == 1 else 0)), ("X", "2,12")
    if n == 3 and w == 5:
        return (2 * (R % 2) if R < B else c), ("X", "3,5")
    if n == 3 and w == 7:
        return 1, ("X", "3,7")
    if n == 3 and w == 9:
        return (0 if y <= 1 else (2 if y == 2 else 1)), ("X", "3,9")
    if n == 3 and w == 13:
        return (2 * (R % 2) if R < 14 else c), ("X", "3,13")
    if n == 4 and w == 10:
        return (1 if y <= 0 else (2 if y == 1 else 0)), ("X", "4,10")
    if n == 5 and w == 11:
        return (0 if y <= 1 else (2 if y == 2 else 1)), ("X", "5,11")
    if n == 6 and w == 12:
        return (1 if y <= 0 else (2 if y == 1 else 0)), ("X", "6,12")
    if n == 7 and w == 13:
        return (2 * (R % 2) if R < B else c), ("X", "7,13")
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11, 12):
        if R < B:
            return 2 * (R % 2), ("A", "ramp")
        return c, ("A", "tail")
    if w == 1:
        if n % 2 == 1:
            return 1, ("B", "odd")
        if y <= n + 5:
            return 1, ("B", "even", "y<=n+5")
        if y == n + 6:
            return 2, ("B", "even", "y=n+6")
        return 0, ("B", "even", "y>=n+7")
    if w == 5:
        if n % 2 == 1:
            return 1, ("C", "odd")
        if y <= n + 1:
            return 1, ("C", "even", "y<=n+1")
        if y == n + 2:
            return 2, ("C", "even", "y=n+2")
        return 0, ("C", "even", "y>=n+3")
    if w == 9:
        if n % 2 == 1:
            return 1, ("D", "odd")
        if y <= n - 3:
            return 1, ("D", "even", "y<=n-3")
        if y == n - 2:
            return 2, ("D", "even", "y=n-2")
        return 0, ("D", "even", "y>=n-1")
    if n % 2 == 1:
        if w % 2 == 0 and 14 <= w <= n + 5:
            if y <= n - 7:
                return 0, ("E", "Z6", "y<=n-7")
            if y == n - 6:
                return 2, ("E", "Z6", "y=n-6")
            return 1, ("E", "Z6", "y>=n-5")
        if w == n + 7:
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
        return 1, ("E", "else",)
    else:
        if w % 2 == 1 and 13 <= w <= n + 5:
            if y <= n - 7:
                return 1, ("F", "O6", "y<=n-7")
            if y == n - 6:
                return 2, ("F", "O6", "y=n-6")
            return 0, ("F", "O6", "y>=n-5")
        if w == n + 7:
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
        return 0, ("F", "else",)
