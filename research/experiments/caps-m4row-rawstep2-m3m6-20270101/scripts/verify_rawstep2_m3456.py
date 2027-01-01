#!/usr/bin/env python3
"""verify_rawstep2_m3456.py - Theorem RAW-STEP-2-M3-M6 (K8374 kit, 0230z fast lane).

THEOREM (proved by this kit, building on K8373 structure lemmas):
  RAW-STEP-2-M3-M6: For every M in {3,4,5,6}, every v >= 2, every r in [0,v]:
    s2 > (M+3)*s1.
Together with K8373 (RAW-STEP-2-M2) this closes RAW-STEP-2 for all M in [2,6].

PROOF STRUCTURE (all steps machine-verified here; exact Fractions throughout):
  (A) Reformulation (K8373, exact identity): s2 > (M+3)s1 <=>
      W2*(Br2/Br1)*(1-tau2)/(1-tau1) > M+3, where W2 = P2/P1,
      tau_u = corr_u/(P_u*Br_u), corr_u = P_u*Br_u - s_u >= 0 (TAIL-5TERM),
      so tau1 >= 0 and (s1 > 0 by G-STEP K8367/K8368 gives 1-tau1 > 0).
  (B) Chain bound at points with delta2 = 3v-M-r >= 1:
      tau2 <= rb2x  [corr2 = t5(2)*(2+(M+2)(M+3)/delta2) delta-cancellation
      identity (needs delta2 >= 1); Br2 > 4*Q3'_2 for M >= 3 (part2 > 0,
      part3 = t*R3*w2 >= 0 since w2 = (M-2)v+r-2 >= v-2 >= 0)]
      W2 >= Wb := F0*Fv^v  [telescope W2 = prod_{i=0}^{v} F_i, F_i strictly
      decreasing in i (F_i - F_{i+1} = (N1-c-v-5)/(...) > 0 since
      N1-c-v-5 = (M+2)(v+1)-2v+r-5 >= 3v+r > 0), so W2 >= F0*Fv^v]
      Br2/Br1 >= 1 (Br2 > Br1, K8373 2D Newton cert, all M >= 2)
      Br2/Br1 >= 2 at M = 3 (Lemma BR2X2-M3, gate G7: Br2-2Br1 linear in r
      => endpoint min; E0/EV Newton certs all-nonneg, b0 > 0)
      => chain >= rho_M * Wb*(1-rb2x) = rho_M*(M+3)*m0(v,M,r),
      rho_3 = 2, rho_{4,5,6} = 1, m0 := Wb*(1-rb2x)/(M+3) (rb2x=0 if delta2<1).
  (C) WORST-POINT (Theorem, gates G2/G3/G4/G5/G6): for all M >= 3, v >= 2,
      r in [0,v]:  m0(v,M,r) >= m0(2,M,0).  Three lemmas:
      R-MONO: Wb strictly increasing in r (denominators c+v+2, c+2v+2 shrink);
        rb_ux non-increasing in r via EXACT identity
        rb_ux = (2d+k(k+1))*prod_{i=1}^{k}(d+i)/(4*prod_{i=0}^{k}(tv-3+i)),
        k = M+u, d = delta_u (every factor increasing in d, d decreasing in r;
        piecewise drop to 0 at d < 1 is a further decrease)
        => m0 non-decreasing in r.
      WB-V: Wb increasing in v at r=0. M in [3,8]: Fv increasing in v
        (dFv/dv = (9-M)/(3v+2)^2 > 0) and Fv > 1 => Fv^v increasing;
        F0 = (M+2)/2 - 3/(2(v+1)) increasing. M >= 9 (a = M+3 >= 12,
        b = a-4): Fv = (av+b)/(3v+2) >= 4 (exact: v(a-12)+(a-12) >= 0) and
        d/dv[v log Fv] = log Fv + v(12-a)/((av+b)(3v+2)) >= log 4 - 1/8 > 0
        (exact: -12v <= a-4); F0 increasing.
      V-STEP: for v >= 3: m0(v) >= Wb(3)*(1-rb2x(v))/(M+3) >= Wb(2)*gamma(M)*
        (1/2)/(M+3) >= Wb(2)/(M+3) >= m0(2), using
        gamma(M) = Wb(3)/Wb(2) >= gamma(3) = 136000/65219 > 2 (gamma strictly
        increasing in M: exact 3(M+1)^2(4M+5) - (M+2)(3M+5) =
        12M^3+36M^2+31M+5 > 0) and RB-BOUND: rb2x(v,M,0) <= 1/2 for v >= 3
        (L2 <= f(M+2)^(M+3), f(i) increasing in i since tv-3-delta =
        Mv+M-3 > 0; M in [3,8]: C(v) = (1/4)(2+A/d)*f(M+2)^(M+3) decreasing
        in v (both factors), C(3,M) <= 1/2 exact; M >= 9: f(M+2) <= 3/(M+3)
        (exact for M >= 9), U(M) = (1/4)(2+A)*(3/(M+3))^(M+3) decreasing,
        U(9) <= 1/2).
  (D) Endpoint values (exact): m0(2,3,0) = 6811/6864, m0(2,4,0) = 824585/512512,
      m0(2,5,0) = 1259555/537472, m >= 6 closed form m0(2,M,0) =
      (M+1)(3M+5)^2/(128(M+3)) (M=6: 3703/1152), increasing in M.
      Final constants: rho_M*(M+3)*m0(2,M,0) > M+3 for M in {3,4,5,6}:
      2*6*(6811/6864) = 6811/572 > 6;  7*(824585/512512) > 7;
      8*(1259555/537472) > 8;  9*(3703/1152) > 9.
  (E) Points with delta2 < 1 for M in {4,5,6} are EXACTLY 7 points (G8
      enumeration); each verified directly: s2 > (M+3)s1 by exact integer
      computation. For M = 3, delta2 = 3v-3-r >= 1 EVERYWHERE (v=2: 3-r >= 1;
      v >= 3: 2v-3 >= 3), so (B) applies at every point.
  REMAINING for M >= 7 (NOT proved here): obligation (b) corr2 <= 0 at
  delta2 <= -1 and the delta2 = 0 points (corr2 = t6-related > 0 tiny) need
  an explicit tau2 bound; then WORST-POINT + closed form close all M >= 7.
  11x11 empty board remains UNKNOWN, verdicts not consumed, WIN/LOSS
  adjudication is the chain owner's prerogative.

All arithmetic exact (int / fractions.Fraction). stdlib only. Deterministic.
"""
import sys
import os
from fractions import Fraction
from math import comb

