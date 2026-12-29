#!/usr/bin/env python3
"""jmap.py - CONJECTURED COMPLETE CLOSED FORM for the six-pile family
J_w(n,y) = H(y+w, (n,1,1,1,1,1), y), diagonal coords w = R - z (K3739 candidate).
j=4 step of the reference-row tower: (n,1^{j+1}), j=4.

Engine semantics (pin 447f639d) for X = (n,1,1,1,1,1):
  - stone removal from pile n (n>=2): child (n-1,1,1,1,1,1) at (R-1, z) -> J_{w-1}(n-1, y)
  - removal of a 1-pile:            child (n,1,1,1,1)  at (R-1, z+1) -> I_{w-2}(n, y+1)
    (I = K3738 five-pile closed form, proved)
  - z-hand (y>=1):                  1 ^ J_w(n, y-1)

COMPLETE MAP (observed n<=22, -4<=w<=36, y<=150; to be proved by saturated
finite case verification + strong induction on R):

Let [n even] = 1 - n mod 2, B(n) = n + 5 + [n even], R = y + w.

EXCEPTIONS (10 small-n breaks):
  (n,w)=(1,3): C(0)   (1,5): Ones(4,0)   (1,9): Ones(2,0)
  (n,w)=(2,4): C(1)   (2,6): Zeros(3,1)   (2,10): SAT(12)
  (n,w)=(3,5): SAT(B(3))   (3,7): Ones(2,0)   (3,9): C(0)   (3,11): SAT(12)

(A) w <= 0 or w in {2,3,4,6,7,8,10,11}   ["SAT law"]:
      J = 2[R odd] if R < B(n) else [n even]
(B) w = 1:
      n odd:  J = 1 (y<=n+4) / 2 (y=n+5) / 0 (y>=n+6)          [Ones(n+5)]
      n even: J = 1
(C) w = 5:
      n odd:  J = 1 (y<=n) / 2 (y=n+1) / 0 (y>=n+2)            [Ones(n+1)]
      n even: J = 1
(D) w = 9:
      n odd:  J = 1 (y<=n-4) / 2 (y=n-3) / 0 (y>=n-2)          [Ones(n-3)]
      n even: J = 1
(E) n odd, w >= 12 even (or odd w -> else):
      even w, 12 <= w <= n+5:  J = 1 (y<=n-7) / 2 (y=n-6) / 0 (y>=n-5)  [Ones(n-6)]
      w = n+7:                 J = 1 (y<=n-9) / 2 (y=n-8) / 0 (y>=n-7)  [Ones(n-8)]
      w = n+9:                 J = 1 (y<=n-11) / 2 (y=n-10) / 0 (y>=n-9) [Ones(n-10)]
      otherwise:               J = 0
(F) n even, w >= 13 odd (or even w -> else):
      odd w, 13 <= w <= n+5:   J = 0 (y<=n-7) / 2 (y=n-6) / 1 (y>=n-5)  [Zeros(n-6)]
      w = n+7:                 J = 0 (y<=n-9) / 2 (y=n-8) / 1 (y>=n-7)  [Zeros(n-8)]
      w = n+9:                 J = 0 (y<=n-11) / 2 (y=n-10) / 1 (y>=n-9) [Zeros(n-10)]
      otherwise:               J = 1

Degenerate Ones/Zeros with negative k collapse to the constant tail and
reproduce the small-n constants. Empty SAT ramps (w >= B(n)) collapse to
the constant tail as well.

Base R=0: falls in (A) SAT with R=0 < B(n) -> 0 = H(0,X,z). Consistent.

Engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d).
Finite verification windows only; no 11x11 claim; verdicts untouched.
"""


