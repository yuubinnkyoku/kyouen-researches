#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""rshape.py -- K63-RSHAPE + K63-DX3FAM1 verifier (2026-12-26 0645z fastlane).

THEOREM PACKAGE (type-R I4R1 classes; M = 625q, q = 1 mod 12 prime, q >= 13,
pi_q = a+bi canonical a >= b >= 1; type R iff (a mod 6, b mod 6) in
{(1,0),(5,0),(0,1),(0,5)}; by K3347 each class kx in {1,5} has exactly k = 3
points, one per passing orbit O_0, O_2, O_4, where O_x = {(x, eps=1),
(K-x, eps=0)} x units in the pi5^j pi5c^(4-j) pi_q^{+-1} element set).
All formulas below are for the kx = 1 class; the kx = 5 class is its mirror
p -> -conj(p) (re -> -re, im unchanged), which flips every eps and every
signed re-gap and preserves im, G, Dx, Dy, z.

(T1) signed re-gaps gap(i,j) = Re(p_i) - Re(p_j):
  (1,0): gap(0,2) = -6(3a+4b)   gap(2,4) = +6(3a-4b)   gap(0,4) = -48b
  (5,0): gap(0,2) = +6(3a+4b)   gap(2,4) = -6(3a-4b)   gap(0,4) = +48b
  (0,1): gap(0,2) = +6(4a-3b)   gap(2,4) = +6(4a+3b)   gap(0,4) = +48a
  (0,5): gap(0,2) = -6(4a-3b)   gap(2,4) = -6(4a+3b)   gap(0,4) = -48a
  Hence 18 | gap(0,2), 18 | gap(2,4), 288 | gap(0,4) on type-R residues.

(T2) eps-triples (eps(p0), eps(p2), eps(p4)):
  (1,0): (1,1,0)    (5,0): (0,0,1)    [fixed]
  (0,1): (e0,0,0)   (0,5): (e0,1,1)   [free orbit O_0;
   (0,1): e0 = 1 iff 24b > 7a; (0,5): e0 = 1 iff 7a > 24b;
   7a = 24b would force q = 625 t^2, impossible]

(T3) G tables G(i,j) = N(gcd(p_i,p_j)), Gt = N(gcd(p0,p2,p4))
  (kx-independent; order (G(0,2), G(0,4), G(2,4); Gt)):
  b = 0 mod 6 (both reps): (25q, 625, 25; 25)
  (0,1) e0=1: (25, 625, 25q; 25)     (0,1) e0=0: (25q, q, 25q; q)
  (0,5) e0=1: (25q, q, 25q; q)       (0,5) e0=0: (25, 625, 25q; 25)
  New values G(0,4) = q and Gt = q appear for a = 0 mod 6, e0 = 0.

(T4) im-gaps (absolute; kx-independent):
  b = 0 mod 6 (both reps): ig(0,2) = 6|4a-3b|, ig(2,4) = 8|4b-3a|,
                          ig(0,4) = 14b
  a = 0 mod 6: ig(2,4) = 6|3a-4b|;
     (0,1) e0=1 / (0,5) e0=0: ig(0,2) = 8|3b-4a|, ig(0,4) = 14a
     (0,1) e0=0 / (0,5) e0=1: ig(0,2) = 6(3a+4b),  ig(0,4) = 48b

(T5) shape invariants (x = (Re+w0x)/6, y = Im/6, p = argmax(x+y),
  q = argmin(x-y), X = x-spread, T = top-2 y-sum, Dx = X-(x_p-x_q),
  Dy = T-(y_p+y_q), z = (x_p-y_p)-(x_q+y_q)); kx-independent:
  b = 0 mod 6:  Dx = |3a-4b|  (never 0; = 3 mod 6), Dy = 0,
                z = 8(b-a)         if 3a > 4b
                z = -(3a+4b)/3     if 3a < 4b
  a = 0 mod 6:  a > 7b: Dx = 0, Dy = 3a+4b, z = 17a/3
                a < 7b: Dx = 4a-3b (= 3 mod 6), Dy = 0, z = -(4a+3b)/3
  (3a = 4b -> q = 25 t^2; a = 7b -> q = 50 b^2; both impossible for prime q)
  Corollaries: (Dx,Dy) in {(ne,0),(0,ne)} (dichotomy);
  Dx != 0 -> Dx = 3 mod 6; z = 0 mod 6 -> Dx = 0; Dx = 0 -> z even.

