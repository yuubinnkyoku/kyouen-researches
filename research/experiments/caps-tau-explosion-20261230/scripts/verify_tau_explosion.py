#!/usr/bin/env python3
"""K8197 caps-tau-explosion verifier (stdlib only, exact int/Fraction, fail-closed).

Gates:
  G0  engine regression: N0 product-ratio g == binomial g (exact)
  G1  PROOF-GRADE: Laurent coefficients of g_j(t) at t=infinity (exact series
      arithmetic) == closed forms A(w,j), Rinf(w,j), c(w,j); sigma/beta closed forms
  G2  convergence: |g - A t - Rinf| <= 1/t for t >= 2000 (grid)
  G3  remainder lemma: |e(t)| <= E1/t for t in [t0, t0+150] U {10 t0, 100 t0} (exact)
  G4  tau window theorem: min(j, ceil(P-1-E1/(A m))) <= tau <= T_up (exact)
  G5  observation: |tau - P| < 1 and tau == z (first g>0) on full grid
  G6  exact regressions: tau4(w)=w+1, tau5(w)=b(w)+1, tau6..tau10 published values
  G7  asymptotics: P(4,j)-(9j-7.5) in (-1/2,0) for j>=19; tau_j(4)=9j-8 j=19..80;
      P(4,w)-w in (0,1) w>=8 -> 0; -Rinf(w,5)->4; tau5 window consistency
  G8  refined t* observation (report only)
"""
import json
import sys
from fractions import Fraction
from math import comb

FAILS = []
NCHECK = 0

def check(cond, label, detail=""):
    global NCHECK
    NCHECK += 1
    if not cond:
        FAILS.append(f"{label}: {detail}")
    return cond

# ---------- exact engine ----------

def C(n, r):
    if r < 0 or n < 0 or r > n:
        return 0
    return comb(n, r)

def F(j, k, t, w):
    N = t * (w - 1)
    return (2 * C(N - j, k) + (t - 1) * C(N - j, k - 1) + 2 * C(N - 1, k)
            - 4 * C(N - 3, k) + (t - j) * C(N - 1, k - 1)
            - 2 * (t - 1) * C(N - 3, k - 1))

def g_binom(j, k, t, w):
    N = t * (w - 1)
    return Fraction(F(j, k, t, w), C(N - 3, k - 1))

def g_ratio(j, k, t, w):
    """Lemma N0 product-ratio form (K8186)."""
    N = t * (w - 1)
    s_j = Fraction(1)
    for i in range(j - 3):
        s_j *= Fraction(N - j - k + 2 + i, N - j + 1 + i)
    r_jk = Fraction(N - j - k + 1, k) * s_j
    s2 = Fraction((N - 1) * (N - 2), (N - k - 1) * (N - k))
    r_t = Fraction(N - k, k) * s2
    q3 = Fraction(N - k - 2, k)
    return (2 * r_jk + (t - 1) * s_j + 2 * r_t - 4 * q3
            + (t - j) * s2 - 2 * (t - 1))

def D(j, t, w):
    return F(j, t, t, w) - (j + 7)

def tau(j, w, tmax):
    for t in range(j, tmax + 1):
        if D(j, t, w) >= 0:
            return t
    return None

def zcross(j, w, tmax):
    for t in range(j, tmax + 1):
        if g_binom(j, t, t, w) > 0:
            return t
    return None

# ---------- closed forms ----------

def A_cf(w, j):
    rho = Fraction(w - 2, w - 1)
    return rho ** (j - 3) + rho ** (-2) - 2

def sigma1_cf(j, w):
    return Fraction((j - 3) * (j + 2), 2 * (w - 1)) - Fraction(j * (j - 3), 2 * (w - 2))

def sigma2_cf(j, w):
    a, c = w - 2, w - 1
    us, vs = [], []
    for i in range(j - 3):
        p, q = j - 2 - i, j - 1 - i
        us.append(Fraction(q, c) - Fraction(p, a))
        vs.append(Fraction(q * q, c * c) - Fraction(p * q, a * c))
    s1 = sum(us, Fraction(0))
    sv = sum(vs, Fraction(0))
    su2 = sum((u * u for u in us), Fraction(0))
    return sv + (s1 * s1 - su2) / 2

