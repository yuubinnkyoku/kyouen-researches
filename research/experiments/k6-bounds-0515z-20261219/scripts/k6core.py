#!/usr/bin/env python3
"""k6core.py — k=6 (m = p^6 u) rung model: explicit t-normalized polynomials,
exact integer brute (direct + fast), calibration against actual lattice points.

Structure (Corollary Tka, K2649, here extended to k=6): |B| = 26, rungs
{0, x1..x6}, rung 0 has 2 points (0, +-H0), each other rung 4 points
(+-xj, +-Hj).  Class representatives z_j = p^j (c-di)^(6-j), j = 0..6;
in t = A/B normalization (scale u B^12):  z_j = (t-i)^(12-j) (t+i)^j,
rung r = 6-j,  x_r^s = Im(z_j), H_r^s = Re(z_j)  (signs are a convention:
each rung contains all 4 sign combinations, so the point set is invariant
under sign flips; x_0 = 0 since z_6 = (t^2+1)^6 is real).

W = min over 5-subsets of max(xspan, yspan); D = same in (u,v) = (x-y, x+y).
All arithmetic exact (integers / Fractions). Deterministic.

Fast exact brute (WD_fast): W is always a pairwise coordinate difference of
the optimal subset, and feasibility "exists 5 points in a w x w box" is
monotone in w, so W = min{candidate w : feasible(w)} over the O(n^2)
candidate differences (binary search).  Same for D in (u, v).
Cross-checked against the direct C(26,5) enumeration (brute_WD_int).
"""
from fractions import Fraction as Fr
from itertools import combinations
from bisect import bisect_right

DEG = 12
K = 6
NPTS = 26

def _cmul(p, q):
    pr, pi = p; qr, qi = q
    n = len(pr) + len(qr) - 1
    re = [0] * n; im = [0] * n
    for i, a in enumerate(pr):
        for j, b in enumerate(qr):
            re[i + j] += a * b
        for j, b in enumerate(qi):
            im[i + j] += a * b
    for i, a in enumerate(pi):
        for j, b in enumerate(qr):
            im[i + j] += a * b
        for j, b in enumerate(qi):
            re[i + j] -= a * b
    return (re, im)

def zpoly(j, k=K):
    """z_j = (t-i)^(2k-j) (t+i)^j as (re, im) coefficient lists (low->high)."""
    tmi = ([0, 1], [-1, 0])
    tpi = ([0, 1], [1, 0])
    z = ([1], [0])
    for _ in range(2 * k - j):
        z = _cmul(z, tmi)
    for _ in range(j):
        z = _cmul(z, tpi)
    return z

def build_model():
    m = {}
    for j in range(K + 1):
        re, im = zpoly(j)
        r = K - j
        m['H%d' % r] = re
        m['x%d' % r] = im  # r=0 -> im == 0 (z_6 real)
    return m

MP = build_model()

def _neg(p):
    return [-c for c in p]

# 26 points: 0,1 = (0, +-H0); rung r (1..6): 4 sign combos
PX = [[0] * (DEG + 1), [0] * (DEG + 1)]
PY = [MP['H0'], _neg(MP['H0'])]
for r in range(1, K + 1):
    xj = MP['x%d' % r]; Hj = MP['H%d' % r]
    for (sx, sy) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        PX.append(xj if sx > 0 else _neg(xj))
        PY.append(Hj if sy > 0 else _neg(Hj))
assert len(PX) == NPTS and len(PY) == NPTS
assert all(c == 0 for c in MP['x0']), "x0 must vanish"

SUBSETS = list(combinations(range(NPTS), 5))
NSUB = len(SUBSETS)

def ev_scaled(p, A, B):
    """Integer value of integer-coeff poly at t=A/B, scaled by B^DEG."""
    return sum(c * A**i * B**(DEG - i) for i, c in enumerate(p))

def points_int(A, B):
    X = [ev_scaled(p, A, B) for p in PX]
    Y = [ev_scaled(p, A, B) for p in PY]
    return X, Y