(T6) Dx = 3 iff fam1 (fam1: s even, 3 !| s, s > 4, s^2 + 9 = 25q).
  Forward (K3346): fam1 I4R1 has s in {4,104,46,146} mod 150 and
  (a,b) = (24t+r, 18t+r') with 3a-4b = +-3, so Dx = 3.
  Converse (new, closed here): Dx = 3 impossible for a = 0 mod 6
  (4a-3b = 3 with a = 6k forces b = 8k-1 > a, breaking canonical a >= b;
   Dx = 0 there); for b = 0 mod 6, |3a-4b| = 3 gives b = 6m, a = 8m+-1
  and s = (25b+-12)/3 = 50m+-4 satisfies s^2+9 = 25q as a polynomial
  identity, s even, 3 !| s (else 3 | q, q > 3), s > 4 (m >= 1).
  Corollary: a close pair (|raw re-gap| = 18) exists iff fam1, it is
  always (p2, p4), and G(2,4) = 25 (re-deriving K3346 Lemma C / S1).

modes:
  subcase   finite proof core: O1/O2 mod-6 mechanics, point linear forms,
            T1-T4 tables, region ordering analysis with explicit positive
            decompositions (T5), Diophantine border impossibilities,
            s-construction identities (T6), per-(rep,region,eps0) grounding
            on the smallest real instance (10 cases).
  sweep QMAX [QMIN]
            exhaustive verification of T1-T6 + corollaries on every type-R
            class with QMIN <= q < QMAX, both kx classes, exact Gaussian
            gcd and factorization matching.
Deterministic, stdlib only.
"""

import json
import math
import sys
from fractions import Fraction
from itertools import combinations

# ---------------- basic number theory ----------------

def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True

def sumsq_rep(q):
    a = math.isqrt(q)
    while a >= 1:
        b2 = q - a * a
        if b2 >= 0:
            b = math.isqrt(b2)
            if b * b == b2 and a >= b >= 1:
                return (a, b)
        a -= 1
    return None

# ---------------- Gaussian integers ----------------

def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])
def gconj(z):
    return (z[0], -z[1])
def gnorm(z):
    return z[0] * z[0] + z[1] * z[1]
def gunit(z):
    return gnorm(z) == 1

UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
PI5 = (2, 1)
PI5C = (2, -1)
PI5_2 = gmul(PI5, PI5)       # 3+4i
PI5C_2 = gmul(PI5C, PI5C)    # 3-4i
PI5_4 = gmul(PI5_2, PI5_2)   # -7+24i
PI5C_4 = gmul(PI5C_2, PI5C_2)  # -7-24i

def ggcd(z, w):
    while w != (0, 0):
        if gnorm(w) > gnorm(z):
            z, w = w, z
            continue
        n = gnorm(w)
        x = z[0] * w[0] + z[1] * w[1]
        y = z[1] * w[0] - z[0] * w[1]
        qq = (math.floor(x / n + 0.5), math.floor(y / n + 0.5))
        r = (z[0] - (qq[0] * w[0] - qq[1] * w[1]),
             z[1] - (qq[0] * w[1] + qq[1] * w[0]))
        z, w = w, r
    return z

def p5_power(a5, K):
    w = (1, 0)
    for _ in range(a5):
        w = gmul(w, PI5)
    for _ in range(K - a5):
        w = gmul(w, PI5C)
    return w

def all_elements(K, pi_q):
    els = set()
    for a5 in range(K + 1):
        base = p5_power(a5, K)
        for aq in (1, 0):
            v = gmul(base, pi_q if aq == 1 else gconj(pi_q))
            for u in UNITS:
                els.add(gmul(u, v))
    return els

def class_points(els, w0x):
    kx = (6 - w0x) % 6
    return sorted(w for w in els if w[1] > 0 and w[1] % 6 == 0 and w[0] % 6 == kx)

def orbit_eps_of(w, pi_q, K=4):
    """(orbit label x, eps) with O_x = {(x,1),(K-x,0)} x units
    (matches elem_orbit of i4r1shape.py)."""
    for a5 in range(K + 1):
        for aq in (1, 0):
            base = gmul(p5_power(a5, K), pi_q if aq == 1 else gconj(pi_q))
            for u in UNITS:
                if gmul(u, base) == w:
                    return (a5 if aq == 1 else K - a5, aq)
    raise AssertionError(f"element {w} not found")

# ---------------- mod-6 machinery (K3347 O1/O2) ----------------

def m6_mul(z, w):
    return ((z[0] * w[0] - z[1] * w[1]) % 6, (z[0] * w[1] + z[1] * w[0]) % 6)

M6_UNITS = [(1, 0), (0, 1), (5, 0), (0, 5)]

def forced_unit(base_m6, kx):
    """O1: at most one unit u with im(u*b) = 0 and re(u*b) = kx mod 6."""
    found = []
    for u in M6_UNITS:
        w = m6_mul(u, base_m6)
        if w[1] % 6 == 0 and w[0] % 6 == kx:
            found.append(u)
    assert len(found) <= 1, f"O1 violated: {found}"
    return found[0] if found else None

TYPE_R_REPS = [(1, 0), (5, 0), (0, 1), (0, 5)]

def is_type_R(piq):
    return (piq[0] % 6, piq[1] % 6) in TYPE_R_REPS

# ---------------- linear forms in (a, b) ----------------
# form (ca, cb) = ca*a + cb*b over the canonical domain a > b >= 1
# (a = b would give q = 2a^2, impossible for q = 1 mod 12 prime).

def fadd(f, g):
    return (f[0] + g[0], f[1] + g[1])
def fsub(f, g):
    return (f[0] - g[0], f[1] - g[1])
def fscale(c, f):
    return (c * f[0], c * f[1])
def feq0(f):
    return f == (0, 0)

def sign_classify(f):
    """sign of ca*a + cb*b over a > b >= 1: 'pos', 'neg' or 'free'."""
    ca, cb = f
    if ca == 0 and cb == 0:
        raise ValueError("zero form")
    if ca >= 0 and cb >= 0:
        return "pos"
    if ca <= 0 and cb <= 0:
        return "neg"
    if ca > 0 and cb < 0:
        return "pos" if ca + cb >= 0 else "free"
    return "neg" if ca + cb <= 0 else "free"

def unit_apply(u, re_f, im_f):
    """forms of u*(re + im*i) for unit u = (ur, ui) (actual integers)."""
    ur, ui = u
    return ((ur * re_f[0] - ui * im_f[0], ur * re_f[1] - ui * im_f[1]),
            (ur * im_f[0] + ui * re_f[0], ur * im_f[1] + ui * re_f[1]))

# orbit bases (K = 4), eps = 1 element pi5^x pi5c^(4-x) pi_q:
#   O_0: pi5c^4 pi_q  = (-7-24i)(a+bi): re = -7a+24b, im = -24a-7b
#   O_2: 25 pi_q:                        re = 25a,     im = 25b
#   O_4: pi5^4 pi_q   = (-7+24i)(a+bi): re = -7a-24b, im = 24a-7b
ORBIT_BASES = {
    0: {"re": (-7, 24), "im": (-24, -7), "a5": 0},
    2: {"re": (25, 0), "im": (0, 25), "a5": 2},
    4: {"re": (-7, -24), "im": (24, -7), "a5": 4},
}
ORBITS = (0, 2, 4)
K = 4

C1 = (3, -4)    # 3a - 4b  (b=0 family; = 0 -> q = 25 t^2)
C2 = (1, -7)    # a - 7b   (a=0 family; = 0 -> q = 50 b^2)
C3 = (7, -24)   # 7a - 24b (a=0 family; = 0 -> q = 625 t^2)
BPOS = (0, 1)   # b >= 1
AB = (1, -1)    # a - b > 0

def decompose(target, parts):
    """target = sum(lam_i * part_i), rational lam_i >= 0, some > 0;
    each part is strictly positive on the region. Returns coeffs or raises."""
    n = len(parts)
    for r in (1, 2):
        for idx in combinations(range(n), r):
            fs = [parts[i] for i in idx]
            if r == 1:
                f = fs[0]
                if f[0] != 0 and target[0] % f[0] == 0 and \
                   (target[0] // f[0]) * f[1] == target[1]:
                    lam = Fraction(target[0], f[0])
                    if lam > 0:
                        return {idx[0]: lam}
                if f[1] != 0 and target[1] % f[1] == 0 and \
                   (target[1] // f[1]) * f[0] == target[0]:
                    lam = Fraction(target[1], f[1])
                    if lam > 0:
                        return {idx[0]: lam}
            else:
                f1, f2 = fs
                det = f1[0] * f2[1] - f1[1] * f2[0]
                if det == 0:
                    continue
                l1 = Fraction(target[0] * f2[1] - target[1] * f2[0], det)
                l2 = Fraction(f1[0] * target[1] - f1[1] * target[0], det)
                if l1 >= 0 and l2 >= 0 and (l1 > 0 or l2 > 0):
                    return {idx[0]: l1, idx[1]: l2}
    raise AssertionError(f"cannot decompose {target} into region-positive "
                         f"{parts}")

# ---------------- sub-case derivation ----------------

def derive_points(rep6, eps0_branch):
    """per-orbit {'re','im' forms (im positive), 'a5' (pi5-exponent j),
    'eps', 'orbit'} for the kx = 1 class of rep6.
    eps0_branch selects the free-orbit branch (used iff orbit 0 is free)."""
    pts = {}
    free_orbit = None
    for orb in ORBITS:
        base = ORBIT_BASES[orb]
        bg = p5_power(base["a5"], K)
        base_m6 = m6_mul((bg[0] % 6, bg[1] % 6), rep6)
        u = forced_unit(base_m6, 1)
        assert u is not None, (rep6, orb, "base fails O1 for kx=1")
        ux = forced_unit(base_m6, 5)
        assert ux is not None, (rep6, orb, "base fails O1 for kx=5")
        U = {(1, 0): (1, 0), (0, 1): (0, 1), (5, 0): (-1, 0), (0, 5): (0, -1)}
        # kx=5 unit = -(kx=1 unit): mirror p -> -conj(p)
        assert gmul((-1, 0), U[u]) == U[ux], (rep6, orb, "unit mirror")
        # O2: conjugate base admits unit conj(u), candidate (re, -im)
        uc = gconj(U[u])
        # conjugate base = conj(pi5^a5 pi5c^(4-a5) pi_q): mod 6 this is
        # the conjugate of base_m6 (conjugate 5-part x conjugate pi_q)
        bc_m6 = (base_m6[0], (-base_m6[1]) % 6)
        uc6 = forced_unit(bc_m6, 1)
        assert uc6 is not None and U[uc6] == uc, (rep6, orb, "O2 unit")
        re_f, im_f = unit_apply(U[u], base["re"], base["im"])
        re_c, im_c = unit_apply(uc, base["re"], fscale(-1, base["im"]))
        assert re_c == re_f and im_c == fscale(-1, im_f), (rep6, orb, "O2")
        cls = sign_classify(im_f)
        if cls == "pos":
            pts[orb] = {"re": re_f, "im": im_f, "a5": base["a5"], "eps": 1,
                        "orbit": orb}
        elif cls == "neg":
            pts[orb] = {"re": re_f, "im": fscale(-1, im_f),
                        "a5": K - base["a5"], "eps": 0, "orbit": orb}
        else:
            assert free_orbit is None, "two free orbits"
            free_orbit = orb
            assert im_f in [(7, -24), (-7, 24)], (rep6, orb, im_f)
            if eps0_branch == 1:
                pts[orb] = {"re": re_f, "im": im_f, "a5": base["a5"],
                            "eps": 1, "orbit": orb}
            else:
                pts[orb] = {"re": re_f, "im": fscale(-1, im_f),
                            "a5": K - base["a5"], "eps": 0, "orbit": orb}
    assert free_orbit == 0 or free_orbit is None, free_orbit
    return pts, free_orbit

def g_from_triples(pts):
    """G-exponent tables from (a5 = pi5-exponent j, eps) triples.
    UFD: gcd(pi5^i, pi5c^j) = unit (checked), pi_q coprime to pi5/pi5c
    (N(pi_q) = q prime != 5) and to conj(pi_q), so
    gcd = pi5^min(j) pi5c^min(K-j) pi_q^[same eps] up to units."""
    out = {}
    for i, j in ((0, 2), (0, 4), (2, 4)):
        xi, ei = pts[i]["a5"], pts[i]["eps"]
        xj, ej = pts[j]["a5"], pts[j]["eps"]
        out[(i, j)] = (min(xi, xj) + min(K - xi, K - xj),
                       1 if ei == ej else 0)
    js = [pts[o]["a5"] for o in ORBITS]
    es = [pts[o]["eps"] for o in ORBITS]
    gt = (min(js) + min(K - j for j in js), 1 if len(set(es)) == 1 else 0)
    return out, gt

def gval(ge, q):
    return (5 ** ge[0]) * (q ** ge[1])

def fam1_of(q):
    """fam1 I4R1: s even, 3 !| s, s > 4, s^2 + 9 = 25q."""
    n = 25 * q - 9
    s = math.isqrt(n)
    return s * s == n and s > 4 and s % 2 == 0 and s % 3 != 0

def shape_of(pts, w0x):
    assert len(pts) == 3
    xy = [((a2 + w0x) // 6, s2 // 6) for (a2, s2) in pts]
    xs = [p[0] for p in xy]
    ys = [p[1] for p in xy]
    us = [x - y for (x, y) in xy]
    vs = [x + y for (x, y) in xy]
    X = max(xs) - min(xs)
    T = sum(sorted(ys)[-2:])
    ip = max(range(3), key=lambda i: vs[i])
    iq = min(range(3), key=lambda i: us[i])
    z = us[ip] - vs[iq]
    Dx = X - (xs[ip] - xs[iq])
    Dy = T - (ys[ip] + ys[iq])
    return dict(X=X, T=T, z=z, Dx=Dx, Dy=Dy, p=ip, q=iq, xy=xy)

def region_of(rep6, a, b):
    if rep6[1] % 6 == 0:
        return "C1+" if 3 * a > 4 * b else "C1-"
    return "C2+" if a > 7 * b else "C2-"

def eps0_branch_of(rep6, a, b):
    """free-orbit eps0: (0,1): 1 iff 24b > 7a; (0,5): 1 iff 7a > 24b.
    (The eps=1 candidate of O_0 has im form (-7,24) for (0,1) and
    (7,-24) for (0,5); 7a = 24b forces q = 625 t^2, impossible.)"""
    if rep6 == (0, 1):
        return 1 if 24 * b > 7 * a else 0
    return 1 if 7 * a > 24 * b else 0

# ---------------- T1-T4 hand-verified tables (kx = 1) ----------------

T1_GAPS = {
    (1, 0): {(0, 2): (-18, -24), (2, 4): (18, -24), (0, 4): (0, -48)},
    (5, 0): {(0, 2): (18, 24), (2, 4): (-18, 24), (0, 4): (0, 48)},
    (0, 1): {(0, 2): (24, -18), (2, 4): (24, 18), (0, 4): (48, 0)},
    (0, 5): {(0, 2): (-24, 18), (2, 4): (-24, -18), (0, 4): (-48, 0)},
}

T2_TRIPLES = {(1, 0): (1, 1, 0), (5, 0): (0, 0, 1)}  # a=0 reps: (e0,0,0)/(e0,1,1)

T3_G = {
    "b0": {(0, 2): (2, 1), (0, 4): (4, 0), (2, 4): (2, 0)},
    (0, 1, 1): {(0, 2): (2, 0), (0, 4): (4, 0), (2, 4): (2, 1)},
    (0, 1, 0): {(0, 2): (2, 1), (0, 4): (0, 1), (2, 4): (2, 1)},
    (0, 5, 1): {(0, 2): (2, 1), (0, 4): (0, 1), (2, 4): (2, 1)},
    (0, 5, 0): {(0, 2): (2, 0), (0, 4): (4, 0), (2, 4): (2, 1)},
}
T3_GT = {"b0": (2, 0), (0, 1, 1): (2, 0), (0, 1, 0): (0, 1),
         (0, 5, 1): (0, 1), (0, 5, 0): (2, 0)}

# T4 signed im-difference forms; the absolute im-gap is |form|.
# b=0 family (both reps): im0 = 24a+7b, im2 = 25b, im4 = 24a-7b.
# a=0 family: im0 = |7a-24b| (branch-dependent sign), im2 = 25a,
# im4 = 7a+24b; ig(2,4) = 6|3a-4b| for all four (rep, e0) combos.
T4_IG = {
    "b0": {(0, 2): (24, -18), (2, 4): (-24, 32), (0, 4): (0, 14)},
    ((0, 1), 1): {(0, 2): (-32, 24), (0, 4): (-14, 0)},
    ((0, 1), 0): {(0, 2): (-18, -24), (0, 4): (0, -48)},
    ((0, 5), 1): {(0, 2): (-18, -24), (0, 4): (0, -48)},
    ((0, 5), 0): {(0, 2): (-32, 24), (0, 4): (-14, 0)},
}
T4_IG_A0_24 = (18, -24)  # ig(2,4) = 6|3a-4b| for both a=0 reps, both branches

# T5 per (family, region): (Dx6, Dy6, z6) forms
T5 = {
    ("b0", "C1+"): ((18, -24), (0, 0), (-48, 48)),
    ("b0", "C1-"): ((-18, 24), (0, 0), (-6, -8)),
    ("a0", "C2+"): ((0, 0), (18, 24), (34, 0)),
    ("a0", "C2-"): ((24, -18), (0, 0), (-8, -6)),
}

# ---------------- mode: subcase (finite proof core) ----------------

def mode_subcase():
    out = dict(mode="subcase", checks=[], subcases=[], regions=[],
               ground=[], all_ok=True)

    def chk(name, cond, detail=""):
        out["checks"].append(dict(name=name, ok=bool(cond),
                                  detail=str(detail)[:300]))
        if not cond:
            out["all_ok"] = False

    # --- gcd core ---
    assert PI5_4 == (-7, 24) and PI5C_4 == (-7, -24)
    assert gmul(PI5, PI5C) == (5, 0)
    for (x, y) in ((PI5_4, PI5C_4), (PI5_2, PI5C_2), (PI5, PI5C)):
        g = ggcd(x, y)
        assert gunit(g), f"gcd not unit: {x}, {y}, {g}"
    chk("gcd(pi5^i, pi5c^i) = unit for i = 1,2,4", True)

    # --- border impossibilities (Diophantine identities) ---
    for t in range(1, 40):
        assert (4 * t) ** 2 + (3 * t) ** 2 == 25 * t * t     # 3a = 4b
        assert (24 * t) ** 2 + (7 * t) ** 2 == 625 * t * t   # 7a = 24b
    for b in range(1, 80):
        assert (7 * b) ** 2 + b * b == 50 * b * b            # a = 7b
    chk("borders 3a=4b / 7a=24b / a=7b force q in {25t^2, 625t^2, 50b^2},"
        " never prime", True)

    # --- region implications ---
    # C1- => C2-: -C2 = -C1 + 2(a-b) + 5b, all region-positive in C1-
    d = decompose(fscale(-1, C2), [fscale(-1, C1), AB, BPOS])
    chk("C1- => C2-: -C2 = -C1 + 2(a-b) + 5b (region-positive)", d is not None)
    # C2+ => C3+: C3 = 7*C2 + 25b
    assert feq0(fsub(C3, fadd(fscale(7, C2), (0, 25))))
    chk("C2+ => C3+: C3 = 7*C2 + 25b", True)
    # C2+ => C1+: C1 = 3*C2 + 17b
    assert feq0(fsub(C1, fadd(fscale(3, C2), (0, 17))))
    chk("C2+ => C1+: C1 = 3*C2 + 17b", True)

    # --- T6 converse identities ---
    for m in range(1, 80):
        a, b = 8 * m + 1, 6 * m
        assert 3 * a - 4 * b == 3
        s = 50 * m + 4
        assert (25 * b + 12) % 3 == 0 and s == (25 * b + 12) // 3
        q_ = a * a + b * b
        assert s * s + 9 == 25 * q_
        assert s % 2 == 0 and s > 4
        # 3 | s iff 3 | q, so q prime > 3 forces 3 !| s
        assert (s % 3 == 0) == (q_ % 3 == 0)
        a, b = 8 * m - 1, 6 * m
        assert 3 * a - 4 * b == -3
        s = 50 * m - 4
        assert (25 * b - 12) % 3 == 0 and s == (25 * b - 12) // 3
        q_ = a * a + b * b
        assert s * s + 9 == 25 * q_
        assert s % 2 == 0 and s > 4
        assert (s % 3 == 0) == (q_ % 3 == 0)
    chk("T6 converse: 3a-4b = +-3 (b = 6m, a = 8m+-1) gives"
        " s = (25b+-12)/3 with s^2+9 = 25q, s even, 3!|s, s>4", True)
    for kk in range(1, 80):
        a, b = 6 * kk, 8 * kk - 1
        assert 4 * a - 3 * b == 3 and b > a
    chk("T6: Dx = 3 impossible for a = 0 mod 6 (4a-3b = 3 forces"
        " b = 8k-1 > a = 6k, breaking canonical a >= b)", True)

    # --- per-sub-case T1-T4 derivation ---
    for rep6 in TYPE_R_REPS:
        b0 = rep6[1] % 6 == 0
        for br in ([None] if b0 else [1, 0]):
            pts, free_orb = derive_points(rep6, br)
            rec = dict(rep6=list(rep6), eps0_branch=br, points={},
                       gaps={}, G={}, Gt=None, imgaps={}, triple=None)
            for o in ORBITS:
                rec["points"][str(o)] = dict(
                    re=list(pts[o]["re"]), im=list(pts[o]["im"]),
                    a5=pts[o]["a5"], eps=pts[o]["eps"], orbit=pts[o]["orbit"])
                cls = sign_classify(pts[o]["im"])
                if o != free_orb:
                    assert cls == "pos", (rep6, br, o, cls)
                else:
                    # free orbit: positive exactly on the eps0 branch
                    # (24b > 7a for branch 1), checked via grounding
                    assert cls == "free", (rep6, br, o, cls)
            # (T1)
            gaps = {(i, j): fsub(pts[i]["re"], pts[j]["re"])
                    for (i, j) in ((0, 2), (2, 4), (0, 4))}
            for ij, g in gaps.items():
                assert g == T1_GAPS[rep6][ij], (rep6, ij, g, T1_GAPS[rep6][ij])
                rec["gaps"][f"{ij[0]}{ij[1]}"] = list(g)
                assert g[0] % 6 == 0 and g[1] % 6 == 0
            assert gaps[(0, 4)][0] % 48 == 0 and gaps[(0, 4)][1] % 48 == 0
            # (T2)
            trip = (pts[0]["eps"], pts[2]["eps"], pts[4]["eps"])
            if b0:
                assert trip == T2_TRIPLES[rep6], (rep6, trip)
            else:
                assert free_orb == 0
                want = (br, 0, 0) if rep6 == (0, 1) else (br, 1, 1)
                assert trip == want, (rep6, br, trip, want)
                # branch threshold from pi5^4 = -7+24i coefficient ratio
                assert abs(PI5_4[1]) / abs(PI5_4[0]) == 24 / 7
            rec["triple"] = list(trip)
            # (T3)
            gtabs, gtab_t = g_from_triples(pts)
            key = "b0" if b0 else (rep6[0], rep6[1], br)
            for ij in gtabs:
                assert gtabs[ij] == T3_G[key][ij], (key, ij)
                rec["G"][f"{ij[0]}{ij[1]}"] = list(gtabs[ij])
            assert gtab_t == T3_GT[key], (key, gtab_t)
            rec["Gt"] = list(gtab_t)
            # (T4)
            for (i, j) in ((0, 2), (2, 4), (0, 4)):
                dd = fsub(pts[i]["im"], pts[j]["im"])
                if b0:
                    want = T4_IG["b0"][(i, j)]
                elif (i, j) == (2, 4):
                    want = T4_IG_A0_24
                else:
                    want = T4_IG[(rep6, br)][(i, j)]
                assert dd == want or dd == fscale(-1, want), \
                    (rep6, br, (i, j), dd, want)
                rec["imgaps"][f"{i}{j}"] = list(dd)
            out["subcases"].append(rec)
    chk("T1-T4 tables: derived point forms match hand-verified closed"
        " forms for all 4 reps x branches", True)

    # --- region ordering analysis (T5) ---
    region_cases = []
    for rep6 in ((1, 0), (5, 0)):
        region_cases += [(rep6, "C1+", None), (rep6, "C1-", None)]
    for rep6 in ((0, 1), (0, 5)):
        br_plus = 0 if rep6 == (0, 1) else 1  # forced eps0 in C2+
        region_cases += [(rep6, "C2+", br_plus), (rep6, "C2-", 0),
                         (rep6, "C2-", 1)]
    for rep6, reg, br in region_cases:
        pts, _ = derive_points(rep6, br)
        re_f = {o: pts[o]["re"] for o in ORBITS}
        im_f = {o: pts[o]["im"] for o in ORBITS}
        v6 = {o: fadd(re_f[o], im_f[o]) for o in ORBITS}
        u6 = {o: fsub(re_f[o], im_f[o]) for o in ORBITS}
        if rep6[1] % 6 == 0:
            c1s = C1 if reg == "C1+" else fscale(-1, C1)
            parts = [c1s, AB, BPOS]
            if reg == "C1-":
                parts.append(fscale(-1, C2))  # justified: C1- => C2-
        else:
            c2s = C2 if reg == "C2+" else fscale(-1, C2)
            parts = [c2s, AB, BPOS]
            if reg == "C2+":
                # eps0 forced in C2+: the OTHER branch's im0 form is
                # -(+/-C3) and C3 = 7*C2 + 25b > 0 on C2+, so that
                # candidate has im < 0; (0,1) -> eps0=0, (0,5) -> eps0=1.
                br_plus = 0 if rep6 == (0, 1) else 1
                assert br == br_plus, (rep6, reg, br)
                pts_other, _ = derive_points(rep6, 1 - br_plus)
                d_other = pts_other[0]["im"]
                decompose(fscale(-1, d_other) if d_other[0] < 0 or
                          d_other[1] < 0 else d_other, [c2s, BPOS])
                decompose(C3, [c2s, BPOS])

        def beats(forms, cand, o, want_pos):
            dd = fsub(forms[cand], forms[o])
            cls = sign_classify(dd)
            if want_pos:
                if cls == "pos":
                    return True
                if cls == "neg":
                    return False
                try:
                    decompose(dd, parts)
                    return True
                except AssertionError:
                    return False
            if cls == "neg":
                return True
            if cls == "pos":
                return False
            try:
                decompose(fscale(-1, dd), parts)
                return True
            except AssertionError:
                return False

        def extremum(forms, want_pos):
            found = []
            for cand in ORBITS:
                if all(beats(forms, cand, o, want_pos)
                       for o in ORBITS if o != cand):
                    found.append(cand)
            assert len(found) == 1, (rep6, reg, br, "extremum", found)
            return found[0]

        p = extremum(v6, True)
        q = extremum(u6, False)
        rmax = extremum(re_f, True)
        rmin = extremum(re_f, False)
        top2 = None
        for drop in ORBITS:
            pair = [o for o in ORBITS if o != drop]
            if all(beats(im_f, o, drop, True) for o in pair):
                assert top2 is None, (rep6, reg, br, "top2 not unique")
                top2 = pair
        assert top2 is not None, (rep6, reg, br, "no top2")
        d6 = fsub(fsub(re_f[rmax], re_f[rmin]), fsub(re_f[p], re_f[q]))
        dy6 = fsub(fadd(im_f[top2[0]], im_f[top2[1]]),
                   fadd(im_f[p], im_f[q]))
        z6 = fsub(fsub(re_f[p], im_f[p]), fadd(re_f[q], im_f[q]))
        fam = "b0" if rep6[1] % 6 == 0 else "a0"
        exp_d6, exp_dy6, exp_z6 = T5[(fam, reg)]
        assert d6 == exp_d6, (rep6, reg, br, "Dx6", d6, exp_d6)
        assert dy6 == exp_dy6, (rep6, reg, br, "Dy6", dy6, exp_dy6)
        assert z6 == exp_z6, (rep6, reg, br, "z6", z6, exp_z6)
        out["regions"].append(dict(rep6=list(rep6), region=reg, eps0=br,
                                   p=p, q=q, rmax=rmax, rmin=rmin,
                                   top2=top2, Dx6=list(d6), Dy6=list(dy6),
                                   z6=list(z6)))
    chk("T5: region ordering analysis (argmax v, argmin u, re extremes,"
        " top-2 im) unique in all 10 (rep, region, eps0) cases with"
        " explicit region-positive decompositions; Dx/Dy/z closed forms"
        " confirmed", True)

    # --- per-(rep, region, eps0) grounding on smallest real instances ---
    expected_min = {
        ((1, 0), "C1+", None): 397, ((1, 0), "C1-", None): 313,
        ((5, 0), "C1+", None): 157, ((5, 0), "C1-", None): 853,
        ((0, 1), "C2+", 0): 577, ((0, 1), "C2-", 0): 37,
        ((0, 1), "C2-", 1): 193,
        ((0, 5), "C2+", 1): 1321, ((0, 5), "C2-", 0): 61,
        ((0, 5), "C2-", 1): 349,
    }
    for rep6, reg, br in region_cases:
        q = 13
        while True:
            if q % 12 == 1 and is_prime(q):
                piq = sumsq_rep(q)
                if piq and (piq[0] % 6, piq[1] % 6) == rep6:
                    a, b = piq
                    if region_of(rep6, a, b) == reg and \
                       (br is None or eps0_branch_of(rep6, a, b) == br):
                        break
            q += 12
            assert q < 10 ** 7, (rep6, reg, br)
        assert q == expected_min[(rep6, reg, br)], \
            (rep6, reg, br, q, expected_min[(rep6, reg, br)])
        a, b = piq
        fam1 = fam1_of(q)
        els = all_elements(K, piq)
        for kx in (1, 5):
            w0x = (6 - kx) % 6
            pts3 = class_points(els, w0x)
            assert len(pts3) == 3, (q, kx)
            oe = [orbit_eps_of(w, piq) for w in pts3]
            assert sorted(o[0] for o in oe) == [0, 2, 4], (q, kx, oe)
            P = {o[0]: w for o, w in zip(oe, pts3)}
            E = {o[0]: o[1] for o, w in zip(oe, pts3)}
            # T2 grounding
            if rep6[1] % 6 == 0:
                e1 = T2_TRIPLES[rep6]
            else:
                e0 = eps0_branch_of(rep6, a, b)
                e1 = (e0, 0, 0) if rep6 == (0, 1) else (e0, 1, 1)
            if kx == 5:
                e1 = tuple(1 - e for e in e1)
            assert (E[0], E[2], E[4]) == e1, (q, kx, (E[0], E[2], E[4]), e1)
            # T3 grounding (exact Gaussian gcd)
            trip = {}
            for o in ORBITS:
                x, e = orbit_eps_of(P[o], piq)
                trip[o] = {"a5": x if e == 1 else K - x, "eps": e}
            gt3, gtt = g_from_triples(trip)
            for (i, j) in ((0, 2), (0, 4), (2, 4)):
                G = gnorm(ggcd(P[i], P[j]))
                assert G == gval(gt3[(i, j)], q), (q, kx, i, j)
            Gt = gnorm(ggcd(ggcd(P[0], P[2]), P[4]))
            assert Gt == gval(gtt, q), (q, kx, Gt)
            # T1 grounding (signed, kx-aware)
            sgn = 1 if kx == 1 else -1
            for (i, j) in ((0, 2), (2, 4), (0, 4)):
                g = T1_GAPS[rep6][(i, j)]
                assert sgn * (P[i][0] - P[j][0]) == \
                    g[0] * a + g[1] * b, (q, kx, i, j)
            # T4 grounding
            if rep6[1] % 6 == 0:
                tab = dict(T4_IG["b0"])
            else:
                e0 = eps0_branch_of(rep6, a, b)
                tab = dict(T4_IG[(rep6, e0)])
                tab[(2, 4)] = T4_IG_A0_24
            for (i, j), wf in tab.items():
                ig = abs(P[i][1] - P[j][1])
                assert ig == abs(wf[0] * a + wf[1] * b), (q, kx, i, j)
            # T5 grounding
            sh = shape_of(pts3, w0x)
            if rep6[1] % 6 == 0:
                wD = abs(3 * a - 4 * b)
                wDy = 0
                wz = (8 * (b - a) if 3 * a > 4 * b
                      else -(3 * a + 4 * b) // 3)
            elif a > 7 * b:
                wD, wDy, wz = 0, 3 * a + 4 * b, 17 * a // 3
            else:
                wD, wDy, wz = 4 * a - 3 * b, 0, -(4 * a + 3 * b) // 3
            assert sh["Dx"] == wD and sh["Dy"] == wDy and sh["z"] == wz, \
                (q, kx, sh, wD, wDy, wz)
            # T6 + close pair
            assert (sh["Dx"] == 3) == fam1, (q, kx, sh["Dx"], fam1)
            cp = [ij for ij in ((0, 2), (2, 4), (0, 4))
                  if abs(P[ij[0]][0] - P[ij[1]][0]) == 18]
            assert (len(cp) == 1) == fam1, (q, kx, cp, fam1)
            if fam1:
                assert cp == [(2, 4)], (q, kx, cp)
                assert gnorm(ggcd(P[2], P[4])) == 25, (q, kx)
                assert b % 6 == 0, (q, b)
        out["ground"].append(dict(rep6=list(rep6), region=reg, eps0=br,
                                  q=q, a=a, b=b, fam1=fam1))
    chk("grounding: smallest real instance of each of the 10 (rep, region,"
        " eps0) cases matches every closed form (T1-T6, both kx classes,"
        " exact gcd)", True)
    return out

# ---------------- mode: sweep ----------------

def mode_sweep(qmax, qmin=13):
    out = dict(mode="sweep", qmax=qmax, qmin=qmin, n_classes=0,
               n_fam1=0, violations=[],
               tally=dict(k3=0, gap=0, eps=0, G=0, imgap=0, shape=0,
                          fam1_dx3=0, nonfam1_dx3=0, closepair=0,
                          z0mod6_dx0=0, dx0_zeven=0, dich=0, dx3mod6=0,
                          G04_q=0, Gt_q=0))
    samples = []
    q0 = qmin + ((1 - qmin) % 12)
    for q in range(q0, qmax, 12):
        if not is_prime(q):
            continue
        piq = sumsq_rep(q)
        if piq is None or not is_type_R(piq):
            continue
        a, b = piq
        rep6 = (a % 6, b % 6)
        fam1 = fam1_of(q)
        els = all_elements(K, piq)
        recs = {}
        bad = False
        for kx in (1, 5):
            w0x = (6 - kx) % 6
            pts = class_points(els, w0x)
            if len(pts) != 3:
                out["violations"].append(dict(q=q, kx=kx, kind="k!=3",
                                               n=len(pts)))
                bad = True
                break
            oe = [orbit_eps_of(w, piq) for w in pts]
            if sorted(o[0] for o in oe) != [0, 2, 4]:
                out["violations"].append(dict(q=q, kx=kx, kind="orbits",
                                               oe=oe))
                bad = True
                break
            recs[kx] = dict(
                P={o[0]: w for o, w in zip(oe, pts)},
                E={o[0]: o[1] for o, w in zip(oe, pts)},
                sh=shape_of(pts, w0x))
        if bad:
            continue
        out["n_classes"] += 1
        if fam1:
            out["n_fam1"] += 1
        t = out["tally"]
        t["k3"] += 1
        r1, r5 = recs[1], recs[5]
        P1, E1 = r1["P"], r1["E"]
        b0 = rep6[1] % 6 == 0
        e0 = None if b0 else eps0_branch_of(rep6, a, b)
        # (T1) both classes
        gok = True
        for kx, r in ((1, r1), (5, r5)):
            sgn = 1 if kx == 1 else -1
            for ij in ((0, 2), (2, 4), (0, 4)):
                g = T1_GAPS[rep6][ij]
                if sgn * (r["P"][ij[0]][0] - r["P"][ij[1]][0]) != \
                        g[0] * a + g[1] * b:
                    gok = False
                    out["violations"].append(dict(q=q, kx=kx, kind="gap",
                                                  ij=list(ij)))
        if gok:
            t["gap"] += 1
        # (T2)
        if b0:
            e1 = T2_TRIPLES[rep6]
        else:
            e1 = (e0, 0, 0) if rep6 == (0, 1) else (e0, 1, 1)
        if (E1[0], E1[2], E1[4]) == e1 and \
           (r5["E"][0], r5["E"][2], r5["E"][4]) == \
           tuple(1 - e for e in e1):
            t["eps"] += 1
        else:
            out["violations"].append(dict(q=q, kind="eps",
                                          got=(E1[0], E1[2], E1[4]),
                                          want=e1))
        # (T3)
        key = "b0" if b0 else (rep6[0], rep6[1], e0)
        wantG = {ij: gval(T3_G[key][ij], q) for ij in T3_G[key]}
        wantGt = gval(T3_GT[key], q)
        gok = True
        for kx, r in ((1, r1), (5, r5)):
            for ij in ((0, 2), (0, 4), (2, 4)):
                G = gnorm(ggcd(r["P"][ij[0]], r["P"][ij[1]]))
                if G != wantG[ij]:
                    gok = False
                    out["violations"].append(dict(q=q, kx=kx, kind="G",
                                                  ij=list(ij), G=G,
                                                  want=wantG[ij]))
            Gt = gnorm(ggcd(ggcd(r["P"][0], r["P"][2]), r["P"][4]))
            if Gt != wantGt:
                gok = False
                out["violations"].append(dict(q=q, kx=kx, kind="Gt",
                                              Gt=Gt, want=wantGt))
        if gok:
            t["G"] += 1
            if wantG[(0, 4)] == q:
                t["G04_q"] += 1
            if wantGt == q:
                t["Gt_q"] += 1
        # (T4)
        if b0:
            tab = dict(T4_IG["b0"])
        else:
            tab = dict(T4_IG[(rep6, e0)])
            tab[(2, 4)] = T4_IG_A0_24
        iok = True
        for kx, r in ((1, r1), (5, r5)):
            for ij, wf in tab.items():
                ig = abs(r["P"][ij[0]][1] - r["P"][ij[1]][1])
                if ig != abs(wf[0] * a + wf[1] * b):
                    iok = False
                    out["violations"].append(dict(q=q, kx=kx, kind="imgap",
                                                  ij=list(ij)))
        if iok:
            t["imgap"] += 1
        # (T5)
        if b0:
            wD = abs(3 * a - 4 * b)
            wDy = 0
            wz = 8 * (b - a) if 3 * a > 4 * b else -(3 * a + 4 * b) // 3
        elif a > 7 * b:
            wD, wDy, wz = 0, 3 * a + 4 * b, 17 * a // 3
        else:
            wD, wDy, wz = 4 * a - 3 * b, 0, -(4 * a + 3 * b) // 3
        dok = True
        for kx, r in ((1, r1), (5, r5)):
            sh = r["sh"]
            if sh["Dx"] != wD or sh["Dy"] != wDy or sh["z"] != wz:
                dok = False
                out["violations"].append(
                    dict(q=q, kx=kx, kind="shape",
                         got=[sh["Dx"], sh["Dy"], sh["z"]],
                         want=[wD, wDy, wz]))
        if dok:
            t["shape"] += 1
            if (wD != 0) != (wDy != 0):
                t["dich"] += 1
            if wD != 0 and wD % 6 == 3:
                t["dx3mod6"] += 1
        # corollaries
        sh1 = r1["sh"]
        if sh1["z"] % 6 == 0:
            if sh1["Dx"] == 0:
                t["z0mod6_dx0"] += 1
            else:
                out["violations"].append(dict(q=q, kind="z0mod6_dx0"))
        if sh1["Dx"] == 0:
            if sh1["z"] % 2 == 0:
                t["dx0_zeven"] += 1
            else:
                out["violations"].append(dict(q=q, kind="dx0_zeven"))
        # (T6)
        if fam1:
            if sh1["Dx"] == 3:
                t["fam1_dx3"] += 1
            else:
                out["violations"].append(dict(q=q, kind="fam1_dx3",
                                              Dx=sh1["Dx"]))
        else:
            if sh1["Dx"] == 3:
                out["violations"].append(dict(q=q, kind="nonfam1_dx3"))
            else:
                t["nonfam1_dx3"] += 1
        # close pair
        cp = [ij for ij in ((0, 2), (2, 4), (0, 4))
              if abs(P1[ij[0]][0] - P1[ij[1]][0]) == 18]
        if fam1:
            if cp == [(2, 4)] and gnorm(ggcd(P1[2], P1[4])) == 25:
                t["closepair"] += 1
            else:
                out["violations"].append(dict(q=q, kind="closepair", cp=cp))
        elif cp:
            out["violations"].append(dict(q=q, kind="closepair_nonfam1",
                                          cp=cp))
        if len(samples) < 12 and (fam1 or out["n_classes"] % 1500 == 0):
            samples.append(dict(q=q, piq=[a, b], rep6=list(rep6),
                                fam1=fam1,
                                pts1={str(o): [P1[o][0], P1[o][1]]
                                      for o in ORBITS},
                                eps1=[E1[0], E1[2], E1[4]],
                                Dx=sh1["Dx"], Dy=sh1["Dy"], z=sh1["z"],
                                G={f"{i}{j}": wantG[(i, j)]
                                   for (i, j) in ((0, 2), (0, 4), (2, 4))},
                                Gt=wantGt))
    out["samples"] = samples
    out["all_ok"] = len(out["violations"]) == 0
    return out

# ---------------- main ----------------

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "subcase"
    if mode == "subcase":
        out = mode_subcase()
    elif mode == "sweep":
        qmax = int(sys.argv[2]) if len(sys.argv) > 2 else 1000000
        qmin = int(sys.argv[3]) if len(sys.argv) > 3 else 13
        out = mode_sweep(qmax, qmin)
    else:
        raise SystemExit(f"unknown mode {mode}")
    print(json.dumps(out, ensure_ascii=False))
    if not out.get("all_ok"):
        sys.exit(1)

if __name__ == "__main__":
    main()