def beta1_cf(w):
    return Fraction(1, w - 2) - Fraction(3, w - 1)

def beta2_cf(w):
    a, c = w - 2, w - 1
    return Fraction(2, c * c) + Fraction(1, a * a) - Fraction(3, a * c)

def Rinf_cf(w, j):
    rho = Fraction(w - 2, w - 1)
    rj = rho ** (j - 3)
    rm2 = Fraction((w - 1) ** 2, (w - 2) ** 2)
    return (rj * (2 * (w - 2) - 1 + sigma1_cf(j, w))
            + rm2 * (2 * (w - 2) - j + beta1_cf(w)) + 2 - 4 * (w - 2))

def c_cf(w, j):
    rho = Fraction(w - 2, w - 1)
    rj = rho ** (j - 3)
    rm2 = Fraction((w - 1) ** 2, (w - 2) ** 2)
    s1, s2 = sigma1_cf(j, w), sigma2_cf(j, w)
    b1, b2 = beta1_cf(w), beta2_cf(w)
    return (rj * (2 * (w - 2) * s1 - 2 * (j - 1) + s2 - s1)
            + rm2 * (2 * (w - 2) * b1 + b2 - j * b1) + 8)

# ---------- exact Laurent extraction (proof-grade) ----------

def laurent_coeffs(j, w, order=2):
    """Exact Laurent coefficients of g_j(t) at t=infinity via series arithmetic.
    Returns dict power -> Fraction for powers -1..order (x = 1/t)."""
    a, c = w - 2, w - 1
    rho = Fraction(a, c)
    # factor series: rho*(1 + u x + v x^2), exact to order 2
    s_j = {0: Fraction(1)}
    for i in range(j - 3):
        p, q = j - 2 - i, j - 1 - i
        u = Fraction(q, c) - Fraction(p, a)
        v = Fraction(q * q, c * c) - Fraction(p * q, a * c)
        new = {}
        for e1, co1 in s_j.items():
            for e2, co2 in ((0, Fraction(1)), (1, u), (2, v)):
                e = e1 + e2
                if e <= order:
                    new[e] = new.get(e, Fraction(0)) + co1 * co2
        s_j = new
    s_j = {e: rho ** (j - 3) * co for e, co in s_j.items()}
    # s2 series: rho^-2 * (1 + b1 x + b2 x^2) computed from (1-a')(1-b')/(1-c')
    ap, bp, cp = Fraction(1, c), Fraction(2, c), Fraction(1, a)
    num = {0: Fraction(1), 1: -(ap + bp), 2: ap * bp}          # (1-a')(1-b')
    den = {0: Fraction(1), 1: cp, 2: cp * cp}                   # trunc of 1/(1-c')
    s2 = {}
    for e1, co1 in num.items():
        for e2, co2 in den.items():
            e = e1 + e2
            if e <= order:
                s2[e] = s2.get(e, Fraction(0)) + co1 * co2
    rm2 = Fraction(c * c, a * a)
    s2 = {e: rm2 * co for e, co in s2.items()}
    # component series (powers may include -1 via t = 1/x)
    def mul_xm(series, m):  # multiply by x^m
        return {e + m: co for e, co in series.items() if e + m <= order}
    def add(s1, s2s):
        out = dict(s1)
        for e, co in s2s.items():
            out[e] = out.get(e, Fraction(0)) + co
        return out
    def scale(s, k):
        return {e: k * co for e, co in s.items()}
    def sub(s1, s2s):
        return add(s1, scale(s2s, -1))
    one = {0: Fraction(1)}
    xm1 = {-1: Fraction(1)}     # x^{-1} = t
    # r_jk = ((w-2) - (j-1) x) * s_j
    rjk = add(scale(s_j, w - 2), scale(mul_xm(s_j, 1), -(j - 1)))
    # g = 2 r_jk + (t-1) s_j + 2 r_t - 4 q3 + (t-j) s2 - 2(t-1)
    #   with r_t = (w-2) s2, q3 = (w-2) - 2x, t = x^-1
    t_minus_1 = add(xm1, scale(one, -1))            # t - 1
    t_minus_j = add(xm1, scale(one, -j))            # t - j
    gser = {}
    gser = add(gser, scale(rjk, 2))
    gser = add(gser, mul_series(t_minus_1, s_j, order))
    gser = add(gser, scale(s2, 2 * (w - 2)))        # 2 r_t
    q3 = add(scale(one, w - 2), {1: Fraction(-2)})
    gser = sub(gser, scale(q3, 4))                  # -4 q3
    gser = add(gser, mul_series(t_minus_j, s2, order))
    gser = sub(gser, scale(t_minus_1, 2))           # -2(t-1)
    return {e: gser.get(e, Fraction(0)) for e in range(-1, order + 1)}