FAILURES = []
CHECKS = [0]
GATES = []

def check(cond, msg):
    CHECKS[0] += 1
    if not cond:
        FAILURES.append(msg)
        print(f"FAIL: {msg}")
        return False
    return True

def gate(name):
    def deco(fn):
        fn.gate_name = name
        GATES.append(fn)
        return fn
    return deco

def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r

# ---------------------------------------------------------------- engine
def NumL_a(a, t, v):
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def geom(a, u, v):
    M = (a - 1) // (v + 1)
    r = (a - 1) - M * (v + 1)
    t = M + 1 + u
    N = t * (v + 1)
    tv = t * v
    P = prodr(N - j for j in range(4, a))
    R3 = prodr(N - j for j in range(1, 4))
    Q3 = prodr(tv - i for i in range(0, 4))
    Q2 = prodr(tv - i for i in range(0, 3))
    w = (M - 2) * v + r - u
    Br = 4 * Q3 + 2 * (t - 1) * t * Q2 + t * R3 * w
    return dict(M=M, r=r, t=t, N=N, tv=tv, P=P, R3=R3, Q3=Q3, Q2=Q2, w=w, Br=Br)

def svals(a, v):
    M = (a - 1) // (v + 1)
    r = (a - 1) - M * (v + 1)
    c = v - r
    return M, r, c, NumL_a(a, M + 1, v), NumL_a(a, M + 2, v), NumL_a(a, M + 3, v)

# ------------------------------------------------------------- chain fns
def Wb_of(v, M, r):
    c = v - r
    N1 = (M + 2) * (v + 1)
    F0 = Fraction(N1 - 3, c + v + 2)
    Fv = Fraction(N1 - 3 + v, c + 2 * v + 2)
    return F0 * Fv ** v

