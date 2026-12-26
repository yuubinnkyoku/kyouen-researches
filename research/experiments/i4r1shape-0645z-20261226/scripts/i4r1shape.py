#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
i4r1shape.py — fam1 I4R1 / I1I5 構造定理検証器（2026-12-26 0645z fastlane）

主張（全称・手証明は kit README）:
  T-A (counting): fam1 I4R1 (M=625q, {t,b}={4,s}, s^2+9=25q) / I1I5 (M=3125q,
      s^2+9=125q) の q 素数インスタンスは k=3（I4R1 は gamma=0 強制、I1I5 は C1 族）。
  T-B (shape): 両 w0x クラスで Dx=3, Dy=0, z は (j,c) ブランチの s 一次閉形式。
      close pair は唯一（A-gap 18）で第3点は x-端点側。
  T-C (canonical G): close pair のガウス gcd ノルムは常に 25（t=4 側）。

modes:
  census S_MAX       fam1 インスタンス全列挙（M<=25*(S_MAX^2+9) 近傍）し地上真理検証
  pattern BOUND_M    I4R1/I1I5 パターン全掃引（fam1 外含む）: k, Dx, fam1<->Dx=3 対応
  branch            (j,c) 全ブランチの記号一次形式構成・150/750 帰納チェック
"""
import sys, json, math
from fractions import Fraction

# ---------------- Miller-Rabin (deterministic for < 3.3e24) ----------------
_MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)

def is_prime(n):
    if n < 2:
        return False
    for p in _MR_BASES:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in _MR_BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        ok = False
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                ok = True
                break
        if not ok:
            return False
    return True

# ---------------- Gaussian integers (re, im) ----------------
def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])

def gconj(z):
    return (z[0], -z[1])

def gnorm(z):
    return z[0] * z[0] + z[1] * z[1]

def gdiv_exact(z, w):
    """exact division in Z[i]; None if not divisible"""
    n = gnorm(w)
    num = gmul(z, gconj(w))
    if num[0] % n == 0 and num[1] % n == 0:
        return (num[0] // n, num[1] // n)
    return None

def ggcd(z, w):
    """Gaussian gcd via Euclid with rounded quotient; returns (a,b) with N>0 or (0,0)"""
    z, w = tuple(z), tuple(w)
    while w != (0, 0):
        n = gnorm(w)
        num = gmul(z, gconj(w))
        q = (round(num[0] / n), round(num[1] / n))  # nearest, ties away irrelevant
        # exact integer rounding
        def rnd(v):
            if v >= 0:
                return (v + n // 2) // n
            return -((-v + n // 2) // n)
        q = (rnd(num[0]), rnd(num[1]))
        r = (z[0] - gmul(q, w)[0], z[1] - gmul(q, w)[1])
        z, w = w, r
    return z

UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def sumsq_rep(q):
    """first-quadrant rep (a,b), a>=b>=1, of prime q==1 mod 4; None if none"""
    a = math.isqrt(q)
    while a >= 1:
        b2 = q - a * a
        if b2 >= 0:
            b = math.isqrt(b2)
            if b * b == b2 and a >= b >= 1:
                return (a, b)
        a -= 1
    return None

# ---------------- class points ----------------
def class_points(M_elements, w0x):
    """select points: re % 6 == kx, im % 6 == 0, im > 0"""
    kx = (6 - w0x) % 6
    pts = []
    for (a, s) in M_elements:
        if s > 0 and s % 6 == 0 and a % 6 == kx:
            pts.append((a, s))
    pts.sort()
    return pts

def all_elements_I4R1(pi_q):
    """M = 5^4 * q: tuples (a5, aq) in [0,4]x[0,1] x 4 units"""
    p5 = (2, 1)
    p5c = gconj(p5)
    pq, pqc = pi_q, gconj(pi_q)
    els = set()
    base = []
    for a5 in range(5):
        w = (1, 0)
        for _ in range(a5):
            w = gmul(w, p5)
        for _ in range(4 - a5):
            w = gmul(w, p5c)
        for aq in range(2):
            v = w
            if aq == 1:
                v = gmul(v, pq)
            else:
                v = gmul(v, pqc)
            base.append(v)
    for b in base:
        for u in UNITS:
            els.add(gmul(u, b))
    return els

def all_elements_I1I5(pi_q):
    """M = 5^5 * q: tuples (a5, aq) in [0,5]x[0,1] x 4 units"""
    p5 = (2, 1)
    p5c = gconj(p5)
    pq, pqc = pi_q, gconj(pi_q)
    els = set()
    base = []
    for a5 in range(6):
        w = (1, 0)
        for _ in range(a5):
            w = gmul(w, p5)
        for _ in range(5 - a5):
            w = gmul(w, p5c)
        for aq in range(2):
            v = w
            if aq == 1:
                v = gmul(v, pq)
            else:
                v = gmul(v, pqc)
            base.append(v)
    for b in base:
        for u in UNITS:
            els.add(gmul(u, b))
    return els

def shape_of(pts, w0x):
    """K3320 shape (X, T, z, Dx, Dy, p, q) from class points; asserts k=3"""
    assert len(pts) == 3, f"k={len(pts)}"
    xy = [((a + w0x) // 6, s // 6) for (a, s) in pts]
    for (x, y) in xy:
        assert (x * 6 - w0x) ** 2 + (6 * y) ** 2 >= 0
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

def close_pair(pts):
    """pairs with raw A-gap 18"""
    out = []
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            if abs(pts[i][0] - pts[j][0]) == 18:
                out.append((i, j))
    return out

def branch_of_alpha(alpha, Kp, pi_q):
    """(j, c) of alpha = pi5^j pi5c^{Kp-j} piq^c piqc^{1-c} (Kp = 5-part exponent in N(alpha)).
    j in {0, Kp} forced (5 does not divide alpha as a Gaussian integer since 5 !| Re).
    c=1 iff the q-part is an associate of pi_q."""
    # divide out 5-part
    rest = alpha
    j = 0
    p5 = (2, 1)
    p5c = gconj(p5)
    # at most one of p5/p5c divides alpha (else 5 | alpha)
    jj = 0
    r = rest
    while True:
        nxt = gdiv_exact(r, p5)
        if nxt is None:
            break
        r = nxt
        jj += 1
    jc = 0
    r2 = rest
    while True:
        nxt = gdiv_exact(r2, p5c)
        if nxt is None:
            break
        r2 = nxt
        jc += 1
    assert (jj == 0 or jc == 0), "both pi5 and pi5c divide alpha => 5 | alpha"
    assert jj + jc == Kp, f"5-part exponent {jj}+{jc} != {Kp}"
    j = jj
    rest = r if jj > 0 else r2
    # q-part: associate of pi_q (c=1) or conj(pi_q) (c=0)
    q = gnorm(rest)
    assoc = {(q, 0), (-q, 0), (0, q), (0, -q)}
    if gmul(rest, gconj(pi_q)) in assoc:
        return (j, 1)
    if gmul(rest, pi_q) in assoc:
        return (j, 0)
    raise AssertionError("q-part is not an associate of pi_q or conj(pi_q)")

# ---------------- affine forms (a*s + b, Fractions) ----------------
class Aff:
    __slots__ = ("a", "b")
    def __init__(self, a=0, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)
    def __add__(self, o):
        o = _aff(o)
        return Aff(self.a + o.a, self.b + o.b)
    __radd__ = __add__
    def __neg__(self):
        return Aff(-self.a, -self.b)
    def __sub__(self, o):
        o = _aff(o)
        return Aff(self.a - o.a, self.b - o.b)
    def __rsub__(self, o):
        o = _aff(o)
        return o - self
    def __mul__(self, o):
        if isinstance(o, GAff):
            return o * self  # constant x affine
        o = _aff(o)
        if o.a != 0 and self.a != 0:
            raise ValueError("quadratic product of two s-dependent forms")
        if o.a == 0:
            return Aff(self.a * o.b, self.b * o.b)
        return Aff(o.a * self.b, o.b * self.b)
    __rmul__ = __mul__
    def eval(self, s):
        return self.a * s + self.b
    def is_const(self):
        return self.a == 0
    def const(self):
        assert self.a == 0
        return self.b
    def __repr__(self):
        return f"({self.a})*s + ({self.b})"

def _aff(o):
    if isinstance(o, Aff):
        return o
    return Aff(0, Fraction(o))

class GAff:
    """Gaussian affine: (re, im) each Aff"""
    __slots__ = ("re", "im")
    def __init__(self, re, im):
        if not isinstance(re, Aff):
            re = _aff(re)
        if not isinstance(im, Aff):
            im = _aff(im)
        self.re = re
        self.im = im
    @staticmethod
    def const(z):
        return GAff(Fraction(z[0]), Fraction(z[1]))
    def __add__(self, o):
        return GAff(self.re + o.re, self.im + o.im)
    def __neg__(self):
        return GAff(-self.re, -self.im)
    def __sub__(self, o):
        return GAff(self.re - o.re, self.im - o.im)
    def __mul__(self, o):
        if isinstance(o, GAff):
            if self.is_const():
                c = self.as_const()
                return GAff(c[0] * o.re - c[1] * o.im, c[0] * o.im + c[1] * o.re)
            if o.is_const():
                c = o.as_const()
                return GAff(c[0] * self.re - c[1] * self.im, c[0] * self.im + c[1] * self.re)
            raise ValueError("non-affine product")
        # scalar (Aff/Fraction/int): scale both coordinates
        return GAff(self.re * o, self.im * o)
    def conj(self):
        return GAff(self.re, -self.im)
    def is_const(self):
        return self.re.is_const() and self.im.is_const()
    def as_const(self):
        return (self.re.const(), self.im.const())
    def eval(self, s):
        return (self.re.eval(s), self.im.eval(s))
    def rot(self, u):
        return GAff.const(u) * self
    def __repr__(self):
        return f"GAff[{self.re} , {self.im}]"

def gdiv_fixed(z, w):
    """z affine / w constant Gaussian (plain tuple): z * conj(w) / N(w)"""
    n = Fraction(gnorm(w))
    num = z * GAff.const(gconj(w))
    inv = 1 / n
    return GAff(num.re * inv, num.im * inv)

# ---------------- symbolic sub-branch engine ----------------
PI5 = (2, 1)

def build_forms(family, j):
    """Affine forms for one family and 5-part direction j in {0, Kp}.
    j = Kp  <=> pi5^Kp | alpha0 (s = 4 mod 25);  j = 0 <=> pi5c^Kp | alpha0 (s = -4 mod 25).
    c (q-part direction) is FORCED by j (kit README Thm S0):
      j = Kp  => beta = alpha0/F is first quadrant, re>im>0  => beta = pi_q      (c=1)
      j = 0   => beta is 2nd quadrant, -conj(beta) = pi_q                  (c=0)
    Orbits (units x conj) of norm-M elements: O_a = {(a,1),(K-a,0)} x units.
    Class points always come from O_K (w1), O_{K-2} (w2), O_{K-4} (third)."""
    K = 4 if family == "I4R1" else 5
    Kp = 2 if family == "I4R1" else 3
    p5, p5c = PI5, gconj(PI5)
    alpha = GAff(Fraction(3), Aff(1, 0))  # 3 + s i
    g0 = gmul(p5, p5)                     # (3,4)
    F = (1, 0)
    for _ in range(j):
        F = gmul(F, p5)
    for _ in range(Kp - j):
        F = gmul(F, p5c)
    piq = gdiv_fixed(alpha, F)            # beta: q-part affine form
    w1 = GAff.const(g0) * alpha           # element (K, c)  -> orbit O_K
    w2 = (-GAff.const(g0)) * alpha.conj() # element (K-2, 1-c) -> orbit O_{K-2}
    base_third = (1, 0)
    for _ in range(K - 4):
        base_third = gmul(base_third, p5)
    for _ in range(4):
        base_third = gmul(base_third, p5c)
    e1 = GAff.const(base_third) * piq     # third-pair rep: in O_{K-4} iff j=Kp (its conj-partner covers j=0)
    forms = {}
    for a5 in range(K + 1):
        base = (1, 0)
        for _ in range(a5):
            base = gmul(base, p5)
        for _ in range(K - a5):
            base = gmul(base, p5c)
        forms[(a5, 0)] = GAff.const(base) * piq
        forms[(a5, 1)] = GAff.const(base) * piq.conj()
    return dict(K=K, Kp=Kp, j=j, c=1 if j == Kp else 0, piq=piq, w1=w1, w2=w2,
                e1=e1, forms=forms)

def orbit_of(a5, ch, K, c):
    """orbit index of element form base_{a5} * (piq if ch==0 else conj(piq))"""
    return a5 if ((ch == 0) == (c == 1)) else K - a5

def subbranch_report(family, r, s0):
    """Symbolic verification for one sub-branch: family + residue class
    s = r mod L (L=150 I4R1 / 750 I1I5), s0 = minimal instance in the class.
    Proves, for ALL s >= s0 in the class (hence all fam1 instances of the class):
      k=3, close pair unique (A-gap 18, gcd norm 25), Dx=3, Dy=0,
      z closed form, third point far (>=36), orbit structure {O_{K-4},O_{K-2},O_K}."""
    K = 4 if family == "I4R1" else 5
    Kp = 2 if family == "I4R1" else 3
    dstep = 150 if family == "I4R1" else 750
    assert s0 % dstep == r % dstep
    j = Kp if s0 % 25 == 4 else 0
    c = 1 if j == Kp else 0
    kx = (3 - 4 * s0) % 6
    w0x = 1 if kx == 5 else 5
    br = build_forms(family, j)
    res = dict(family=family, residue=r, mod=dstep, s0=s0, j=j, c=c, kx=kx, w0x=w0x,
               checks=[], forms={}, K=K)
    ok = True
    def chk(name, cond, detail=""):
        nonlocal ok
        res["checks"].append(dict(name=name, ok=bool(cond), detail=str(detail)[:200]))
        if not cond:
            ok = False
    # --- 1. integrality of every (a5, ch) form at s0 and s0+dstep ---
    for (a5, ch), form in sorted(br["forms"].items()):
        for s in (s0, s0 + dstep):
            v = form.eval(s)
            chk(f"int_{a5}_{ch}@{s}", v[0].denominator == 1 and v[1].denominator == 1, str(v))
    # --- 2. orbit census: mod-6 selection (constant on the class) ---
    cands = []  # (orbit, a5, ch, unit_index, form, imval)
    for (a5, ch), form in sorted(br["forms"].items()):
        v0 = form.eval(s0)
        base = (int(v0[0]), int(v0[1]))
        for ui, u in enumerate(UNITS):
            rr = gmul(u, base)
            if rr[1] % 6 == 0 and rr[0] % 6 == kx:
                cands.append((orbit_of(a5, ch, K, c), a5, ch, ui, form, rr[1]))
    orbits = sorted(set(x[0] for x in cands))
    chk("orbits={K-4,K-2,K}", orbits == [K - 4, K - 2, K], f"orbits={orbits}")
    winners = {}
    for orb in orbits:
        grp = [x for x in cands if x[0] == orb]
        chk(f"cands_orbit{orb}==2", len(grp) == 2, f"{[(x[1],x[2],x[3]) for x in grp]}")
        ims = [gmul(UNITS[x[3]], (int(x[4].eval(s0)[0]), int(x[4].eval(s0)[1])))[1] for x in grp]
        chk(f"im_opposite_orbit{orb}", ims[0] * ims[1] < 0, f"ims={ims}")
        pos = [x for x in grp if gmul(UNITS[x[3]], (int(x[4].eval(s0)[0]), int(x[4].eval(s0)[1])))[1] > 0]
        chk(f"winner_unique_orbit{orb}", len(pos) == 1, f"{len(pos)}")
        winners[orb] = pos[0]
    # winners: affine point forms
    Pforms = {}
    for orb in sorted(winners):
        _orb, a5, ch, ui, form, _im = winners[orb]
        rot = GAff.const(UNITS[ui]) * form
        Pforms[orb] = rot
        # im > 0 for all s >= s0: value > 0 and slope >= 0
        chk(f"Sslope_orbit{orb}", rot.im.eval(s0) > 0 and rot.im.a >= 0, f"im={rot.im}")
        res["forms"][f"P{orb}"] = [str(rot.re), str(rot.im)]
    # --- 3. assign: A/B = close pair (orbits K, K-2, A = larger re), C = orbit K-4 ---
    PK, PKm2, PKm4 = Pforms[K], Pforms[K - 2], Pforms[K - 4]
    gap = PK.re - PKm2.re
    chk("closegap_const18", gap.is_const() and abs(gap.const()) == 18, str(gap))
    if gap.const() > 0:
        PA, PB = PK, PKm2
        res["A_orbit"], res["B_orbit"] = K, K - 2
    else:
        PA, PB = PKm2, PK
        res["A_orbit"], res["B_orbit"] = K - 2, K
    PC = PKm4
    res["C_orbit"] = K - 4
    # third point far from both close pair points (raw A-gap >= 36, moving away)
    for nm, d in (("CA", PC.re - PA.re), ("CB", PC.re - PB.re)):
        v0 = d.eval(s0)
        chk(f"gap_{nm}>=36", abs(v0) >= 36 and (d.a == 0 or d.a * v0 > 0),
            f"form={d} val@{s0}={v0}")
    # --- 4. coordinates x=(A+w0x)/6, y=im/6 ---
    def xy(P):
        return (Aff(P.re.a / 6, (P.re.b + w0x) / 6), Aff(P.im.a / 6, P.im.b / 6))
    xA, yA = xy(PA); xB, yB = xy(PB); xC, yC = xy(PC)
    for nm, f in (("xA", xA), ("xB", xB), ("xC", xC),
                  ("yA", yA), ("yB", yB), ("yC", yC)):
        res["forms"][nm] = str(f)
        for s in (s0, s0 + dstep):
            chk(f"int_{nm}@{s}", f.eval(s).denominator == 1, str(f.eval(s)))
    vA, vB, vC = xA + yA, xB + yB, xC + yC
    uA, uB, uC = xA - yA, xB - yB, xC - yC
    # --- 5. ordering comparisons (value at s0 + slope keeps sign for all s >= s0) ---
    def gt(nm, f, g):
        d = f - g
        v0 = d.eval(s0)
        good = v0 > 0 and d.a >= 0
        chk(f"gt_{nm}", good, f"form={d} val@{s0}={v0}")
        return good
    def lt(nm, f, g):
        d = f - g
        v0 = d.eval(s0)
        good = v0 < 0 and d.a <= 0
        chk(f"lt_{nm}", good, f"form={d} val@{s0}={v0}")
        return good
    # v-order: p = argmax v = C  (vC > vA > vB, each stable for all s >= s0)
    gt("vC>vA", vC, vA); gt("vC>vB", vC, vB); gt("vA>vB", vA, vB)
    # u-order: q = argmin u = A
    lt("uA<uB", uA, uB); lt("uA<uC", uA, uC)
    # x-order: xC max, xB min (with xA - xB = 3)
    gt("xC>xA", xC, xA); gt("xA>xB", xA, xB)
    # y-order: yC > yA > yB (T = yC + yA)
    gt("yC>yA", yC, yA); gt("yA>yB", yA, yB)
    # --- 6. shape constants (p = C, q = A) ---
    # X = max x - min x = xC - xB (xC max, xB min)
    chk("xA-xB=3", (xA - xB).is_const() and (xA - xB).const() == 3, str(xA - xB))
    Xf = xC - xB
    Dxf = Xf - (xC - xA)  # p=C, q=A: x_p - x_q = xC - xA
    chk("Dx=3", Dxf.is_const() and Dxf.const() == 3, str(Dxf))
    # T = top-2 y = yC + yA; Dy = T - (y_p + y_q) = (yC+yA)-(yC+yA) = 0 structural
    Dyf = (yC + yA) - (yC + yA)
    chk("Dy=0", Dyf.is_const() and Dyf.const() == 0, "structural (p=C,q=A)")
    # z = u_p - v_q = uC - vA
    z = uC - vA
    res["forms"]["z"] = str(z)
    chk("z_int@s0", z.eval(s0).denominator == 1, str(z.eval(s0)))
    chk("z_int@s0+d", z.eval(s0 + dstep).denominator == 1, str(z.eval(s0 + dstep)))
    # closed form: j=Kp: -(8s+168)/25 ; j=0: -(8s+7)/25
    zpred = Aff(Fraction(-8, 25), Fraction(-168 if j == Kp else -7, 25))
    chk("z_closed_form", z.a == zpred.a and z.b == zpred.b, f"z={z} pred={zpred}")
    # v/u difference forms (record for README)
    res["forms"]["vC-vA"] = str(vC - vA)
    res["forms"]["uC-uA"] = str(uC - uA)
    res["forms"]["xC-xA"] = str(xC - xA)
    # --- 7. canonical G: gcd(w1, w2) raw elements, norm 25, at both sample s ---
    for s in (s0, s0 + dstep):
        w1v = br["w1"].eval(s); w2v = br["w2"].eval(s)
        g = ggcd((int(w1v[0]), int(w1v[1])), (int(w2v[0]), int(w2v[1])))
        chk(f"gcd_norm=25@{s}", gnorm(g) == 25, f"gcd={g} N={gnorm(g)}")
    res["ok"] = ok
    return res

# ---------------- branch mode ----------------
def mode_branch():
    out = dict(mode="branch", branches=[])
    # sub-branches: (family, residue r mod L, minimal instance s0)
    specs = [
        ("I4R1", 4, 304), ("I4R1", 104, 104), ("I4R1", 46, 346), ("I4R1", 146, 146),
        ("I1I5", 46, 46), ("I1I5", 296, 296), ("I1I5", 454, 1204), ("I1I5", 704, 2204),
    ]
    for (fam, r, s0) in specs:
        out["branches"].append(subbranch_report(fam, r, s0))
    out["all_ok"] = all(b["ok"] for b in out["branches"])
    return out

# ---------------- census ----------------
def fam1_instances(family, s_max):
    """s even, 3 !| s, s>4, s^2 = -9 mod 25 (I4R1) / 125 (I1I5), q prime"""
    out = []
    if family == "I4R1":
        # s^2 = 16 mod 25 => s = ±4 mod 25; even => s = 4 or 46 mod 50
        res = (4, 46)
        mod = 50
        div = 25
    else:
        # s^2 = -9 mod 125 => s = 46 or 79 mod 125; even => s = 46 or 204 mod 250
        res = (46, 204)
        mod = 250
        div = 125
    for r in res:
        s = r
        while s <= s_max:
            if s > 4 and s % 3 != 0:
                q_num = s * s + 9
                assert q_num % div == 0
                q = q_num // div
                if q > 1 and is_prime(q):
                    out.append((s, q))
            s += mod
    return out

def elem_orbit(w, pi_q, K):
    """orbit index a of element w = unit * pi5^a5 pi5c^(K-a5) pi_q^aq:
    orbit O_a = {(a,1),(K-a,0)} x units."""
    p5, p5c = (2, 1), (2, -1)
    for a5 in range(K + 1):
        base = (1, 0)
        for _ in range(a5):
            base = gmul(base, p5)
        for _ in range(K - a5):
            base = gmul(base, p5c)
        for aq in (0, 1):
            rest = gmul(base, pi_q if aq == 1 else gconj(pi_q))
            for u in UNITS:
                if gmul(u, rest) == w:
                    return a5 if aq == 1 else K - a5
    raise AssertionError(f"element {w} not found in orbit enumeration")

def verify_instance(family, s, q, checks):
    """ground-truth verification of one fam1 instance; returns record"""
    if family == "I4R1":
        M = 625 * q
        pi_q = sumsq_rep(q)
        els = all_elements_I4R1(pi_q)
    else:
        M = 3125 * q
        pi_q = sumsq_rep(q)
        els = all_elements_I1I5(pi_q)
    assert pi_q is not None
    alpha = (3, s)
    Kp = 2 if family == "I4R1" else 3
    jc = branch_of_alpha(alpha, Kp, pi_q)
    rec = dict(family=family, s=s, q=q, M=M, branch=jc, classes={})
    for w0x in (1, 5):
        pts = class_points(sorted(els), w0x)
        k = len(pts)
        c = dict(k=k)
        checks["classes"] += 1
        if k != 3:
            c["violation"] = "k!=3"
            checks["k3_fail"] += 1
            rec["classes"][str(w0x)] = c
            continue
        sh = shape_of(pts, w0x)
        cp = close_pair(pts)
        c.update(X=sh["X"], T=sh["T"], z=sh["z"], Dx=sh["Dx"], Dy=sh["Dy"])
        c["points"] = [list(p) for p in sh["xy"]]
        c["raw"] = [list(p) for p in pts]
        if len(cp) != 1:
            c["violation"] = f"close pairs {len(cp)}"
            checks["cp_fail"] += 1
        else:
            i, jj = cp[0]
            g = ggcd(pts[i], pts[jj])
            c["G_canon"] = gnorm(g)
            if gnorm(g) != 25:
                checks["G_fail"] += 1
                c["violation"] = f"G={gnorm(g)}"
        if sh["Dx"] != 3 or sh["Dy"] != 0:
            checks["shape_fail"] += 1
            c["violation"] = c.get("violation", "") + f" Dx={sh['Dx']} Dy={sh['Dy']}"
        # z closed form: j = Kp if s = 4 mod 25 else 0
        j = Kp if s % 25 == 4 else 0
        zpred = (-(8 * s + (168 if j == Kp else 7)) // 25) if (8 * s + (168 if j == Kp else 7)) % 25 == 0 else None
        c["z_pred"] = zpred
        if zpred is None or zpred != sh["z"]:
            checks["zform_fail"] += 1
            c["violation"] = c.get("violation", "") + f" z={sh['z']} zpred={zpred}"
        # orbit membership: the 3 points come from orbits {K-4, K-2, K}
        orbs = set()
        for p in pts:
            r = elem_orbit(p, pi_q, 4 if family == "I4R1" else 5)
            orbs.add(r)
        c["orbits"] = sorted(orbs)
        Kor = 4 if family == "I4R1" else 5
        if orbs != {Kor - 4, Kor - 2, Kor}:
            checks["orbit_fail"] += 1
            c["violation"] = c.get("violation", "") + f" orbits={sorted(orbs)}"
        rec["classes"][str(w0x)] = c
    return rec

def mode_census(s_max):
    checks = dict(classes=0, k3_fail=0, cp_fail=0, G_fail=0, shape_fail=0,
                   zform_fail=0, orbit_fail=0)
    fams = []
    for family in ("I4R1", "I1I5"):
        insts = fam1_instances(family, s_max)
        recs = []
        for (s, q) in insts:
            recs.append(verify_instance(family, s, q, checks))
        fams.append(dict(family=family, count=len(insts),
                         s_max=s_max,
                         M_max=max((r["M"] for r in recs), default=0),
                         branch_tally={}, records=recs))
        for r in recs:
            fams[-1]["branch_tally"][str(r["branch"])] = fams[-1]["branch_tally"].get(str(r["branch"]), 0) + 1
    # cross-check with old census bound 1e9
    old = {}
    for f in fams:
        old[f["family"]] = sum(1 for r in f["records"] if r["M"] <= 10**9)
    out = dict(mode="census", s_max=s_max, checks=checks,
               counts_old_1e9=old, families=fams)
    return out

# ---------------- pattern scan (fam1 not required) ----------------
def mode_pattern(bound_M):
    """all I4R1 (M=625q, q=1 mod 12 prime) / I1I5 (M=3125q, q=5 mod 12 prime)
    classes: k, Dx, fam1 flag. Tests: Dx=3 <=> fam1 (within k=3)."""
    out = dict(mode="pattern", bound_M=bound_M, families=[])
    for family in ("I4R1", "I1I5"):
        f5 = 625 if family == "I4R1" else 3125
        qmax = bound_M // f5
        recs = []
        tally = dict(total=0, k3=0, k3_fam1_Dx3=0, k3_fam1_notDx3=0,
                     k3_nonfam1_Dx3=0, k3_nonfam1_notDx3=0, k_not3=0)
        q = 5 if family == "I1I5" else 13
        # iterate primes in the right residue
        for cand in range(2, qmax + 1):
            if cand % 12 != (1 if family == "I4R1" else 5):
                continue
            if not is_prime(cand) or cand == 5:
                continue
            M = f5 * cand
            pi_q = sumsq_rep(cand)
            els = all_elements_I4R1(pi_q) if family == "I4R1" else all_elements_I1I5(pi_q)
            pts = class_points(sorted(els), 1)
            k = len(pts)
            pts5 = class_points(sorted(els), 5)
            assert len(pts5) == k, f"k w0x-dependent at M={M}"
            tally["total"] += 1
            tally[f"k={k}"] = tally.get(f"k={k}", 0) + 1
            fam1 = False
            n25 = f5 * cand // 25  # = 25q for I4R1, 125q for I1I5
            sq = n25 - 9
            r = math.isqrt(sq)
            if r * r == sq and r % 2 == 0 and r > 4 and (r * r + 9) % (25 if family == "I4R1" else 125) == 0:
                fam1 = True
            if k != 3:
                tally["k_not3"] += 1
                continue
            tally["k3"] += 1
            sh = shape_of(pts, 1)
            sh5 = shape_of(pts5, 5)
            assert sh["Dx"] == sh5["Dx"] and sh["z"] == sh5["z"] and sh["Dy"] == sh5["Dy"], \
                f"shape w0x-mismatch M={M}"
            is3 = (sh["Dx"] == 3)
            if fam1 and is3:
                tally["k3_fam1_Dx3"] += 1
            elif fam1 and not is3:
                tally["k3_fam1_notDx3"] += 1
            elif (not fam1) and is3:
                tally["k3_nonfam1_Dx3"] += 1
            else:
                tally["k3_nonfam1_notDx3"] += 1
            Kor = 4 if family == "I4R1" else 5
            orbs = sorted(set(elem_orbit(p, pi_q, Kor) for p in pts))
            recs.append(dict(M=M, q=cand, k=k, fam1=fam1,
                             X=sh["X"], T=sh["T"], z=sh["z"], Dx=sh["Dx"], Dy=sh["Dy"],
                             orbits=orbs))
        out["families"].append(dict(family=family, tally=tally,
                                    k3_records=recs))
    return out

def mode_oos(s_lo, s_hi):
    """out-of-sample: fam1 instances in (s_lo, s_hi], verify all theorem
    predictions (k=3, close pair unique, G=25, Dx=3, Dy=0, z closed, orbits)."""
    out = dict(mode="oos", s_lo=s_lo, s_hi=s_hi, families=[], all_ok=True)
    for family in ("I4R1", "I1I5"):
        K = 4 if family == "I4R1" else 5
        Kp = 2 if family == "I4R1" else 3
        div = 25 if family == "I4R1" else 125
        recs = []
        start = s_lo + 2 if s_lo % 2 == 0 else s_lo + 1
        for s in range(start, s_hi + 1, 2):
            if s % 3 == 0 or (s * s + 9) % div:
                continue
            q = (s * s + 9) // div
            if q <= 1 or not is_prime(q):
                continue
            pi_q = sumsq_rep(q)
            els = all_elements_I4R1(pi_q) if family == "I4R1" else all_elements_I1I5(pi_q)
            j = Kp if s % 25 == 4 else 0
            zpred = -(8 * s + (168 if j == Kp else 7)) // 25
            for w0x in (1, 5):
                pts = class_points(sorted(els), w0x)
                ok = len(pts) == 3
                if ok:
                    sh = shape_of(pts, w0x)
                    cp = close_pair(pts)
                    g = ggcd(*[pts[i] for i in cp[0]]) if len(cp) == 1 else (0, 0)
                    orbs = sorted(set(elem_orbit(p, pi_q, K) for p in pts))
                    ok = (len(cp) == 1 and sh["Dx"] == 3 and sh["Dy"] == 0
                          and sh["z"] == zpred and gnorm(g) == 25
                          and orbs == sorted({K - 4, K - 2, K}))
                recs.append(dict(s=s, q=q, M=(625 if family == "I4R1" else 3125) * q,
                                 w0x=w0x, ok=bool(ok)))
                if not ok:
                    out["all_ok"] = False
        out["families"].append(dict(family=family, count=len(recs),
                                     classes_ok=sum(1 for r in recs if r["ok"])))
    return out

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "branch"
    if mode == "branch":
        res = mode_branch()
    elif mode == "census":
        s_max = int(sys.argv[2]) if len(sys.argv) > 2 else 31622
        res = mode_census(s_max)
    elif mode == "pattern":
        bound = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9
        res = mode_pattern(bound)
    elif mode == "oos":
        s_lo = int(sys.argv[2]) if len(sys.argv) > 2 else 31622
        s_hi = int(sys.argv[3]) if len(sys.argv) > 3 else 60000
        res = mode_oos(s_lo, s_hi)
    else:
        print(f"unknown mode {mode}", file=sys.stderr)
        return 2
    print(json.dumps(res, sort_keys=True))
    return 0

if __name__ == "__main__":
    sys.exit(main())
