#!/usr/bin/env python3
"""closedforms.py - COMPLETE CLOSED FORMS for the single-pile family D and the
two-pile (n,1) family E, plus the transfer-gate failure predicate (K3734).

Diagonal coordinates: for a position family X_n, the value H(R, X_n, z) is
parametrized by w = R - z (diagonal index), n (pile parameter), y = z.
D_w(n,y) = H(y+w, (n,), y)   (single pile)
E_w(n,y) = H(y+w, (n,1), y)  (two piles n,1)

Engine semantics (pin 447f639d): stone removal from pile x>=2 keeps z and
decrements R (w -> w-1); removing a 1-pile increments z (single-pile family:
w -> w-2 in child coords); the z-hand move is 1 ^ H(R-1, X, z-1) (w invariant).

THEOREM D (single-pile complete map), for all R>=0, n>=1, z>=0, w=R-z:
  w <= 0:            H = 2*[R odd]               if R <  n + [n odd]
                     H = n mod 2                if R >= n + [n odd]
  w >= n:            H = n mod 2
  1 <= w <= n-1:
    w odd, n odd:    H = 1
    w odd, n even:   H = 1 (z<=n-1) / 2 (z=n) / 0 (z>=n+1)
    w even, n even:  H = 0
    w even, n odd:   H = 0 (z<=n-1) / 2 (z=n) / 1 (z>=n+1)

THEOREM E (two-pile (n,1) complete map), same coords:
  w <= 0:            H = 2*[R odd]               if R <= n + [n even]
                     H = [n even]               if R >  n + [n even]
  w >= 1, n <= w-2:  H = [n even]
  w = 1:             n even: H = 1
                     n odd:  H = 1 (z<=n) / 2 (z=n+1) / 0 (z>=n+2)
  w = 2:             n = 1:  H = 0
                     n >= 2: H = 2*[z odd]  (z <= n-2+[n even]) / [n even]
  w = 3:             n = 1:  H = 0
                     n >= 2: H = 2*[z even] (z <= n-3+[n even]) / [n even]
  w >= 4:            n ≡ w (mod 2): H = [n even]
                     n ≢ w (mod 2) (then n >= w-1):
                       H = [n odd] (z<=n-3) / 2 (z=n-2) / [n even] (z>=n-1)

GATE CLAIM (K3733 closed form, now a corollary of D+E; valid for k>=4):
  GATE(R',k,z) fails iff
    [z=0 and R' in {2,3}] or
    [z odd and R'=z+1 and z <= k-2-[k even]] or
    [k odd and z=k-1 and R'=k]
  where the gate quantities are a = E_{R'-z}(k-2, z),
  h = E_{R'-z+1}(k-1, z-1), s = D_{R'-z-1}(k-1, z+1),
  fail iff s == mex({a} u {1^h}).
  k=3 exception map: actual failures {(R',z)} = {(2,0),(2,1),(3,2)};
  the claim additionally predicts (3,0), which does NOT fail.

Proof methodology (both theorems): saturated finite case verification.
The closed form P satisfies the engine recursion identity
  P(parent) == mex(P(children))  (children per engine semantics)
at EVERY point of a window; the truth of the identity depends only on a
finite "signature" (predicate combination); nested windows produce a
saturated signature set with no new signatures; hence the identity holds
for all (w,n,y); with the base case H(0,X,z)=0 the closed form is exact
everywhere by strong induction on R.  Direct anchor checks against the
pinned engine confirm the forms independently.

Engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d).
Finite verification windows only; no 11x11 claim; verdicts untouched.
"""


def D_pred(w, n, y):
    """Single-pile closed form: H(y+w, (n,), y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    if w <= 0:
        return 2 * (R % 2) if R < n + (n % 2) else n % 2
    if w >= n:
        return n % 2
    if w % 2 == 1:
        if n % 2 == 1:
            return 1
        return 1 if y <= n - 1 else (2 if y == n else 0)
    else:
        if n % 2 == 0:
            return 0
        return 0 if y <= n - 1 else (2 if y == n else 1)


def E_pred(w, n, y):
    """Two-pile (n,1) closed form: H(y+w, (n,1), y). None if R<0."""
    R = y + w
    if R < 0:
        return None
    if w <= 0:
        return 2 * (R % 2) if R <= n + (1 - n % 2) else 1 - n % 2
    if n <= w - 2:
        return 1 - n % 2
    if w == 1:
        if n % 2 == 0:
            return 1
        if y <= n:
            return 1
        if y == n + 1:
            return 2
        return 0
    if w == 2:
        if n == 1:
            return 0
        return 2 * (y % 2) if y <= n - 2 + (1 - n % 2) else 1 - n % 2
    if w == 3:
        if n == 1:
            return 0
        return 2 * (1 - y % 2) if y <= n - 3 + (1 - n % 2) else 1 - n % 2
    if n % 2 == w % 2:
        return 1 - n % 2
    if y <= n - 3:
        return n % 2
    if y == n - 2:
        return 2
    return 1 - n % 2


def gate_claim(Rp, k, z):
    """K3733 gate closed form (k>=4)."""
    if z == 0:
        return Rp in (2, 3)
    if z % 2 == 1:
        return Rp == z + 1 and z <= k - 2 - (1 if k % 2 == 0 else 0)
    if k % 2 == 1 and z == k - 1:
        return Rp == k
    return False


def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g


def gate_fail_closed(Rp, k, z):
    """Gate failure from the closed forms (D+E theorems)."""
    w = Rp - z
    a = E_pred(w, k - 2, z)
    s = D_pred(w - 1, k - 1, z + 1)
    opts = {a}
    if z >= 1:
        opts.add(1 ^ E_pred(w + 1, k - 1, z - 1))
    return s == mex(opts)
