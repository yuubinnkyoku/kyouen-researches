#!/usr/bin/env python3
"""fmap.py - CONJECTURED COMPLETE CLOSED FORM for the three-pile family
F_w(n,y) = H(y+w, (n,1,1), y), diagonal coords w = R - z (K3735 candidate).

Engine semantics (pin 447f639d) for X = (n,1,1), value H(R,X,z), w=R-z:
  - stone removal from pile n (n>=2): child (n-1,1,1) at (R-1, z)   -> F_{w-1}(n-1, y)
  - removal of a 1-pile:            child (n,1)     at (R-1, z+1)   -> E_{w-2}(n, y+1)
  - z-hand (z>=1):                  1 ^ H(R-1, X, z-1)             -> 1 ^ F_w(n, y-1)
Automaton identity (validated 30,654 cells BAD=0 against the engine):
  F_w(n,y) = mex( {F_{w-1}(n-1,y)} [n>=2]  u  {E_{w-2}(n,y+1)}  u  {1^F_w(n,y-1)} [y>=1] )

COMPLETE MAP (observed n<=18, w<=25, y<=130; to be proved by saturated
finite case verification + strong induction on R):

Let [n odd] = n mod 2, B(n) = n + 2 + [n odd], R = y + w.

(A) w = 1:
      n odd:  F = 1
      n even: F = 1 (y <= n+1) / 2 (y = n+2) / 0 (y >= n+3)

(B) w <= 0 or 2 <= w <= 4   ["SAT law", exceptions X1, X2]:
      X1 (n,w)=(1,3): F = 0 (y<=1) / 2 (y=2) / 1 (y>=3)
      X2 (n,w)=(2,4): F = 1 (y=0) / 2 (y=1) / 0 (y>=2)
      otherwise:      F = 2[R odd] if R < B(n) else [n odd]

(C) w >= 5:
      (n,w) = (3,5):  F = 2[R odd] if R < 6 else 1     (SAT law, B(3)=6)
      n even, w odd, 5 <= w <= n+1:          F = 1 (y<=n-3) / 2 (y=n-2) / 0 (y>=n-1)
      n even, w = n+3 (n>=4):                F = 1 (y<=n-5) / 2 (y=n-4) / 0 (y>=n-3)
      n odd,  w even, 6 <= w <= n+1:         F = 0 (y<=n-3) / 2 (y=n-2) / 1 (y>=n-1)
      n odd,  w = n+3 (n>=5):                F = 0 (y<=n-5) / 2 (y=n-4) / 1 (y>=n-3)
      all other (n,w) with w >= 5:           F = [n odd]

Base R=0: falls in (B) SAT with R=0 < B(n) -> 2[R odd] = 0 = H(0,X,z). Consistent.

Engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d).
Finite verification windows only; no 11x11 claim; verdicts untouched.
"""


def F_pred(w, n, y):
    """Three-pile closed form: H(y+w, (n,1,1), y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    # (A) w = 1
    if w == 1:
        if n % 2 == 1:
            return 1
        if y <= n + 1:
            return 1
        if y == n + 2:
            return 2
        return 0
    # (B) SAT law region
    if w <= 0 or (2 <= w <= 4):
        if n == 1 and w == 3:
            return 0 if y <= 1 else (2 if y == 2 else 1)
        if n == 2 and w == 4:
            return 1 if y == 0 else (2 if y == 1 else 0)
        if R < n + 2 + (n % 2):
            return 2 * (R % 2)
        return n % 2
    # (C) w >= 5
    if n == 3 and w == 5:
        return 2 * (R % 2) if R < 6 else 1
    if n % 2 == 0:
        if w % 2 == 1 and w <= n + 1:
            if y <= n - 3:
                return 1
            if y == n - 2:
                return 2
            return 0
        if w == n + 3 and n >= 4:
            if y <= n - 5:
                return 1
            if y == n - 4:
                return 2
            return 0
        return 0
    else:
        if w % 2 == 0 and 6 <= w <= n + 1:
            if y <= n - 3:
                return 0
            if y == n - 2:
                return 2
            return 1
        if w == n + 3 and n >= 5:
            if y <= n - 5:
                return 0
            if y == n - 4:
                return 2
            return 1
        return 1


def F_path(w, n, y):
    """F_pred with decision-path trace. Returns (value, path) or (None, ())."""
    R = y + w
    if R < 0:
        return None, ("R<0",)
    path = []
    if w == 1:
        if n % 2 == 1:
            return 1, ("A", "n-odd")
        if y <= n + 1:
            return 1, ("A", "n-even", "y<=n+1")
        if y == n + 2:
            return 2, ("A", "n-even", "y=n+2")
        return 0, ("A", "n-even", "y>=n+3")
    if w <= 0 or (2 <= w <= 4):
        if n == 1 and w == 3:
            if y <= 1:
                return 0, ("B", "X1", "y<=1")
            if y == 2:
                return 2, ("B", "X1", "y=2")
            return 1, ("B", "X1", "y>=3")
        if n == 2 and w == 4:
            if y == 0:
                return 1, ("B", "X2", "y=0")
            if y == 1:
                return 2, ("B", "X2", "y=1")
            return 0, ("B", "X2", "y>=2")
        if R < n + 2 + (n % 2):
            return 2 * (R % 2), ("B", "SAT", "ramp")
        return n % 2, ("B", "SAT", "tail")
    if n == 3 and w == 5:
        if R < 6:
            return 2 * (R % 2), ("C", "35", "ramp")
        return 1, ("C", "35", "tail")
    if n % 2 == 0:
        if w % 2 == 1 and w <= n + 1:
            if y <= n - 3:
                return 1, ("C", "E1", "y<=n-3")
            if y == n - 2:
                return 2, ("C", "E1", "y=n-2")
            return 0, ("C", "E1", "y>=n-1")
        if w == n + 3 and n >= 4:
            if y <= n - 5:
                return 1, ("C", "E2", "y<=n-5")
            if y == n - 4:
                return 2, ("C", "E2", "y=n-4")
            return 0, ("C", "E2", "y>=n-3")
        return 0, ("C", "E3",)
    else:
        if w % 2 == 0 and 6 <= w <= n + 1:
            if y <= n - 3:
                return 0, ("C", "O1", "y<=n-3")
            if y == n - 2:
                return 2, ("C", "O1", "y=n-2")
            return 1, ("C", "O1", "y>=n-1")
        if w == n + 3 and n >= 5:
            if y <= n - 5:
                return 0, ("C", "O2", "y<=n-5")
            if y == n - 4:
                return 2, ("C", "O2", "y=n-4")
            return 1, ("C", "O2", "y>=n-3")
        return 1, ("C", "O3",)