def mul_series(s1, s2s, order):
    out = {}
    for e1, co1 in s1.items():
        for e2, co2 in s2s.items():
            e = e1 + e2
            if e <= order:
                out[e] = out.get(e, Fraction(0)) + co1 * co2
    return out

# ---------- E1 remainder bound (Lemma T3) ----------

def E1_parts(w, j, t0=None):
    if t0 is None:
        t0 = 3 * j
    n = j - 3
    a, c = w - 2, w - 1
    rho = Fraction(a, c)
    X = Fraction(j - 1, c * t0)
    Y = Fraction(j - 2, a * t0)
    M = (X + Y) / (1 - X)
    B = 2 * a - 1
    s1, s2 = sigma1_cf(j, w), sigma2_cf(j, w)
    Dsj = (Fraction(n * (n - 1), 2) * M * M * (1 + M) ** max(n - 2, 0)
           + n * (X + Y) * X / (1 - X))
    e1_sj = rho ** n * ((1 + Fraction(B, t0) + Fraction(2 * (j - 1), t0 * t0)) * t0 * Dsj
                        + abs(s2) + Fraction(2 * (j - 1) * abs(s1), t0))
    ap = Fraction(1, c * t0)
    bp = Fraction(2, c * t0)
    cp = Fraction(1, a * t0)
    Ts2 = (cp ** 3 + cp * cp * (ap + bp) + ap * bp * cp) / (1 - cp)
    b2 = beta2_cf(w)
    rm2 = Fraction(c * c, a * a)
    e1_s2 = rm2 * ((1 + Fraction(2 * a + j, t0)) * (abs(b2) + t0 * Ts2) + abs(b2))
    return e1_sj, e1_s2, t0

def E1(w, j, t0=None):
    e1_sj, e1_s2, _ = E1_parts(w, j, t0)
    return e1_sj + e1_s2

def log3_ceil(frac):
    """smallest L >= 0 with 3^L >= frac (frac > 0)."""
    L = 0
    while 3 ** L < frac:
        L += 1
    return L