def brute_WD_int(A, B):
    """Exact W, D at t = A/B by direct C(26,5) enumeration (scaled by B^DEG)."""
    X, Y = points_int(A, B)
    RU = [X[i] - Y[i] for i in range(NPTS)]
    RV = [X[i] + Y[i] for i in range(NPTS)]
    W = None; D = None
    for idx in SUBSETS:
        xs = [X[i] for i in idx]; ys = [Y[i] for i in idx]
        v = max(xs) - min(xs)
        v2 = max(ys) - min(ys)
        if v2 > v: v = v2
        if W is None or v < W: W = v
        us = [RU[i] for i in idx]; vs = [RV[i] for i in idx]
        v = max(us) - min(us)
        v2 = max(vs) - min(vs)
        if v2 > v: v = v2
        if D is None or v < D: D = v
    return W, D

def brute_winners_int(A, B):
    """Exact W, D and winner subsets (indices into the 26 model points)."""
    X, Y = points_int(A, B)
    RU = [X[i] - Y[i] for i in range(NPTS)]
    RV = [X[i] + Y[i] for i in range(NPTS)]
    W = None; D = None; wsub = []; dsub = []
    for idx in SUBSETS:
        xs = [X[i] for i in idx]; ys = [Y[i] for i in idx]
        v = max(xs) - min(xs)
        v2 = max(ys) - min(ys)
        if v2 > v: v = v2
        if W is None or v <= W:
            if W is not None and v < W: wsub = []
            W = v; wsub.append(idx)
        us = [RU[i] for i in idx]; vs = [RV[i] for i in idx]
        v = max(us) - min(us)
        v2 = max(vs) - min(vs)
        if v2 > v: v = v2
        if D is None or v <= D:
            if D is not None and v < D: dsub = []
            D = v; dsub.append(idx)
    return W, D, wsub, dsub

# ---- fast exact brute (candidate-span binary search) -----------------------

def _feasible5(pts, w):
    """Exists 5 points among pts with xspan<=w and yspan<=w (pts sorted by x)."""
    n = len(pts)
    for l in range(n - 4):
        xl = pts[l][0]
        r = l
        while r + 1 < n and pts[r + 1][0] - xl <= w:
            r += 1
        if r - l + 1 >= 5:
            win = sorted(p[1] for p in pts[l:r + 1])
            for i0 in range(len(win) - 4):
                if win[i0 + 4] - win[i0] <= w:
                    return True
    return False

def _minWD(vals1, vals2):
    """min over 5-subsets of max(span1, span2), exact, via candidate bisection."""
    n = len(vals1)
    cands = set()
    for i in range(n):
        for j in range(i + 1, n):
            cands.add(abs(vals1[i] - vals1[j]))
            cands.add(abs(vals2[i] - vals2[j]))
    cands = sorted(cands)
    pts = sorted(zip(vals1, vals2))
    lo, hi = 0, len(cands) - 1
    # feasibility is monotone; the optimum is attained at a candidate
    while lo < hi:
        mid = (lo + hi) // 2
        if _feasible5(pts, cands[mid]):
            hi = mid
        else:
            lo = mid + 1
    assert _feasible5(pts, cands[lo]), "binary search failed"
    return cands[lo]

def WD_fast(A, B):
    X, Y = points_int(A, B)
    W = _minWD(X, Y)
    D = _minWD([X[i] - Y[i] for i in range(NPTS)],
               [X[i] + Y[i] for i in range(NPTS)])
    return W, D

# ---- float versions (discovery only) ---------------------------------------

def points_float(t):
    X = []
    Y = []
    for i in range(NPTS):
        xv = 0.0; yv = 0.0
        for c in reversed(PX[i]): xv = xv * t + c
        for c in reversed(PY[i]): yv = yv * t + c
        X.append(xv); Y.append(yv)
    return X, Y

def WD_float(t):
    X, Y = points_float(t)
    W = _minWDf(X, Y)
    D = _minWDf([X[i] - Y[i] for i in range(NPTS)],
                [X[i] + Y[i] for i in range(NPTS)])
    return W, D

def _feasible5f(pts, w):
    n = len(pts)
    for l in range(n - 4):
        xl = pts[l][0]
        r = l
        while r + 1 < n and pts[r + 1][0] - xl <= w:
            r += 1
        if r - l + 1 >= 5:
            win = sorted(p[1] for p in pts[l:r + 1])
            for i0 in range(len(win) - 4):
                if win[i0 + 4] - win[i0] <= w:
                    return True
    return False

