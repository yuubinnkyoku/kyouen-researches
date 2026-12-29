"""law48_table.py - VERBATIM copy of the published K3774 law48.py
(research/experiments/row4-master-1020z-20261229/law48.py, blob d612b189...),
for cross-derivation against the master formula (law49)."""
from law4 import law4, form_vals, Lam, LAM_EXC

def Lam2(core):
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
    k = len(X)
    if k <= 6:
        return law4(X)
    s = sum(X); n = max(X)
    if n == 1:
        return ("AS", None)
    o = X.count(1)
    core = tuple(p for p in X if p > 1)
    j = len(core)
    if all(p == 2 for p in core) and j >= 5:
        return ("AS", None)
    t = 2 * n - (s + k - 1)
    tau = Lam2(core) - 4 * o - t
    return ("P", tau) if tau >= 0 else ("AS", None)