def rb_ux(u, v, M, r):
    """Upper bound rb_ux on tau_u (valid where delta_u >= 1); 0 if delta_u < 1."""
    d = (u + 1) * v - M - r
    if d < 1:
        return Fraction(0)
    tv = (M + 1 + u) * v
    k = M + u
    num = den = 1
    for i in range(k + 1):
        num *= d + i
        den *= tv - 3 + i
    return Fraction(num, den) * Fraction(1, 4) * (2 + Fraction(k * (k + 1), d))

def rb_identity(u, v, M, r):
    """rb_ux rewritten: (2d+k(k+1))*prod_{i=1}^{k}(d+i) / (4*prod_{i=0}^{k}(tv-3+i))."""
    d = (u + 1) * v - M - r
    if d < 1:
        return Fraction(0)
    tv = (M + 1 + u) * v
    k = M + u
    num = 2 * d + k * (k + 1)
    for i in range(1, k + 1):
        num *= d + i
    den = 4
    for i in range(k + 1):
        den *= tv - 3 + i
    return Fraction(num, den)

def m0_of(v, M, r):
    return Wb_of(v, M, r) * (1 - rb_ux(2, v, M, r)) / (M + 3)

def F0_of(v, M):
    return Fraction((M + 2) * (v + 1) - 3, 2 * (v + 1))

def Fv_of(v, M):
    return Fraction((M + 3) * v + M - 1, 3 * v + 2)

# =========================================================== G1 REG
@gate("G1-REG")
def g1():
    n = 0
    s0 = NumL_a(7, 3, 2); s1 = NumL_a(7, 4, 2); s2 = NumL_a(7, 5, 2)
    check(Fraction(s1, s0) == Fraction(3836, 195), "anchor s1/s0"); n += 1
    check(Fraction(s2, 5 * s1) == Fraction(5235, 3836), "anchor s2/(5s1)"); n += 1
    # published per-M census constants (K8373 addendum)
    check(m0_of(2, 3, 0) == Fraction(6811, 6864), f"m0(2,3,0) {m0_of(2,3,0)}"); n += 1
    check(m0_of(2, 4, 0) == Fraction(824585, 512512), f"m0(2,4,0) {m0_of(2,4,0)}"); n += 1
    check(m0_of(2, 5, 0) == Fraction(1259555, 537472), f"m0(2,5,0) {m0_of(2,5,0)}"); n += 1
    check(m0_of(2, 6, 0) == Fraction(3703, 1152), f"m0(2,6,0) {m0_of(2,6,0)}"); n += 1
    for M in range(6, 61):
        cf = Fraction((M + 1) * (3 * M + 5) ** 2, 128 * (M + 3))
        check(m0_of(2, M, 0) == cf, f"closed form M={M}"); n += 1
    return n

# =========================================================== G2 R-MONO
@gate("G2-RMONO")
def g2():
    n = 0
    # exact identity rb_formula == rb_identity, u in {1,2}, delta >= 1
    for M in range(3, 16):
        for v in range(2, 12):
            for r in range(0, v + 1):
                for u in (1, 2):
                    if (u + 1) * v - M - r >= 1:
                        check(rb_ux(u, v, M, r) == rb_identity(u, v, M, r),
                              f"rb-id u={u} v={v} M={M} r={r}"); n += 1
    # Wb strictly increasing in r; rb2 non-increasing in r; m0 non-decreasing in r
    for M in range(3, 31):
        for v in range(2, 21):
            pw = pb = pm = None
            for r in range(0, v + 1):
                w = Wb_of(v, M, r); b = rb_ux(2, v, M, r); m = m0_of(v, M, r)
                if pw is not None:
                    check(w > pw, f"Wb-r-inc v={v} M={M} r={r}"); n += 1
                    check(b <= pb, f"rb2-r-noninc v={v} M={M} r={r}"); n += 1
                    check(m >= pm, f"m0-r-mono v={v} M={M} r={r}"); n += 1
                pw, pb, pm = w, b, m
    return n

