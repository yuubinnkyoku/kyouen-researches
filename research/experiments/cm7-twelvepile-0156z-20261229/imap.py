#!/usr/bin/env python3
"""imap.py - CONJECTURED COMPLETE CLOSED FORM for the five-pile family
I_w(n,y) = H(y+w, (n,1,1,1,1), y), diagonal coords w = R - z (K3738 candidate).
j=3 step of the reference-row tower: (n,1^{j+1}), j=3.

Engine semantics (pin 447f639d) for X = (n,1,1,1,1):
  - stone removal from pile n (n>=2): child (n-1,1,1,1,1) at (R-1, z) -> I_{w-1}(n-1, y)
  - removal of a 1-pile:            child (n,1,1,1)  at (R-1, z+1) -> G_{w-2}(n, y+1)
    (G = K3737 four-pile closed form, proved)
  - z-hand (y>=1):                  1 ^ I_w(n, y-1)

COMPLETE MAP (observed n<=22, -4<=w<=32, y<=150; to be proved by saturated
finite case verification + strong induction on R):

Let [n odd] = n mod 2, B(n) = n + 4 + [n odd], R = y + w.

EXCEPTIONS (13 small-n breaks):
  (n,w)=(1,3): Zeros(4,1)   (1,6): C(1)   (1,7): Zeros(2,1)   (1,8): C(1)
  (n,w)=(3,5): SAT(B(3))    (3,7): C(1)   (3,8): C(1)   (3,9): SAT(B(3)+2)
  (n,w)=(2,4): Ones(3,0)    (2,6): C(0)   (2,7): C(0)   (2,8): Ones(1,0)
  (n,w)=(4,8): C(0)

(A) w <= 0 or w in {2,3,4,6,7,8}   ["SAT law"]:
      I = 2[R odd] if R < B(n) else [n odd]
(B) w = 1:
      n odd:  I = 1
      n even: I = 1 (y<=n+3) / 2 (y=n+4) / 0 (y>=n+5)      [Ones(n+4)]
(C) w = 5:
      n odd:  I = 1
      n even: I = 1 (y<=n-1) / 2 (y=n) / 0 (y>=n+1)        [Ones(n)]
(D) n odd, w >= 9 (w odd -> falls to else):
      even w, 10 <= w <= n+3:  I = 0 (y<=n-5) / 2 (y=n-4) / 1 (y>=n-3)  [Zeros(n-4)]
      w = n+5:                 I = 0 (y<=n-7) / 2 (y=n-6) / 1 (y>=n-5)  [Zeros(n-6)]
      w = n+7:                 I = 0 (y<=n-9) / 2 (y=n-8) / 1 (y>=n-7)  [Zeros(n-8)]
      otherwise:               I = 1
(E) n even, w >= 9:
      odd w, 9 <= w <= n+3:    I = 1 (y<=n-5) / 2 (y=n-4) / 0 (y>=n-3)  [Ones(n-4)]
      w = n+5:                 I = 1 (y<=n-7) / 2 (y=n-6) / 0 (y>=n-5)  [Ones(n-6)]
      w = n+7:                 I = 1 (y<=n-9) / 2 (y=n-8) / 0 (y>=n-7)  [Ones(n-8)]
      otherwise:               I = 0

Degenerate Ones/Zeros with negative k collapse to the constant tail and
reproduce the small-n constants (e.g. n=6, w=11=n+5 -> Ones(0,0) = 2@y=0;
n=4, w=9=n+5 -> Ones(-2,0) = C(0)). The 13 exceptions are exactly the
small-n cases where a staircase step (w>=n+5) or its shadow collides with
the SAT band {6,7,8} / special w in {1,5}, plus (1,3),(2,4),(3,9),(4,8).

Base R=0: falls in (A) SAT with R=0 < B(n) -> 0 = H(0,X,z). Consistent.

Engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d).
Finite verification windows only; no 11x11 claim; verdicts untouched.
"""


