#!/usr/bin/env python3
"""k5core.py — k=5 (m = p^5 u) rung model: explicit t-normalized polynomials,
exact integer brute, calibration against actual lattice points.

Structure (Corollary Tka, K2649): |B| = 22, rungs {0, x1..x5}, rung 0 has
2 points (0, +-H0), each other rung 4 points (+-xj, +-Hj).
Class representatives z_j = p^j (c-di)^(5-j), j = 0..5; in t = A/B normalization
(scale u B^10):  z_j = (t-i)^(10-j) (t+i)^j, rung r = 5-j,
x_r^s = Im(z_j), H_r^s = Re(z_j)  (signs are a convention: each rung contains
all 4 sign combinations, so the point set is invariant under sign flips).

W = min over 5-subsets of max(xspan, yspan); D = same in (u,v) = (x-y, x+y).
All arithmetic exact (integers / Fractions). Deterministic.
"""
from fractions import Fraction as Fr
from itertools import combinations

DEG = 10  # coordinate polys have degree <= 10; evaluations scaled by den^DEG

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

def zpoly(j, k=5):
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
    """Signed model: x_r^s, H_r^s for r=0..5 (r=0: x=0)."""
    m = {}
    for j in range(6):
        re, im = zpoly(j)
        r = 5 - j
        m['H%d' % r] = re
        m['x%d' % r] = im  # r=0 -> im == 0
    return m

MP = build_model()
H0, H1, H2, H3, H4, H5 = (MP['H%d' % r] for r in range(6))
x1, x2, x3, x4, x5 = (MP['x%d' % r] for r in range(1, 6))

def _neg(p):
    return [-c for c in p]

# 22 points: 0,1 = (0, +-H0); rung r (1..5): 4 sign combos
PX = [[0] * 11, [0] * 11]
PY = [H0, _neg(H0)]
for r in range(1, 6):
    xj = MP['x%d' % r]; Hj = MP['H%d' % r]
    for (sx, sy) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        PX.append(xj if sx > 0 else _neg(xj))
        PY.append(Hj if sy > 0 else _neg(Hj))
assert len(PX) == 22 and len(PY) == 22

SUBSETS = list(combinations(range(22), 5))
NSUB = len(SUBSETS)

def ev(p, t):
    """Evaluate integer-coeff poly at Fraction t (exact, Horner)."""
    r = Fr(0)
    for c in reversed(p):
        r = r * t + c
    return r

def brute_WD(t):
    """Exact W, D at rational t (Fraction arithmetic)."""
    X = [ev(p, t) for p in PX]
    Y = [ev(p, t) for p in PY]
    RU = [X[i] - Y[i] for i in range(22)]
    RV = [X[i] + Y[i] for i in range(22)]
    W = None; D = None
    for idx in SUBSETS:
        xs = [X[i] for i in idx]; ys = [Y[i] for i in idx]
        v = max(max(xs) - min(xs), max(ys) - min(ys))
        if W is None or v < W:
            W = v
        us = [RU[i] for i in idx]; vs = [RV[i] for i in idx]
        v = max(max(us) - min(us), max(vs) - min(vs))
        if D is None or v < D:
            D = v
    return W, D

def brute_WD_int(A, B):
    """Exact W, D at t = A/B using integer arithmetic (scaled by B^DEG)."""
    X = []; Y = []
    for i in range(22):
        xv = sum(c * A**i * B**(DEG - i) for i, c in enumerate(PX[i]))
        yv = sum(c * A**i * B**(DEG - i) for i, c in enumerate(PY[i]))
        X.append(xv); Y.append(yv)
    RU = [X[i] - Y[i] for i in range(22)]
    RV = [X[i] + Y[i] for i in range(22)]
    W = None; D = None
    for idx in SUBSETS:
        xs = [X[i] for i in idx]; ys = [Y[i] for i in idx]
        v = max(max(xs) - min(xs), max(ys) - min(ys))
        if W is None or v < W:
            W = v
        us = [RU[i] for i in idx]; vs = [RV[i] for i in idx]
        v = max(max(us) - min(us), max(vs) - min(vs))
        if D is None or v < D:
            D = v
    return W, D