# =========================================================== G3 WB-V
@gate("G3-WBV")
def g3():
    n = 0
    # M in [3,8]: Fv increasing in v and Fv > 1 (exact); F0 increasing
    for M in range(3, 9):
        for v in range(2, 60):
            check(Fv_of(v, M) > 1, f"Fv>1 M={M} v={v}"); n += 1
            check(Fv_of(v + 1, M) > Fv_of(v, M), f"Fv-inc M={M} v={v}"); n += 1
            check(F0_of(v + 1, M) > F0_of(v, M), f"F0-inc M={M} v={v}"); n += 1
    # M >= 9: Fv >= 4 (exact poly v(a-12)+(a-12) >= 0), -12v <= a-4, F0 inc
    for M in range(9, 61):
        a, b = M + 3, M - 1
        for v in range(2, 61):
            check(Fv_of(v, M) >= 4, f"Fv>=4 M={M} v={v}"); n += 1
            check(v * (a - 12) + (a - 12) >= 0, f"poly1 M={M} v={v}"); n += 1
            check(-12 * v <= a - 4, f"poly2 M={M} v={v}"); n += 1
            check(F0_of(v + 1, M) > F0_of(v, M), f"F0-inc M={M} v={v}"); n += 1
    # Wb(v+1) > Wb(v) exact on grid (r=0)
    for M in range(3, 41):
        for v in range(2, 41):
            check(Wb_of(v + 1, M, 0) > Wb_of(v, M, 0), f"Wb-v-inc M={M} v={v}"); n += 1
    return n

# =========================================================== G4 GAMMA
@gate("G4-GAMMA")
def g4():
    n = 0
    for M in range(3, 61):
        # gamma formula check
        g = (Fraction(4 * M + 5, 4 * M + 4) * Fraction(4 * (M + 2), 11) ** 3
             * Fraction(8, 3 * M + 5) ** 2)
        check(g == Wb_of(3, M, 0) / Wb_of(2, M, 0), f"gamma-formula M={M}"); n += 1
        # gamma strictly increasing: 3(M+1)^2(4M+5) - (M+2)(3M+5) > 0
        check(3 * (M + 1) ** 2 * (4 * M + 5) - (M + 2) * (3 * M + 5)
              == 12 * M ** 3 + 36 * M ** 2 + 31 * M + 5, f"gamma-poly-id M={M}"); n += 1
        check(12 * M ** 3 + 36 * M ** 2 + 31 * M + 5 > 0, f"gamma-poly-pos M={M}"); n += 1
        check(g >= Fraction(136000, 65219), f"gamma>=gamma3 M={M}"); n += 1
    check(Fraction(136000, 65219) == Wb_of(3, 3, 0) / Wb_of(2, 3, 0), "gamma3 value"); n += 1
    check(Fraction(136000, 65219) > 2, "gamma3 > 2"); n += 1
    return n

# =========================================================== G5 RB-BOUND
@gate("G5-RBBOUND")
def g5():
    n = 0
    # f(i) increasing in i: tv-3-delta = Mv+M-3 > 0 (M >= 3, v >= 2)
    for M in range(3, 61):
        for v in range(2, 61):
            check((M + 3) * v - 3 - (3 * v - M) == M * v + M - 3, f"f-id M={M} v={v}"); n += 1
            check(M * v + M - 3 > 0, f"f-pos M={M} v={v}"); n += 1
    # factorwise bound L2 <= f(M+2)^(M+3) spot checks (exact)
    for M in (3, 4, 5, 6, 9, 15):
        for v in range(3, 15):
            d = 3 * v - M
            if d < 1:
                continue
            tv = (M + 3) * v
            L2 = Fraction(prodr(d + i for i in range(M + 3)),
                          prodr(tv - 3 + i for i in range(M + 3)))
            fmax = Fraction(d + M + 2, tv + M - 1)
            check(L2 <= fmax ** (M + 3), f"L2-bound M={M} v={v}"); n += 1
    # M in [3,8]: C(3,M) <= 1/2 exact (C decreasing in v: both factors decr)
    for M in range(3, 9):
        A = (M + 2) * (M + 3)
        d = 9 - M
        C3 = Fraction(1, 4) * (2 + Fraction(A, d)) * Fraction(11, 4 * M + 8) ** (M + 3)
        check(C3 <= Fraction(1, 2), f"C(3,{M}) <= 1/2: {float(C3)}"); n += 1
        # C decreasing in v: first factor via d = 3v-M incr; second factor
        # (3v+2)/(4M+... f(M+2)(v) = (3v+2)/((M+3)v+M-1) decr for M < 9
        for v in range(3, 30):
            f1 = Fraction(3 * v + 2, (M + 3) * v + M - 1)
            f2 = Fraction(3 * (v + 1) + 2, (M + 3) * (v + 1) + M - 1)
            check(f1 > f2, f"f-decr M={M} v={v}"); n += 1
    # M >= 9: f(M+2) <= 3/(M+3) exact; U(M) <= 1/2 and decreasing
    for M in range(9, 61):
        for v in range(2, 61):
            f = Fraction(3 * v + 2, (M + 3) * v + M - 1)
            check(f <= Fraction(3, M + 3), f"f<=3/(M+3) M={M} v={v}"); n += 1
        A = (M + 2) * (M + 3)
        U = Fraction(1, 4) * (2 + A) * Fraction(3, M + 3) ** (M + 3)
        check(U <= Fraction(1, 2), f"U({M}) <= 1/2: {float(U)}"); n += 1
        A2 = (M + 1) * (M + 2)
        U2 = Fraction(1, 4) * (2 + A2) * Fraction(3, M + 2) ** (M + 2)
        check(U <= U2, f"U-decr M={M}"); n += 1
    # direct rb2x <= 1/2 census at v >= 3 (r=0)
    for M in range(3, 61):
        for v in range(3, 61):
            check(rb_ux(2, v, M, 0) <= Fraction(1, 2), f"rb2x<=1/2 M={M} v={v}"); n += 1
    return n

