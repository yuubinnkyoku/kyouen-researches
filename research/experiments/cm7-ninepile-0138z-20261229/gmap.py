#!/usr/bin/env python3
"""gmap.py - CONJECTURED COMPLETE CLOSED FORM for the four-pile family
G_w(n,y) = H(y+w, (n,1,1,1), y), diagonal coords w = R - z (K3736 candidate).
j=2 step of the reference-row tower: (n,1^{j+1}), j=2.

Engine semantics (pin 447f639d) for X = (n,1,1,1):
  - stone removal from pile n (n>=2): child (n-1,1,1,1) at (R-1, z) -> G_{w-1}(n-1, y)
  - removal of a 1-pile:            child (n,1,1)  at (R-1, z+1) -> F_{w-2}(n, y+1)
    (F = K3735 three-pile closed form, proved)
  - z-hand (y>=1):                  1 ^ G_w(n, y-1)

COMPLETE MAP (observed n<=22, w<=29, y<=150; to be proved by saturated
finite case verification + strong induction on R):

Let [n even] = 1 - n mod 2, B(n) = n + 3 + [n even], R = y + w.

(A) w <= 0 or w in {2,3,4}   ["SAT law"]:
      exceptions: (n,w)=(1,3) -> 0 (constant); (n,w)=(2,4) -> 1 (constant)
      otherwise:  G = 2[R odd] if R < B(n) else [n even]
(B) w = 1:
      n odd:  G = 1 (y <= n+2) / 2 (y = n+3) / 0 (y >= n+4)      [Ones(n+3)]
      n even: G = 1
(C) w = 5:
      n even: G = 1
      n = 1:  G = 1 (y <= 1) / 2 (y = 2) / 0 (y >= 3)            [Ones(2)]
      n = 3:  G = 2 (y = 0) / 0 (y >= 1)                        [SAT B(3)=6]
      n odd >= 5: G = 1 (y <= n-2) / 2 (y = n-1) / 0 (y >= n)    [Ones(n-1)]
(D) w in {6,7}:
      exceptions: (n,w)=(2,6) and (3,7) use boundary B(n)+2 = 8
      otherwise: G = 2[R odd] if R < B(n) else [n even]
(E) w >= 8:
      n odd,  w even, w <= n+3:      G = 1 (y<=n-5) / 2 (y=n-4) / 0 (y>=n-3)  [Ones(n-4)]
      n odd,  w = n+5:               G = 1 (y<=n-7) / 2 (y=n-6) / 0 (y>=n-5)  [Ones(n-6)]
      n odd,  otherwise:            G = 0
      n even, w odd, 9 <= w <= n+4:  G = 0 (y<=n-5) / 2 (y=n-4) / 1 (y>=n-3)  [Zeros(n-4)]
      n even, w = n+5:               G = 0 (y<=n-7) / 2 (y=n-6) / 1 (y>=n-5)  [Zeros(n-6)]
      n even, otherwise:            G = 1

Degenerate cases of Ones/Zeros with negative k collapse to the constant tail,
which reproduces the observed constants at small n.

Base R=0: falls in (A) SAT with R=0 < B(n) -> 0 = H(0,X,z). Consistent.

Engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d).
Finite verification windows only; no 11x11 claim; verdicts untouched.
"""


def G_pred(w, n, y):
    """Four-pile closed form: H(y+w, (n,1,1,1), y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    c = 1 - n % 2
    B = n + 3 + c
    # (A) SAT region
    if w <= 0 or w in (2, 3, 4):
        if n == 1 and w == 3:
            return 0
        if n == 2 and w == 4:
            return 1
        return 2 * (R % 2) if R < B else c
    # (B) w = 1
    if w == 1:
        if n % 2 == 1:
            if y <= n + 2:
                return 1
            if y == n + 3:
                return 2
            return 0
        return 1
    # (C) w = 5
    if w == 5:
        if n % 2 == 0:
            return 1
        if n == 1:
            return 1 if y <= 1 else (2 if y == 2 else 0)
        if n == 3:
            return 2 if y == 0 else 0
        if y <= n - 2:
            return 1
        if y == n - 1:
            return 2
        return 0
    # (D) w in {6,7}
    if w in (6, 7):
        if (n == 2 and w == 6) or (n == 3 and w == 7):
            return 2 * (R % 2) if R < 8 else c
        return 2 * (R % 2) if R < B else c
    # (E) w >= 8
    if n % 2 == 1:
        if w % 2 == 0 and w <= n + 3:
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
        return 0
    else:
        if w % 2 == 1 and 9 <= w <= n + 4:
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
        return 1


def G_path(w, n, y):
    """G_pred with decision-path trace. Returns (value, path)."""
    R = y + w
    if R < 0:
        return None, ("R<0",)
    c = 1 - n % 2
    B = n + 3 + c
    if w <= 0 or w in (2, 3, 4):
        if n == 1 and w == 3:
            return 0, ("A", "X13")
        if n == 2 and w == 4:
            return 1, ("A", "X24")
        if R < B:
            return 2 * (R % 2), ("A", "SAT", "ramp")
        return c, ("A", "SAT", "tail")
    if w == 1:
        if n % 2 == 1:
            if y <= n + 2:
                return 1, ("B", "odd", "y<=n+2")
            if y == n + 3:
                return 2, ("B", "odd", "y=n+3")
            return 0, ("B", "odd", "y>=n+4")
        return 1, ("B", "even")
    if w == 5:
        if n % 2 == 0:
            return 1, ("C", "even")
        if n == 1:
            if y <= 1:
                return 1, ("C", "n=1", "y<=1")
            if y == 2:
                return 2, ("C", "n=1", "y=2")
            return 0, ("C", "n=1", "y>=3")
        if n == 3:
            return (2 if y == 0 else 0), ("C", "n=3",)
        if y <= n - 2:
            return 1, ("C", "odd", "y<=n-2")
        if y == n - 1:
            return 2, ("C", "odd", "y=n-1")
        return 0, ("C", "odd", "y>=n")
    if w in (6, 7):
        if (n == 2 and w == 6) or (n == 3 and w == 7):
            if R < 8:
                return 2 * (R % 2), ("D", "X", "ramp")
            return c, ("D", "X", "tail")
        if R < B:
            return 2 * (R % 2), ("D", "SAT", "ramp")
        return c, ("D", "SAT", "tail")
    if n % 2 == 1:
        if w % 2 == 0 and w <= n + 3:
            if y <= n - 5:
                return 1, ("E", "O1", "y<=n-5")
            if y == n - 4:
                return 2, ("E", "O1", "y=n-4")
            return 0, ("E", "O1", "y>=n-3")
        if w == n + 5:
            if y <= n - 7:
                return 1, ("E", "O2", "y<=n-7")
            if y == n - 6:
                return 2, ("E", "O2", "y=n-6")
            return 0, ("E", "O2", "y>=n-5")
        return 0, ("E", "O3",)
    else:
        if w % 2 == 1 and 9 <= w <= n + 4:
            if y <= n - 5:
                return 0, ("E", "Z1", "y<=n-5")
            if y == n - 4:
                return 2, ("E", "Z1", "y=n-4")
            return 1, ("E", "Z1", "y>=n-3")
        if w == n + 5:
            if y <= n - 7:
                return 0, ("E", "Z2", "y<=n-7")
            if y == n - 6:
                return 2, ("E", "Z2", "y=n-6")
            return 1, ("E", "Z2", "y>=n-5")
        return 1, ("E", "Z3",)