def _minWDf(vals1, vals2):
    n = len(vals1)
    cands = set()
    for i in range(n):
        for j in range(i + 1, n):
            cands.add(abs(vals1[i] - vals1[j]))
            cands.add(abs(vals2[i] - vals2[j]))
    cands = sorted(cands)
    pts = sorted(zip(vals1, vals2))
    lo, hi = 0, len(cands) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if _feasible5f(pts, cands[mid]):
            hi = mid
        else:
            lo = mid + 1
    return cands[lo]

def isfail_float(t):
    W, D = WD_float(t)
    return abs(W - D) <= 1e-9 * max(1.0, abs(W))

# ---------------- integer-side (ground truth via Z[i] classes) ----------------

def cipow(z, n):
    x, y = 1, 0
    for _ in range(n):
        x, y = x * z[0] - y * z[1], x * z[1] + y * z[0]
    return (x, y)

def integer_points(A, B, u, k=K):
    """The k-class point set for m = p^k u, p = A^2+B^2:
    all (Re, Im) of i^s (A+iB)^j (A-iB)^{2k-j} u, j = 0..2k, s = 0..3,
    filtered by Re = 0 mod 4. Returns sorted tuple set."""
    pts = set()
    aib = (A, B); aibc = (A, -B)
    for j in range(0, 2 * k + 1):
        w = cipow(aib, j)
        w2 = cipow(aibc, 2 * k - j)
        re = w[0] * w2[0] - w[1] * w2[1]
        im = w[0] * w2[1] + w[1] * w2[0]
        re *= u; im *= u
        for s in range(4):
            rr, ii = re, im
            for _ in range(s):
                rr, ii = -ii, rr
            if rr % 4 == 0:
                pts.add((rr, ii))
    return sorted(pts)

def brute_int(pts):
    """W, D of an explicit integer point set, exact (direct enumeration)."""
    X = [p[0] for p in pts]; Y = [p[1] for p in pts]
    n = len(pts)
    RU = [X[i] - Y[i] for i in range(n)]
    RV = [X[i] + Y[i] for i in range(n)]
    W = None; D = None
    for idx in combinations(range(n), 5):
        xs = [X[i] for i in idx]; ys = [Y[i] for i in idx]
        v = max(xs) - min(xs)
        v2 = max(ys) - min(ys)
        if v2 > v: v = v2
        if W is None or v < W: W = v
        us = [RU[i] for i in idx]; vs = [RV[i] for i in idx]
        v = max(us) - min(us)
        v2 = max(vs) - min(vs)
        if v2 > v: v = v2
        if D is None or v < D: D = v
    return W, D

def find_AB(p):
    import math
    for B in range(1, math.isqrt(p)):
        A2 = p - B * B
        A = math.isqrt(A2)
        if A * A == A2 and A > B and math.gcd(A, B) == 1 and (A - B) % 2 == 1:
            return (A, B)
    return None

def calibrate(cases=((5,1),(13,1),(17,1),(29,1),(41,1),(5,3),(13,3),(37,1),(53,1),(61,1))):
    ok = 0; bad = 0
    for (p, u) in cases:
        AB = find_AB(p)
        if AB is None:
            print("no rep", p); continue
        A, B = AB
        pts = integer_points(A, B, u)
        npts = len(pts)
        modpts = set()
        for i in range(NPTS):
            modpts.add((ev_scaled(PX[i], A, B) * u, ev_scaled(PY[i], A, B) * u))
        match = (npts == NPTS) and (modpts == set(pts))
        bmsg = ""
        if u == 1 and npts == NPTS:
            Wi, Di = brute_int(pts)
            Wm, Dm = WD_fast(A, B)
            Wd, Dd = brute_WD_int(A, B)
            bmsg = (f" W_int={Wi}==W_fast={Wm}==W_dir={Wd} D_int={Di}==D_fast={Dm}==D_dir={Dd}"
                    f" match={Wi==Wm==Wd and Di==Dm==Dd}")
            if not (Wi == Wm == Wd and Di == Dm == Dd):
                match = False
        print(f"p={p} u={u} A={A} B={B}: npts={npts} set_match={match}{bmsg}")
        if match and (not bmsg or "match=True" in bmsg): ok += 1
        else: bad += 1
    print("CALIBRATE", "OK" if bad == 0 else "FAIL", f"({ok} ok / {bad} bad)")
    return bad == 0

if __name__ == '__main__':
    print("NSUB =", NSUB)
    for r in range(1, K + 1):
        print(f"x{r}^s =", MP['x%d' % r])
    print("H0   =", MP['H0'])
    calibrate()