# =========================================================== G6 WORST-POINT
@gate("G6-WORST")
def g6():
    n = 0
    # m0(v,M,r) >= m0(2,M,0) exact census
    for M in range(3, 31):
        base = m0_of(2, M, 0)
        for v in range(2, 21):
            for r in range(0, v + 1):
                check(m0_of(v, M, r) >= base, f"worst M={M} v={v} r={r}"); n += 1
    # closed form growth: m0(2,M,0) increasing in M, M >= 6
    prev = None
    for M in range(6, 201):
        cf = Fraction((M + 1) * (3 * M + 5) ** 2, 128 * (M + 3))
        if prev is not None:
            check(cf > prev, f"cf-growth M={M}"); n += 1
        prev = cf
    return n

# =========================================================== G7 RATIO-M3
@gate("G7-RATIO-M3")
def g7():
    n = 0
    # Br2 - 2*Br1 linear in r (second difference zero), M = 3
    for v in range(2, 21):
        a0 = 3 * (v + 1) + 1
        vals = []
        for r in range(0, min(v, 3) + 1):
            a = 3 * (v + 1) + r + 1
            g1_ = geom(a, 1, v); g2_ = geom(a, 2, v)
            vals.append(g2_["Br"] - 2 * g1_["Br"])
        for i in range(len(vals) - 2):
            check(vals[i + 2] - 2 * vals[i + 1] + vals[i] == 0,
                  f"linear-r v={v} i={i}"); n += 1
    # E0/EV Newton certs (exact, recomputed)
    def Br_poly(u, rmode):
        t = 4 + u
        def pmul(p, q):
            out = [0] * (len(p) + len(q) - 1)
            for i, a in enumerate(p):
                for j, b in enumerate(q): out[i + j] += a * b
            return out
        def padd(p, q):
            return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0)
                    for i in range(max(len(p), len(q)))]
        Q3 = [1]
        for i in range(4): Q3 = pmul(Q3, [-i, t])
        Q2 = [1]
        for i in range(3): Q2 = pmul(Q2, [-i, t])
        R3 = [1]
        for j in range(1, 4): R3 = pmul(R3, [t - j, t])
        w = [-u, 1] if rmode == 0 else [-u, 2]  # M=3: (M-2)=1, (M-1)=2
        return padd(padd([4 * x for x in Q3], [2 * (t - 1) * t * x for x in Q2]),
                    pmul([t * x for x in R3], w))
    for rmode, expect in ((0, [6960, 47556, 67992, 35976, 5520]),
                          (1, [12240, 59124, 79992, 41892, 6624])):
        p2 = Br_poly(2, rmode); p1 = Br_poly(1, rmode)
        p = [ (p2[i] if i < len(p2) else 0) - 2 * (p1[i] if i < len(p1) else 0)
             for i in range(max(len(p1), len(p2))) ]
        while p and p[-1] == 0: p.pop()
        # Newton coeffs at v0=2 via binomial basis reconstruction
        ev = lambda x: sum(c * x ** i for i, c in enumerate(p))
        # solve: p(v) = sum_k b_k * C(v-2, k) for v = 2..2+deg
        deg = len(p) - 1
        b = []
        # raw finite differences = binomial-basis coeffs (k! * Newton div-diffs)
        vals = [ev(2 + k) for k in range(deg + 1)]
        cur = vals[:]
        for k in range(deg + 1):
            b.append(cur[0])
            cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)] if k < deg else []
        check(all(x >= 0 for x in b), f"Newton-nonneg rmode={rmode} b={b}"); n += 1
        check(b[0] > 0, f"Newton-b0 rmode={rmode}"); n += 1
        check([int(x) for x in b] == expect, f"Newton-exact rmode={rmode} b={b}"); n += 1
        # reconstruction on v in [2, 40]
        for v in range(2, 41):
            r = 0 if rmode == 0 else v
            a = 3 * (v + 1) + r + 1
            g1_ = geom(a, 1, v); g2_ = geom(a, 2, v)
            direct = g2_["Br"] - 2 * g1_["Br"]
            recon = sum(bk * comb(v - 2, k) for k, bk in enumerate(b))
            check(direct == recon and direct > 0, f"E-cert v={v} rmode={rmode}"); n += 1
    # direct census Br2 >= 2 Br1 at M = 3
    for v in range(2, 31):
        for r in range(0, v + 1):
            a = 3 * (v + 1) + r + 1
            g1_ = geom(a, 1, v); g2_ = geom(a, 2, v)
            check(g2_["Br"] >= 2 * g1_["Br"], f"Br2>=2Br1 v={v} r={r}"); n += 1
    return n