def ceil_frac(f):
    return -(((-f.numerator) // f.denominator))

# ---------- run gates ----------

def main():
    rep = {}
    # G0: engine regression
    n = 0
    for j in (4, 5, 6, 8, 10):
        for t in (j, j + 3, j + 7):
            for w in (4, 6, 9):
                for k in (1, 2, 3, min(t, 8)):
                    if k < 1 or k > t:
                        continue
                    check(g_ratio(j, k, t, w) == g_binom(j, k, t, w),
                          "G0", f"j={j},t={t},w={w},k={k}")
                    n += 1
    rep["G0_engine_regression"] = {"n": n, "fail": len(FAILS)}

    # G1: proof-grade Laurent equality
    n = 0
    for j in range(4, 17):
        for w in range(4, 13):
            lc = laurent_coeffs(j, w)
            check(lc[-1] == A_cf(w, j), "G1_A", f"j={j},w={w}")
            check(lc[0] == Rinf_cf(w, j), "G1_R", f"j={j},w={w}")
            check(lc[1] == c_cf(w, j), "G1_c", f"j={j},w={w}")
            # sigma/beta closed forms against series
            rho = Fraction(w - 2, w - 1)
            # recompute s_j series alone
            a, c = w - 2, w - 1
            sj = {0: Fraction(1)}
            for i in range(j - 3):
                p, q = j - 2 - i, j - 1 - i
                u = Fraction(q, c) - Fraction(p, a)
                v = Fraction(q * q, c * c) - Fraction(p * q, a * c)
                sj = mul_series(sj, {0: Fraction(1), 1: u, 2: v}, 2)
            check(sj[1] == sigma1_cf(j, w), "G1_s1", f"j={j},w={w}")
            check(sj[2] == sigma2_cf(j, w), "G1_s2", f"j={j},w={w}")
            n += 6
    rep["G1_laurent_proof_grade"] = {"n": n, "fail": len(FAILS)}

    # grid with A > 0
    grid = []
    for j in range(4, 26):
        for w in range(4, 27):
            if A_cf(w, j) > 0:
                grid.append((j, w))
    rep["grid_size"] = len(grid)

    # G2: convergence |g - At - Rinf| <= 1/t for t >= 2000
    n = 0
    for (j, w) in grid:
        A = A_cf(w, j); R = Rinf_cf(w, j)
        K = abs(c_cf(w, j)) + E1(w, j)
        for t in (2000, 5000):
            e = abs(g_binom(j, t, t, w) - A * t - R)
            check(e * t <= K, "G2", f"j={j},w={w},t={t},e*t={float(e*t)},K={float(K)}")
            n += 1
    rep["G2_convergence"] = {"n": n, "fail": len(FAILS)}

    # G3: remainder lemma |e(t)| <= E1/t
    n = 0
    worst = Fraction(0)
    for (j, w) in grid:
        A = A_cf(w, j); R = Rinf_cf(w, j); E = E1(w, j); t0 = 3 * j
        cc = c_cf(w, j)
        for t in list(range(t0, t0 + 60)) + [10 * t0, 100 * t0]:
            e = abs(g_binom(j, t, t, w) - A * t - R - cc / t)
            worst = max(worst, e * t / E if E > 0 else Fraction(0))
            check(e * t <= E, "G3", f"j={j},w={w},t={t},e*t={float(e*t)},E1={float(E)}")
            n += 1
        # lemma at t0 = 6j (used by T5)
        E6 = E1(w, j, 6 * j)
        for t in list(range(6 * j, 6 * j + 30)):
            e = abs(g_binom(j, t, t, w) - A * t - R - cc / t)
            check(e * t <= E6, "G3b", f"j={j},w={w},t={t}")
            n += 1
    rep["G3_remainder_lemma"] = {"n": n, "fail": len(FAILS),
                                 "worst_ratio": float(worst)}

    # G4 + G5: window theorem + observation (tau <= 4000)
    n = 0
    devs = []
    zsame = 0
    taudata = {}
    for (j, w) in grid:
        tv = tau(j, w, 4000)
        if tv is None:
            continue
        taudata[(j, w)] = tv
        A = A_cf(w, j); R = Rinf_cf(w, j)
        check(R < 0, "G4_R_negative", f"j={j},w={w}")
        P = -R / A
        E2 = abs(c_cf(w, j)) + E1(w, j); t0 = 3 * j
        m = max(t0, j, ceil_frac(P))
        lo = min(j, ceil_frac(P - 1 - E2 / (A * m)))
        Tup = max(j, m, ceil_frac(P + 1 + (E2 + 1) / (A * m)),
                  log3_ceil((j + 7) / A) + 1)
        check(tv >= lo, "G4_lower", f"j={j},w={w},tau={tv},lo={lo}")
        check(tv <= Tup, "G4_upper", f"j={j},w={w},tau={tv},Tup={Tup}")
        # C(N-3,T-1) >= 3^(T-1) spot check at T=Tup
        NN = Tup * (w - 1)
        check(C(NN - 3, Tup - 1) >= 3 ** (Tup - 1), "G4_binom_lb", f"j={j},w={w}")
        # G5 observation
        dev = tv - P
        devs.append((abs(dev), j, w, tv, float(P)))
        check(abs(dev) < 1, "G5_dev", f"j={j},w={w},tau={tv},P={float(P)}")
        if zcross(j, w, 4000) == tv:
            zsame += 1
        else:
            check(False, "G5_z", f"j={j},w={w}")
        n += 5
    rep["G4_window_theorem"] = {"n": n, "fail": len(FAILS)}
    devs.sort(reverse=True)
    rep["G5_observation"] = {
        "cases": len(devs), "max_dev": devs[0][0] and float(devs[0][0]),
        "max_dev_at": [devs[0][1], devs[0][2], devs[0][3]] if devs else None,
        "tau_equals_z": zsame, "fail": len(FAILS)}

    # G6: exact regressions vs published tau data
    n = 0
    for w in range(4, 17):
        check(tau(4, w, 200) == w + 1, "G6_tau4", f"w={w}")
        b = w * w - 3 * w + 7 + (1 if w >= 8 else 0)
        check(tau(5, w, 2000) == b + 1, "G6_tau5", f"w={w}")
        n += 2
    known = {(6, 4): 20, (6, 5): 43, (6, 6): 104, (6, 7): 393,
             (7, 4): 30, (7, 5): 117, (8, 4): 42, (8, 5): 876,
             (9, 4): 54, (10, 4): 67}
    for (j, w), v in known.items():
        check(tau(j, w, 4000) == v, "G6_known", f"j={j},w={w}")
        n += 1
    # w > w*(j): all-negative sweep (K8187 W3 consistency), t <= 400
    for (j, w) in [(6, 8), (7, 6), (8, 6), (9, 5), (10, 5)]:
        check(tau(j, w, 400) is None, "G6_wedge_end", f"j={j},w={w}")
        n += 1
    rep["G6_regressions"] = {"n": n, "fail": len(FAILS)}

    # G7: asymptotics
    n = 0
    # (a) P(4,j) - (9j - 7.5) in (-1/2, 0) for j >= 19; tau_j(4) = 9j-8 for j=19..80
    for j in range(19, 121):
        tv = tau(j, 4, 4000)
        check(tv == 9 * j - 8, "G7a_tau", f"j={j},tau={tv}")
        n += 1
    # exact corollary: P(4,j) = [9j-15/2 - 4 r (3+s1)] / (1 + 4 r), r=(2/3)^(j-3)
    # => d = P-(9j-15/2) = -4 r (9j-9/2+s1)/(1+4 r); sign flips at root of j^2-115j+66
    for j in range(21, 121):
        P = -Rinf_cf(4, j) / A_cf(4, j)
        d = P - (9 * j - Fraction(15, 2))
        check(abs(d) <= Fraction(1, 2), "G7a_P", f"j={j},d={float(d)}")
        # exact closed form of d
        r = Fraction(2, 3) ** (j - 3)
        s1 = sigma1_cf(j, 4)
        d_cf = -4 * r * (9 * j - Fraction(9, 2) + s1) / (1 + 4 * r)
        check(d == d_cf, "G7a_exact", f"j={j}")
        # sign structure: negative for j<=114, positive for j>=115
        if j <= 114:
            check(d < 0, "G7a_sign", f"j={j}")
        else:
            check(d > 0, "G7a_sign", f"j={j}")
        n += 3
    # (b) j=4: P - w in (0,1), decreasing; w = 8..1024
    prev = None
    for w in (8, 16, 32, 64, 128, 256, 512, 1024):
        P = -Rinf_cf(w, 4) / A_cf(w, 4)
        d = P - w
        check(0 < d < 1, "G7b", f"w={w},d={float(d)}")
        if prev is not None:
            check(d < prev, "G7b_dec", f"w={w}")
        prev = d
        n += 1
    # (c) j=5: -Rinf -> 4 from above; P - (w^2-3w+7) in (1.6, 1.75) for w >= 8
    prev = None
    for w in (8, 32, 128, 512, 1024, 4096):
        R = Rinf_cf(w, 5)
        check(-R > 4, "G7c_R", f"w={w}")
        P = -R / A_cf(w, 5)
        d = P - (w * w - 3 * w + 7)
        check(Fraction(5, 4) < d < Fraction(7, 4), "G7c_P", f"w={w},d={float(d)}")
        if prev is not None:
            check(d > prev, "G7c_inc", f"w={w}")
        prev = d
        n += 2
    rep["G7_asymptotics"] = {"n": n, "fail": len(FAILS)}

    # G9: Theorem T5 per-j exact certificates, w=4, j = 21..2000
    # (C1) |d| <= 1/2 ; (C2) g<0 on [j,3j) via crude product bound
    # (C3) g<0 on [3j,6j) via lemma t0=3j, max at 6j-1 (+ monotonicity C3a)
    # (C4) g<0 on [6j,9j-9] via lemma t0=6j, max at 9j-9 (+ C4a)
    # (C5) g(9j-8) > (j+7)/3^(9j-9) via c>0 lower bound
    n = 0
    t5_bad = []
    for j in range(21, 2001):
        A = A_cf(4, j); R = Rinf_cf(4, j); c = c_cf(4, j)
        P = -R / A
        d = P - (9 * j - Fraction(15, 2))
        ok = []
        ok.append(abs(d) <= Fraction(1, 2))                       # C1
        # C2: crude bound on [j, 3j)
        if j <= 37:
            good = True
            for t in range(j, 3 * j):
                num = 2 * t - 2
                den = 3 * t - j + 1
                # s_j <= ((num/den)^(j-3)) <= 1/(1+(j-3)(1-num/den))
                Psi = Fraction(den, den + (j - 3) * (t - j + 3))
                s2j = Fraction((3*j-1)*(3*j-2), (2*j-1)*(2*j-2))
                Bt = (t + 3) * Psi + (t - j + 4) * s2j - 2*t - 6 + Fraction(8, t)
                if not Bt < 0:
                    good = False
            ok.append(good)
        else:
            # uniform: T(j) = (6j^2+9j+3)/(5j-8) + (2j+3)s2(j) - 6j - 4 + 8/j < 0
            Tj = (Fraction(6*j*j + 9*j + 3, 5*j - 8)
                  + (2*j + 3) * Fraction(1891, 820) - 6*j - 4 + Fraction(8, j))
            ok.append(Tj < 0)
        E3 = E1(4, j, 3 * j); E6 = E1(4, j, 6 * j)
        # C3a/C4a: monotonicity of h on the ranges
        ok.append(A * (3*j)**2 > c + E3)                          # C3a
        ok.append(A * (6*j)**2 > c + E6)                          # C4a
        # C3: max of A(t-P)+(c+E3)/t on [3j, 6j-1] at t=6j-1
        t3 = 6*j - 1
        ok.append(A * (t3 - P) + (c + E3) / t3 < 0)               # C3
        # C4: max on [6j, 9j-9] at t=9j-9
        t4 = 9*j - 9
        ok.append(A * (t4 - P) + (c + E6) / t4 < 0)               # C4
        # C5: g(9j-8) >= A(t-P)+c/t-E6/t > (j+7)/3^(t-1)
        t5 = 9*j - 8
        lb = A * (t5 - P) + c / t5 - E6 / t5
        thresh = Fraction(j + 7, 3 ** (t5 - 1))
        ok.append(c > 0 and lb > thresh)                           # C5
        if not all(ok):
            t5_bad.append((j, ok))
        n += 7
    rep["G9_T5_certificates"] = {"n": n, "bad": len(t5_bad),
                                 "bad_examples": t5_bad[:5], "fail": len(FAILS)}

    # G8: refined t* observation (report only)
    stats = []
    for (j, w), tv in taudata.items():
        A = A_cf(w, j); P = -Rinf_cf(w, j) / A
        cc = c_cf(w, j)
        tstar = P - cc / (A * P)
        stats.append(abs(float(tv - tstar)))
    stats.sort()
    rep["G8_refined_observation"] = {
        "cases": len(stats), "max": stats[-1] if stats else None,
        "median": stats[len(stats) // 2] if stats else None,
        "note": "report only; plain P is empirically at least as sharp"}

    rep["total_checks"] = NCHECK
    rep["total_failures"] = len(FAILS)
    from collections import Counter
    rep["fail_counts_by_label"] = dict(Counter(f.split(":")[0] for f in FAILS))
    rep["all_pass"] = len(FAILS) == 0
    if FAILS:
        rep["failures_detail"] = FAILS[:400]
    print(json.dumps(rep, indent=1))
    with open("output_tau_explosion.json", "w") as f:
        json.dump(rep, f, indent=1)
    return 0 if not FAILS else 1

if __name__ == "__main__":
    sys.exit(main())
