"""law48.py - Row_4 master classification law, EXTENDED to k<=8.

Extends law4 (proven k<=6, K3771) with the j=7,8 second-order Lambda
table (mined from the k=7,8 census, s<=40, zero OTHER forms):

  j=7 core: Lambda = -23 (no 2s in core) / -21 (>=1 two)
  j=8 core: Lambda = -33 (w=0,th=0) / -31 (w=0,th>=1) / -29 (w=1)
            / -27 (w>=2)   [w = #2s, th = #3s in core]

All other rules (k<=3 forms, exceptions, all-ones, all-2s j>=5, tau =
Lambda - 4o - t, P iff tau>=0 else AS) are inherited from law4.
"""
from law4 import law4, form_vals, Lam, LAM_EXC

def Lam2(core):
    """Extended Lambda for j in {7,8}; falls back to Lam (law4) for j<=6."""
    j = len(core)
    if j <= 6:
        return Lam(core)
    w = core.count(2)
    th = core.count(3)
    if j == 7:
        return -23 if w == 0 else -21
    if j == 8:
        if w == 0:
            return -33 if th == 0 else -31
        if w == 1:
            return -29
        return -27
    raise ValueError("j>8 out of scope")

def law48(X):
    """Form tuple for Row_4(X, .), k<=8. X: sorted-desc tuple (may be empty)."""
    k = len(X)
    if k <= 6:
        return law4(X)
    s = sum(X); n = max(X)
    if n == 1:
        return ("AS", None)          # all-ones
    o = X.count(1)
    core = tuple(p for p in X if p > 1)
    j = len(core)
    if all(p == 2 for p in core) and j >= 5:
        return ("AS", None)          # all-2s core rule (as in law4)
    t = 2 * n - (s + k - 1)
    tau = Lam2(core) - 4 * o - t
    return ("P", tau) if tau >= 0 else ("AS", None)
