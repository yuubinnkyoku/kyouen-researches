"""law4.py - Row_4 master classification law (v2, family form).

Forms (sigma = s mod 2 of the comp in question):
  AS        : constant sigma
  P(tau)   : 1-sigma for y<tau, 2 at y=tau, sigma after   (tau>=0)
  D(tau)   : 2 at y=tau only
  E         : 2 at 0, 1-sigma at 1, 2 at 2, sigma after
  F2        : 1-sigma,2,1-sigma,2 at y=0..3, sigma after
  F3        : 2 at y=0, 2 at y=2, sigma elsewhere
  W(a,b)    : 2 at y=a and y=b
  S1        : sigma,sigma,sigma,1-sigma,2,sigma...  ((1,))
  S3        : sigma,1-sigma,2,1-sigma,2,sigma...    ((3,))

Law: see NOTES. Family band: tau = Lambda(core) - 4*o - t  (k>=4 slices).
"""
def B(X): return sum(X) + len(X) - 1

LAM_EXC = {
    (2,): 7, (3,): 9,
    (2,2): 3, (3,2): 5, (3,3): 5,
    (2,2,2): -1, (2,2,2,2): -5,
}

def Lam(core):
    if core in LAM_EXC: return LAM_EXC[core]
    j = len(core)
    if j == 1: return 11
    if j == 2: return 7
    if j == 3: return 1
    return 21 - 6*j

def law4(X):
    """Form tuple for Row_4(X, .). X: sorted-desc tuple (may be empty)."""
    if len(X) == 0:
        return ("AS", None)   # Row_4((), .) == 0 (engine base semantics)
    s = sum(X); k = len(X); n = max(X)
    t = 2*n - B(X); o = X.count(1)
    # ---- k=1 ----
    if k == 1:
        if X == (1,): return ("S1", None)
        if X == (2,): return ("D", 3)
        if X == (3,): return ("S3", None)
        if X == (4,): return ("W", (1,3))
        return ("AS", None)
    # ---- k=2 ----
    if k == 2:
        a, b = X
        d = a - b
        if d >= 5: return ("AS", None)
        if d == 4: return ("F3", None)
        if d == 3: return ("F2", None)
        if d == 2: return ("P", 4)
        if d == 1: return ("F2", None) if b == 1 else ("P", 5)
        # d == 0
        if b == 1: return ("D", 2)
        if b == 2: return ("P", 4)
        return ("P", 6)
    # ---- all-ones k>=3 ----
    if n == 1:
        return ("AS", None)
    # ---- k=3 ----
    if k == 3:
        if X == (2,2,2): return ("D", 1)
        if X == (2,2,1): return ("E", None)
        if X == (2,1,1): return ("D", 1)
        # (1,1,1) covered by all-ones AS
        C = -1 if o == 0 else 1
        tau = C - t
        if tau >= 3: return ("P", tau)
        if tau == 2: return ("E", None)
        if tau == 1: return ("D", 1)
        return ("AS", None)
    # ---- k>=4 family law ----
    core = tuple(p for p in X if p > 1)
    j = len(core)
    if j == len(core) and core and all(p == 2 for p in core) and j >= 5:
        return ("AS", None)   # (2^j,1^o), j>=5: all-AS
    tau = Lam(core) - 4*o - t
    return ("P", tau) if tau >= 0 else ("AS", None)

def form_vals(f, sig, ymax):
    """Materialize form values 0..ymax (robust to small ymax)."""
    kind, p = f
    need = ymax + 1
    if kind == "P" and p is not None: need = max(need, p+1)
    if kind == "D" and p is not None: need = max(need, p+1)
    if kind in ("E","F2","F3","W","S1","S3"): need = max(need, 5)
    v = [sig]*need
    if kind == "AS": return v[:ymax+1]
    if kind == "P":
        for y in range(min(p, ymax+1)): v[y] = 1-sig
        if p < need: v[p] = 2
        return v[:ymax+1]
    if kind == "D":
        if p < need: v[p] = 2
        return v[:ymax+1]
    if kind == "E":
        v[0] = 2; v[1] = 1-sig; v[2] = 2
        return v[:ymax+1]
    if kind == "F2":
        v[0] = 1-sig; v[1] = 2; v[2] = 1-sig; v[3] = 2
        return v[:ymax+1]
    if kind == "F3":
        v[0] = 2; v[2] = 2
        return v[:ymax+1]
    if kind == "W":
        a, b = p
        if a < need: v[a] = 2
        if b < need: v[b] = 2
        return v[:ymax+1]
    if kind == "S1":
        v[3] = 1-sig; v[4] = 2
        return v[:ymax+1]
    if kind == "S3":
        v[1] = 1-sig; v[2] = 2; v[3] = 1-sig; v[4] = 2
        return v[:ymax+1]
    raise ValueError(kind)