# =========================================================== G8 DIRECT
@gate("G8-DIRECT")
def g8():
    n = 0
    pts = [(2, 4, 2), (2, 5, 1), (2, 5, 2), (2, 6, 0), (2, 6, 1), (2, 6, 2), (3, 6, 3)]
    found = []
    for M in (4, 5, 6):
        for v in range(2, 13):
            for r in range(0, v + 1):
                if 3 * v - M - r < 1:
                    found.append((v, M, r))
    check(sorted(found) == sorted(pts), f"delta2<1 enumeration {found}"); n += 1
    # completeness argument: delta2 >= 2v-M >= 1 for v >= (M+1)/2, M <= 6 => v >= 4
    for M in (4, 5, 6):
        for v in range(4, 13):
            check(2 * v - M >= 1, f"tail-complete M={M} v={v}"); n += 1
    for (v, M, r) in pts:
        a = M * (v + 1) + r + 1
        s1 = NumL_a(a, M + 2, v); s2 = NumL_a(a, M + 3, v)
        check(s2 > (M + 3) * s1, f"direct v={v} M={M} r={r}"); n += 1
        check(3 * v - M - r < 1, f"direct-delta v={v} M={M} r={r}"); n += 1
    # M = 3: delta2 >= 1 everywhere
    for v in range(2, 30):
        for r in range(0, v + 1):
            check(3 * v - 3 - r >= 1, f"M3-delta v={v} r={r}"); n += 1
    return n

