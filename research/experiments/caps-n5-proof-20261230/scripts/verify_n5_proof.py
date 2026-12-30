#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K8188-caps-n5-proof verifier.

Proves (with hand proof in README; this script machine-checks every algebraic
and numerical ingredient, all in exact integer/Fraction arithmetic, stdlib only):

  Theorem N5': for all integers t >= 5, w >= 4:
      D_5(t,w) < 0  <=>  t <= b(w),
  where D_5 = F^{(5)}(t) - 12, b(w) = w^2 - 3w + 7 + [w>=8].

Proof skeleton (each piece has a machine gate):
  V1  g_5(t) = P(t,w)/Q(t,w) exactly (rational form from K8186 Lemma N0),
      Q(t,w) = t(w-2)((w-2)t-1)((w-1)t-4)((w-1)t-3) > 0 for t>=5, w>=4.
  V2  d/dt g_5 > 0 for all real t>=3, w>=4:
      numerator N1 = P'Q - P Q' expanded at (t,w)=(3+x,4+y) has all-positive
      integer coefficients (63 terms).
  V3  P(b(w),w) < 0 < P(b(w)+1,w) for all w>=8 (both -P(b) and P(b+1) expand
      in (w-8) with all-positive coefficients); w=4..7 checked exactly
      (with b = w^2-3w+7 there).
  V4  C((w-1)t-3, t-1) is strictly increasing in t (ratio = product of three
      term-wise-larger factors).
  V5  margin: g_5(b+1) > 12/C((w-1)(b+1)-3, b) for all w>=4
      (w=4..7 exact; w>=8 via C >= 6^b >= 6^{w^2/2} > 12w^12 > 12Q(b+1)).
  Assembly: t<=b  => g_5(t) <= g_5(b) < 0 => F <= 0 < 12 => D_5 < 0.
            t>=b+1 => g_5(t) >= g_5(b+1) > 12/C(...,b) >= 12/C(...,t-1)
                      => F > 12 => D_5 >= 1 > 0.