def J_pred(w, n, y):
    """Six-pile closed form: H(y+w, (n,1,1,1,1,1), y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    c = 1 - n % 2
    B = n + 5 + c
    # exceptions
    if n == 1 and w == 3:
        return 0
    if n == 1 and w == 5:
        return 1 if y <= 3 else (2 if y == 4 else 0)          # Ones(4,0)
    if n == 1 and w == 9:
        return 1 if y <= 1 else (2 if y == 2 else 0)          # Ones(2,0)
    if n == 2 and w == 4:
        return 1
    if n == 2 and w == 6:
        return 0 if y <= 2 else (2 if y == 3 else 1)          # Zeros(3,1)
    if n == 2 and w == 10:
        return 2 * (R % 2) if R < 12 else c                    # SAT(12)
    if n == 3 and w == 5:
        return 2 * (R % 2) if R < B else c                    # SAT(B(3))
    if n == 3 and w == 7:
        return 1 if y <= 1 else (2 if y == 2 else 0)          # Ones(2,0)
    if n == 3 and w == 9:
        return 0
    if n == 3 and w == 11:
        return 2 * (R % 2) if R < 12 else c                    # SAT(12)
    # (A) SAT region
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11):
        return 2 * (R % 2) if R < B else c
    # (B) w = 1
    if w == 1:
        if n % 2 == 1:
            if y <= n + 4:
                return 1
            if y == n + 5:
                return 2
            return 0
        return 1
    # (C) w = 5
    if w == 5:
        if n % 2 == 1:
            if y <= n:
                return 1
            if y == n + 1:
                return 2
            return 0
        return 1
    # (D) w = 9
    if w == 9:
        if n % 2 == 1:
            if y <= n - 4:
                return 1
            if y == n - 3:
                return 2
            return 0
        return 1
    # (E) n odd
    if n % 2 == 1:
        if w % 2 == 0 and 12 <= w <= n + 5:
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
        return 0
    # (F) n even
    else:
        if w % 2 == 1 and 13 <= w <= n + 5:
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
        return 1


def J_path(w, n, y):
    """J_pred with decision-path trace. Returns (value, path)."""
    R = y + w
    if R < 0:
        return None, ("R<0",)
    c = 1 - n % 2
    B = n + 5 + c
    if n == 1 and w == 3:
        return 0, ("X", "1,3")
    if n == 1 and w == 5:
        return (1 if y <= 3 else (2 if y == 4 else 0)), ("X", "1,5")
    if n == 1 and w == 9:
        return (1 if y <= 1 else (2 if y == 2 else 0)), ("X", "1,9")
    if n == 2 and w == 4:
        return 1, ("X", "2,4")
    if n == 2 and w == 6:
        return (0 if y <= 2 else (2 if y == 3 else 1)), ("X", "2,6")
    if n == 2 and w == 10:
        return (2 * (R % 2) if R < 12 else c), ("X", "2,10")
    if n == 3 and w == 5:
        return (2 * (R % 2) if R < B else c), ("X", "3,5")
    if n == 3 and w == 7:
        return (1 if y <= 1 else (2 if y == 2 else 0)), ("X", "3,7")
    if n == 3 and w == 9:
        return 0, ("X", "3,9")
    if n == 3 and w == 11:
        return (2 * (R % 2) if R < 12 else c), ("X", "3,11")
    if w <= 0 or w in (2, 3, 4, 6, 7, 8, 10, 11):
        if R < B:
            return 2 * (R % 2), ("A", "ramp")
        return c, ("A", "tail")
    if w == 1:
        if n % 2 == 1:
            if y <= n + 4:
                return 1, ("B", "odd", "y<=n+4")
            if y == n + 5:
                return 2, ("B", "odd", "y=n+5")
            return 0, ("B", "odd", "y>=n+6")
        return 1, ("B", "even")
    if w == 5:
        if n % 2 == 1:
            if y <= n:
                return 1, ("C", "odd", "y<=n")
            if y == n + 1:
                return 2, ("C", "odd", "y=n+1")
            return 0, ("C", "odd", "y>=n+2")
        return 1, ("C", "even")
    if w == 9:
        if n % 2 == 1:
            if y <= n - 4:
                return 1, ("D", "odd", "y<=n-4")
            if y == n - 3:
                return 2, ("D", "odd", "y=n-3")
            return 0, ("D", "odd", "y>=n-2")
        return 1, ("D", "even")
    if n % 2 == 1:
        if w % 2 == 0 and 12 <= w <= n + 5:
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
        if w == n + 9:
            if y <= n - 11:
                return 1, ("E", "O10", "y<=n-11")
            if y == n - 10:
                return 2, ("E", "O10", "y=n-10")
            return 0, ("E", "O10", "y>=n-9")
        return 0, ("E", "else",)
    else:
        if w % 2 == 1 and 13 <= w <= n + 5:
            if y <= n - 7:
                return 0, ("F", "Z6", "y<=n-7")
            if y == n - 6:
                return 2, ("F", "Z6", "y=n-6")
            return 1, ("F", "Z6", "y>=n-5")
        if w == n + 7:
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
        return 1, ("F", "else",)