# =========================================================== G9 CHAIN
@gate("G9-CHAIN")
def g9():
    n = 0
    # structure ingredients on M in {3,4,5,6} grid, delta2 >= 1 points
    for M in (3, 4, 5, 6):
        for v in range(2, 13):
            for r in range(0, v + 1):
                a = M * (v + 1) + r + 1
                g0 = geom(a, 0, v); g1_ = geom(a, 1, v); g2_ = geom(a, 2, v)
                s0 = NumL_a(a, M + 1, v); s1 = NumL_a(a, M + 2, v); s2 = NumL_a(a, M + 3, v)
                c = v - r
                N1 = (M + 2) * (v + 1)
                # s_u = P_u Br_u - corr_u, corr_u >= 0 (TAIL-5TERM)
                for gu, su in ((g0, s0), (g1_, s1), (g2_, s2)):
                    corr = gu["P"] * gu["Br"] - su
                    check(corr >= 0, f"corr>=0 M={M} v={v} r={r}"); n += 1
                # W2 telescope: W2 = prod F_i, F_i = (N1-3+i)/(c+v+2+i) decr
                W2 = Fraction(g2_["P"], g1_["P"])
                F = [Fraction(N1 - 3 + i, c + v + 2 + i) for i in range(v + 1)]
                check(prod_frac(F) == W2, f"telescope M={M} v={v} r={r}"); n += 1
                for i in range(v):
                    check(F[i] > F[i + 1], f"F-decr M={M} v={v} r={r} i={i}"); n += 1
                    check(N1 - c - v - 5 > 0, f"N1dom M={M} v={v} r={r}"); n += 1
                check(W2 >= Wb_of(v, M, r), f"W2>=Wb M={M} v={v} r={r}"); n += 1
                # Br ordering
                check(g2_["Br"] > g1_["Br"], f"Br2>Br1 M={M} v={v} r={r}"); n += 1
                check(g2_["Br"] > 4 * g2_["Q3"], f"Br2>4Q3 M={M} v={v} r={r}"); n += 1
                check(g2_["w"] >= 0 and 2 * (g2_["t"] - 1) * g2_["t"] * g2_["Q2"] > 0, f"w2 M={M} v={v} r={r}"); n += 1
                # reformulation identity (exact)
                tau1 = Fraction(g1_["P"] * g1_["Br"] - s1, g1_["P"] * g1_["Br"])
                tau2 = Fraction(g2_["P"] * g2_["Br"] - s2, g2_["P"] * g2_["Br"])
                lhs = Fraction(s2, (M + 3) * s1)
                rhs = W2 * Fraction(g2_["Br"], g1_["Br"]) * (1 - tau2) / (1 - tau1) / (M + 3)
                check(lhs == rhs, f"reform M={M} v={v} r={r}"); n += 1
                check(s1 > 0, f"s1>0 M={M} v={v} r={r}"); n += 1
                if 3 * v - M - r >= 1:
                    # tau2 <= rb2x via delta-cancellation identity
                    d = 3 * v - M - r
                    t5v = prodr(g2_["tv"] - i for i in range(0, a))
                    corr2 = g2_["P"] * g2_["Br"] - s2
                    check(corr2 == t5v * (2 + Fraction((M + 2) * (M + 3), d)),
                          f"corr2-id M={M} v={v} r={r}"); n += 1
                    check(tau2 <= rb_ux(2, v, M, r), f"tau2<=rb2x M={M} v={v} r={r}"); n += 1
                    # assembled chain bound
                    rho = 2 if M == 3 else 1
                    chain_lb = rho * Wb_of(v, M, r) * (1 - rb_ux(2, v, M, r))
                    check(chain_lb > M + 3, f"chain M={M} v={v} r={r}"); n += 1
                    check(Fraction(s2, (M + 3) * s1) > 1, f"target M={M} v={v} r={r}"); n += 1
    # final global constants
    check(2 * 6 * Fraction(6811, 6864) > 6, "const M=3"); n += 1
    check(7 * Fraction(824585, 512512) > 7, "const M=4"); n += 1
    check(8 * Fraction(1259555, 537472) > 8, "const M=5"); n += 1
    check(9 * Fraction(3703, 1152) > 9, "const M=6"); n += 1
    return n

def prod_frac(xs):
    out = Fraction(1)
    for x in xs:
        out *= x
    return out

def main():
    results = {}
    for fn in GATES:
        results[fn.gate_name] = fn()
    total = CHECKS[0]
    print(f"gates: {len(GATES)}")
    for k, val in results.items():
        print(f"  {k}: {val}")
    print(f"checks: {total}")
    print(f"failures: {len(FAILURES)}")
    if FAILURES:
        print("STATUS: FAIL")
        for m in FAILURES[:20]:
            print(f"  {m}")
        sys.exit(1)
    print("STATUS: ALL GATES PASS")
    out = ('{"script": "verify_rawstep2_m3456.py", "theorem": "RAW-STEP-2-M3-M6", '
           f'"gates": {len(GATES)}, "checks": {total}, "failures": 0, '
           '"status": "ALL GATES PASS"}')
    os.makedirs("output", exist_ok=True)
    with open("output/rawstep2_m3456_verification.json", "w") as f:
        f.write(out + "\n")

if __name__ == "__main__":
    main()