"""
import json, sys, time
from fractions import Fraction
from math import comb

# ---------- exact univariate (in w) polynomial helpers, ascending coeffs ----------
def wadd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]

def wsmul(a, s):
    return [s * x for x in a]

def wmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return out

def wshift(a, c):
    """coefficients of a(x+c)"""
    n = len(a) - 1
    return [sum(a[k] * comb(k, i) * c ** (k - i) for k in range(i, n + 1))
            for i in range(n + 1)]

def weval(a, x):
    r = 0
    for co in reversed(a):
        r = r * x + co
    return r

# ---------- t-polys: list of w-polys, ascending in t ----------
def tadd(a, b):
    n = max(len(a), len(b))
    return [wadd(a[i] if i < len(a) else [], b[i] if i < len(b) else []) for i in range(n)]

def tmul(a, b):
    out = [[] for _ in range(len(a) + len(b) - 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = wadd(out[i + j], wmul(x, y))
    return out

def tderiv(a):
    return [wsmul(a[k], k) for k in range(1, len(a))]

def tshift(a, c):
    """t -> t+c for a t-poly with w-poly coefficients."""
    n = len(a) - 1
    out = []
    for i in range(n + 1):
        acc = []
        for k in range(i, n + 1):
            acc = wadd(acc, wsmul(a[k], comb(k, i) * c ** (k - i)))
        out.append(acc)
    return out

def teval(a, tval, wval):
    r = []
    for co in reversed(a):
        r = wadd(wsmul(r, tval), co)
    return weval(r, wval)

def tcomp_quad(a, quad):
    """compose t -> quad(w) (a w-poly), Horner over t-degrees."""
    acc = []
    for k in reversed(range(len(a))):
        acc = wadd(wmul(acc, quad), a[k])
    return acc

# ---------- the polynomials ----------
# P(t,w) = t^5(4w^2-12w+9) + t^4(-4w^4+24w^3-80w^2+114w-51)
#        + t^3(32w^3-100w^2+200w-171) + t^2(-108w^2+126w-45)
#        + t(188w-102) - 120
P = [[-120], [-102, 188], [-45, 126, -108], [-171, 200, -100, 32],
     [-51, 114, -80, 24, -4], [9, -12, 4]]
# Q = t(w-2)((w-2)t-1)((w-1)t-4)((w-1)t-3)
Q = tmul(tmul(tmul([[], [-2, 1]], [[-1], [-2, 1]]), [[-4], [-1, 1]]), [[-3], [-1, 1]])
pass
# N1 = P'Q - P Q'  (compute properly)
def tneg(a):
    return [wsmul(x, -1) for x in a]
N1 = tadd(tmul(tderiv(P), Q), tneg(tmul(P, tderiv(Q))))

def C(n, k):
    return comb(n, k) if 0 <= k <= n else 0

def Fgen(j, k, t, w):
    N = t * (w - 1)
    return (2 * C(N - j, k) + (t - 1) * C(N - j, k - 1) + 2 * C(N - 1, k)
            - 4 * C(N - 3, k) + (t - j) * C(N - 1, k - 1) - 2 * (t - 1) * C(N - 3, k - 1))

def b_of(w):
    return w * w - 3 * w + 7 + (1 if w >= 8 else 0)

def main():
    t0 = time.time()
    checks = 0
    failures = []
    res = {"V1": {}, "V2": {}, "V3": {}, "V4": {}, "V5": {}, "V6": {}, "meta": {}}

    def ok(gate, cond, detail=""):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append((gate, detail))

    # ---------------- V1: rational identity g5 = P/Q on a grid
    npts = 0
    for t in range(5, 46):
        for w in range(4, 15):
            Pv = teval(P, t, w); Qv = teval(Q, t, w)
            ok("V1", Qv > 0, f"Q<=0 at t={t},w={w}")
            F = Fgen(5, t, t, w)
            ok("V1", Fraction(Pv, Qv) == Fraction(F, C(t * (w - 1) - 3, t - 1)),
               f"identity fail t={t},w={w}")
            npts += 1
    res["V1"]["grid_points"] = npts

    # ---------------- V2: monotonicity coefficient positivity
    M = tshift(N1, 3)          # t -> 3+x
    nterms = 0
    for wpoly in M:
        sh = wshift(wpoly, 4)  # w -> 4+y
        for c in sh:
            ok("V2", c >= 0, f"negative coeff {c} in N1(3+x,4+y)")
            if c > 0:
                nterms += 1
    # constant term (x^0 y^0) must be positive
    ok("V2", wshift(M[0], 4)[0] > 0, "N1(3,4) <= 0")
    res["V2"]["positive_coeffs"] = nterms
    # direct numeric corroboration on integer grid
    bad = 0
    for t in range(5, 81):
        for w in range(4, 21):
            Pv = teval(P, t, w); Qv = teval(Q, t, w)
            dP = teval(tderiv(P), t, w); dQ = teval(tderiv(Q), t, w)
            ok("V2", dP * Qv - Pv * dQ > 0, f"N1<=0 at t={t},w={w}")
    res["V2"]["direct_grid"] = 76 * 17

    # ---------------- V3: boundary signs
    quad8 = [8, -3, 1]   # w^2-3w+8
    quad9 = [9, -3, 1]   # w^2-3w+9
    negPb = wshift(wsmul(tcomp_quad(P, quad8), -1), 8)
    for c in negPb:
        ok("V3", c >= 0, f"negative coeff {c} in -P(b(w),w)|(w=8+y)")
    ok("V3", negPb[0] > 0, "-P(b(8),8) <= 0")
    res["V3"]["negPb_coeffs"] = len(negPb)
    Pb1 = wshift(tcomp_quad(P, quad9), 8)
    for c in Pb1:
        ok("V3", c >= 0, f"negative coeff {c} in P(b+1,w)|(w=8+y)")
    ok("V3", Pb1[0] > 0, "P(b(8)+1,8) <= 0")
    res["V3"]["Pb1_coeffs"] = len(Pb1)
    # w = 4..7 (b = w^2-3w+7)
    for w in range(4, 8):
        b7 = w * w - 3 * w + 7
        ok("V3", teval(P, b7, w) < 0, f"P(b,{w})>=0")
        ok("V3", teval(P, b7 + 1, w) > 0, f"P(b+1,{w})<=0")
    # b strictly increasing
    for w in range(4, 61):
        ok("V3", b_of(w + 1) > b_of(w), f"b not increasing at w={w}")

    # ---------------- V4: binomial monotonicity in t
    for t in range(5, 81):
        for w in range(4, 21):
            num = C((w - 1) * (t + 1) - 3, t)
            den = C((w - 1) * t - 3, t - 1)
            ok("V4", num > den, f"C not increasing t={t},w={w}")
            # exact product form: R = prod_{j=1}^{w-1}((w-1)t-3+j) / [t * prod_{i=1}^{w-2}((w-2)t-2+i)]
            pn = 1
            for j in range(1, w):
                pn *= (w - 1) * t - 3 + j
            pd = t
            for i in range(1, w - 1):
                pd *= (w - 2) * t - 2 + i
            prod = Fraction(pn, pd)
            ok("V4", Fraction(num, den) == prod, f"product form fail t={t},w={w}")
            ok("V4", prod > 1, f"product<=1 t={t},w={w}")

    # ---------------- V5: margin g5(b+1) > 12/C(N-3, b)
    # w=4..7: exact
    for w in range(4, 8):
        b7 = w * w - 3 * w + 7
        t_ = b7 + 1
        Pv = teval(P, t_, w); Qv = teval(Q, t_, w)
        ok("V5", Fraction(Pv, Qv) > Fraction(12, C((w - 1) * t_ - 3, t_ - 1)),
           f"margin fail w={w}")
    # w>=8: direct exact C > 12*Q for w=8..25
    for w in range(8, 26):
        b = b_of(w); t_ = b + 1
        Qv = teval(Q, t_, w)
        ok("V5", C((w - 1) * t_ - 3, t_ - 1) > 12 * Qv, f"margin fail w={w}")
    # anchors of the general-w chain: Q(b+1,w) < w^12, 6^b > 12 w^12, b >= w^2/2, b+1 <= w^2
    for w in range(8, 41):
        b = b_of(w); t_ = b + 1
        ok("V5a", teval(Q, t_, w) < w ** 12, f"Q<w^12 fail w={w}")
        ok("V5b", 6 ** b > 12 * w ** 12, f"6^b>12w^12 fail w={w}")
        ok("V5c", 2 * b >= w * w, f"b>=w^2/2 fail w={w}")
        ok("V5d", b + 1 <= w * w, f"b+1<=w^2 fail w={w}")
        ok("V5e", teval(P, t_, w) >= 1, f"P(b+1)<1 w={w}")

    # ---------------- V6: the theorem itself, direct biconditional on a grid
    npts = 0
    for t in range(5, 201):
        for w in range(4, 19):
            D = Fgen(5, t, t, w) - 12
            ok("V6", (D < 0) == (t <= b_of(w)), f"biconditional fail t={t},w={w}")
            npts += 1
    res["V6"]["grid_points"] = npts
    # tau_5(w) = b(w)+1 scan
    for w in range(4, 19):
        tau = None
        for t in range(5, b_of(w) + 3):
            if Fgen(5, t, t, w) - 12 >= 0:
                tau = t
                break
        ok("V6", tau == b_of(w) + 1, f"tau5({w})={tau} expected {b_of(w)+1}")

    dt = time.time() - t0
    res["meta"] = {"checks": checks, "failures": len(failures), "seconds": round(dt, 1),
                   "verifier": "verify_n5_proof.py",
                   "exact": "all integer/Fraction arithmetic, stdlib only"}
    print(f"checks={checks} failures={len(failures)} time={dt:.1f}s")
    for name, detail in failures[:20]:
        print(f"FAIL {name}: {detail}")
    with open("output/output_n5_proof.json", "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
