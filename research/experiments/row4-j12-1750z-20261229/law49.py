"""law49.py - Row_4 master classification law, MASTER FORMULA version (all j).

Unifies and strictly extends:
  - K3771 (k<=6 theorem): generic chain Lambda = 21-6j for j in {3..6},
    generic (11,7,1) for j in {1,2}, plus the exact-match exception table.
  - K3774 (k<=8 theorem): second-order (w,th) table for j in {7,8}.

Master formula (this session; derived from k=9,10,11 magnitude probes):
for a core c_1 >= ... >= c_j with j >= 7 (all values >= 2):

    Lambda(core) = h(j) + sum_i max(0, 2*(i - 4 - c_i)),
    h(j) = -j^2 + 5j - 9.

The correction term vanishes identically for j <= 6 (i <= 6, c_i >= 2),
and for j in {7,8} it reproduces the K3774 (w,th) table EXACTLY:
  j=7: -23 (w=0) / -21 (w>=1)          [only 2s at i>=7 contribute]
  j=8: -33 / -31 / -29 / -27           [2s at i>=7, 3s at i>=8]
For j=9 the 4s start substituting (i>=9), j=10 the 5s (i>=10), j=11 the
6s (i>=11): the "shortage substitution hierarchy" continues uniformly.
All other rules inherited unchanged from law4 (K3771).
"""
from law4 import form_vals, B

LAM_EXC = {
    (2,): 7, (3,): 9,
    (2,2): 3, (3,2): 5, (3,3): 5,
    (2,2,2): -1, (2,2,2,2): -5,
}
def Lam371(core):
    """K3771 Lambda for j<=6 cores (theorem)."""
    if core in LAM_EXC: return LAM_EXC[core]
    j = len(core)
    if j == 1: return 11
    if j == 2: return 7
    if j == 3: return 1
    return 21 - 6*j
def LamF(core):
    """Master Lambda for j>=7 cores (core sorted desc, values >= 2)."""
    j = len(core)
    h = -j*j + 5*j - 9
    corr = sum(2*(i-4-c) for i, c in enumerate(core, 1) if i-4-c > 0)
    return h + corr
def Lam49(core):
    if len(core) <= 6: return Lam371(core)
    return LamF(core)
def law49(X):
    """Form tuple for Row_4(X, .). X: any int tuple (sorted defensively)."""
    X = tuple(sorted(X, reverse=True))
    if len(X) == 0:
        return ("AS", None)
    s = sum(X); k = len(X); n = max(X)
    t = 2*n - B(X); o = X.count(1)
    if k == 1:
        if X == (1,): return ("S1", None)
        if X == (2,): return ("D", 3)
        if X == (3,): return ("S3", None)
        if X == (4,): return ("W", (1,3))
        return ("AS", None)
    if k == 2:
        a, b = X
        d = a - b
        if d >= 5: return ("AS", None)
        if d == 4: return ("F3", None)
        if d == 3: return ("F2", None)
        if d == 2: return ("P", 4)
        if d == 1: return ("F2", None) if b == 1 else ("P", 5)
        if b == 1: return ("D", 2)
        if b == 2: return ("P", 4)
        return ("P", 6)
    if n == 1:
        return ("AS", None)
    if k == 3:
        if X == (2,2,2): return ("D", 1)
        if X == (2,2,1): return ("E", None)
        if X == (2,1,1): return ("D", 1)
        C = -1 if o == 0 else 1
        tau = C - t
        if tau >= 3: return ("P", tau)
        if tau == 2: return ("E", None)
        if tau == 1: return ("D", 1)
        return ("AS", None)
    # k >= 4
    core = tuple(p for p in X if p > 1)
    j = len(core)
    if core and all(p == 2 for p in core) and j >= 5:
        return ("AS", None)
    tau = Lam49(core) - 4*o - t
    return ("P", tau) if tau >= 0 else ("AS", None)