# ---------------- integer-side (ground truth via Z[i] classes) ----------------

def cipow(z, n):
    """(a+bi)^n integer complex."""
    x, y = 1, 0
    for _ in range(n):
        x, y = x*z[0] - y*z[1], x*z[1] + y*z[0]
    return (x, y)

def integer_points(A, B, u, k=5):
    """The k=5 class point set for m = p^k u, p = A^2+B^2:
    all (Re, Im) of i^s (A+iB)^j (A-iB)^{2k-j} u, j = 0..2k, s = 0..3,
    filtered by x = Re ≡ 0 mod 4. Returns sorted tuple set."""
    pts = set()
    aib = (A, B); aibc = (A, -B)
    for j in range(0, 2*k + 1):
        w = cipow(aib, j)
        w2 = cipow(aibc, 2*k - j)
        # w * w2
        re = w[0]*w2[0] - w[1]*w2[1]
        im = w[0]*w2[1] + w[1]*w2[0]
        re *= u; im *= u
        for s in range(4):
            for _ in range(s):
                re, im = -im, re
            if re % 4 == 0:
                pts.add((re, im))
    return sorted(pts)

def brute_int(pts):
    """W, D of an explicit integer point set (22 points), exact."""
    X = [p[0] for p in pts]; Y = [p[1] for p in pts]
    RU = [X[i] - Y[i] for i in range(len(pts))]
    RV = [X[i] + Y[i] for i in range(len(pts))]
    W = None; D = None
    n = len(pts)
    for idx in SUBSETS:
        xs = [X[i] for i in idx]; ys = [Y[i] for i in idx]
        v = max(max(xs) - min(xs), max(ys) - min(ys))
        if W is None or v < W: W = v
        us = [RU[i] for i in idx]; vs = [RV[i] for i in idx]
        v = max(max(us) - min(us), max(vs) - min(vs))
        if D is None or v < D: D = v
    return W, D

def find_AB(p):
    import math
    for B in range(1, math.isqrt(p)):
        A2 = p - B*B
        A = math.isqrt(A2)
        if A*A == A2 and A > B and math.gcd(A, B) == 1 and (A - B) % 2 == 1:
            return (A, B)
    return None

def calibrate(cases=((5,1),(13,1),(17,1),(29,1),(41,1),(5,3),(13,3),(37,1))):
    ok = 0; bad = 0
    for (p, u) in cases:
        AB = find_AB(p)
        if AB is None:
            print("no rep", p); continue
        A, B = AB
        pts = integer_points(A, B, u)
        npts = len(pts)
        # model points scaled by u*B^DEG must equal the integer set
        modpts = set()
        for i in range(22):
            xv = sum(c * A**i * B**(DEG - i) for i, c in enumerate(PX[i])) * u
            yv = sum(c * A**i * B**(DEG - i) for i, c in enumerate(PY[i])) * u
            modpts.add((xv, yv))
        match = (npts == 22) and (modpts == set(pts))
        # brute cross-check (u=1 only, keep runtime low)
        bmsg = ""
        if u == 1 and npts == 22:
            Wi, Di = brute_int(pts)
            Wm, Dm = brute_WD_int(A, B)
            bmsg = f" W_int={Wi}==W_mod={Wm} D_int={Di}==D_mod={Dm} brute_match={Wi==Wm and Di==Dm}"
        print(f"p={p} u={u} A={A} B={B}: npts={npts} set_match={match}{bmsg}")
        if match and (not bmsg or "brute_match=True" in bmsg): ok += 1
        else: bad += 1
    print("CALIBRATE", "OK" if bad == 0 else "FAIL", f"({ok} ok / {bad} bad)")
    return bad == 0

if __name__ == '__main__':
    print("x1^s =", x1)
    print("H0   =", H0)
    calibrate()