def I_pred(w, n, y):
    """Five-pile closed form: H(y+w, (n,1,1,1,1), y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    c = n % 2
    B = n + 4 + c
    # exceptions
    if n == 1 and w == 3:
        return 0 if y <= 3 else (2 if y == 4 else 1)          # Zeros(4,1)
    if n == 1 and w == 6:
        return 1
    if n == 1 and w == 7:
        return 0 if y <= 1 else (2 if y == 2 else 1)           # Zeros(2,1)
    if n == 1 and w == 8:
        return 1
    if n == 3 and w == 5:
        return 2 * (R % 2) if R < B else c                    # SAT(B(3))
    if n == 3 and w == 7:
        return 1
    if n == 3 and w == 8:
        return 1
    if n == 3 and w == 9:
        return 2 * (R % 2) if R < B + 2 else c                # SAT(B+2)
    if n == 2 and w == 4:
        return 1 if y <= 2 else (2 if y == 3 else 0)          # Ones(3,0)
    if n == 2 and w == 6:
        return 0
    if n == 2 and w == 7:
        return 0
    if n == 2 and w == 8:
        return 1 if y <= 0 else (2 if y == 1 else 0)          # Ones(1,0)
    if n == 4 and w == 8:
        return 0
    # (A) SAT region
    if w <= 0 or w in (2, 3, 4, 6, 7, 8):
        return 2 * (R % 2) if R < B else c
    # (B) w = 1
    if w == 1:
        if n % 2 == 1:
            return 1
        if y <= n + 3:
            return 1
        if y == n + 4:
            return 2
        return 0
    # (C) w = 5
    if w == 5:
        if n % 2 == 1:
            return 1
        if y <= n - 1:
            return 1
        if y == n:
            return 2
        return 0
    # (D) n odd, w >= 9
    if n % 2 == 1:
        if w % 2 == 0 and 10 <= w <= n + 3:
            if y <= n - 5:
                return 0
            if y == n - 4:
                return 2
            return 1
        if w == n + 5:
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
        return 1
    # (E) n even, w >= 9
    else:
        if w % 2 == 1 and 9 <= w <= n + 3:
            if y <= n - 5:
                return 1
            if y == n - 4:
                return 2
            return 0
        if w == n + 5:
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
        return 0


def I_path(w, n, y):
    """I_pred with decision-path trace. Returns (value, path)."""
    R = y + w
    if R < 0:
        return None, ("R<0",)
    c = n % 2
    B = n + 4 + c
    if n == 1 and w == 3:
        return (0 if y <= 3 else (2 if y == 4 else 1)), ("X", "1,3")
    if n == 1 and w == 6:
        return 1, ("X", "1,6")
    if n == 1 and w == 7:
        return (0 if y <= 1 else (2 if y == 2 else 1)), ("X", "1,7")
    if n == 1 and w == 8:
        return 1, ("X", "1,8")
    if n == 3 and w == 5:
        return (2 * (R % 2) if R < B else c), ("X", "3,5")
    if n == 3 and w == 7:
        return 1, ("X", "3,7")
    if n == 3 and w == 8:
        return 1, ("X", "3,8")
    if n == 3 and w == 9:
        return (2 * (R % 2) if R < B + 2 else c), ("X", "3,9")
    if n == 2 and w == 4:
        return (1 if y <= 2 else (2 if y == 3 else 0)), ("X", "2,4")
    if n == 2 and w == 6:
        return 0, ("X", "2,6")
    if n == 2 and w == 7:
        return 0, ("X", "2,7")
    if n == 2 and w == 8:
        return (1 if y <= 0 else (2 if y == 1 else 0)), ("X", "2,8")
    if n == 4 and w == 8:
        return 0, ("X", "4,8")
    if w <= 0 or w in (2, 3, 4, 6, 7, 8):
        if R < B:
            return 2 * (R % 2), ("A", "ramp")
        return c, ("A", "tail")
    if w == 1:
        if n % 2 == 1:
            return 1, ("B", "odd")
        if y <= n + 3:
            return 1, ("B", "even", "y<=n+3")
        if y == n + 4:
            return 2, ("B", "even", "y=n+4")
        return 0, ("B", "even", "y>=n+5")
    if w == 5:
        if n % 2 == 1:
            return 1, ("C", "odd")
        if y <= n - 1:
            return 1, ("C", "even", "y<=n-1")
        if y == n:
            return 2, ("C", "even", "y=n")
        return 0, ("C", "even", "y>=n+1")
    if n % 2 == 1:
        if w % 2 == 0 and 10 <= w <= n + 3:
            if y <= n - 5:
                return 0, ("D", "Z4", "y<=n-5")
            if y == n - 4:
                return 2, ("D", "Z4", "y=n-4")
            return 1, ("D", "Z4", "y>=n-3")
        if w == n + 5:
            if y <= n - 7:
                return 0, ("D", "Z6", "y<=n-7")
            if y == n - 6:
                return 2, ("D", "Z6", "y=n-6")
            return 1, ("D", "Z6", "y>=n-5")
        if w == n + 7:
            if y <= n - 9:
                return 0, ("D", "Z8", "y<=n-9")
            if y == n - 8:
                return 2, ("D", "Z8", "y=n-8")
            return 1, ("D", "Z8", "y>=n-7")
        return 1, ("D", "else",)
    else:
        if w % 2 == 1 and 9 <= w <= n + 3:
            if y <= n - 5:
                return 1, ("E", "O4", "y<=n-5")
            if y == n - 4:
                return 2, ("E", "O4", "y=n-4")
            return 0, ("E", "O4", "y>=n-3")
        if w == n + 5:
            if y <= n - 7:
                return 1, ("E", "O6", "y<=n-7")
            if y == n - 6:
                return 2, ("E", "O6", "y=n-6")
            return 0, ("E", "O6", "y>=n-5")
        if w == n + 7:
            if y <= n - 9:
                return 1, ("E", "O8", "y<=n-9")
            if y == n - 8:
                return 2, ("E", "O8", "y=n-8")
            return 0, ("E", "O8", "y>=n-7")
        return 0, ("E", "else",)
