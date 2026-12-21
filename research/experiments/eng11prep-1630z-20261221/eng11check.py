#!/usr/bin/env python3
# eng11check.py - engine11 (eleventh-order, ORD=12, x^0..x^11) verification for
# the K_10 preparation kit (K2787 next-task 1). Four deterministic modes,
# 72-digit Decimal:
#
#  (A) regression: engine11 T_hi/T_lo coefficients x^0..x^10 are dict-exact
#      identical to engine10 (K2787 kit), x^11 (W_hi/W_lo) is new;
#      poly_deg_B(W) == 11 expected; G/H cross-check against the published
#      closed forms GHI/HHI/GH_lo (K2778/K2761) at sample b.
#  (B) sign guards on sin_cos_of_small with a pure-linear delta t*x:
#      sin x^9  coeff = +t^9/362880    (K2786 corrigendum guard, carried)
#      cos x^10 coeff = -t^10/3628800  (K2787 guard, carried)
#      sin x^11 coeff = -t^11/39916800 (NEW eleventh-order term)
#      cos x^11 pure-t channel EMPTY (d^12 = O(x^12) beyond x^11)
#      Note: the new series content vs engine10 is exactly sin's
#      -d^11/39916800 (in sin_cos_of_small) and sinw's -w^11/39916800
#      (in both builders); cos is UNCHANGED (d^12 = O(x^12)).
#  (C) numerical Richardson: W_hi(c)/W_lo(c) polynomials vs census numerical
#      extrapolation es(j) = j^11*(T - 1 - sum_{k<=10} coeff_k/j^k).
#      11th-order census-pi channel: dT ~ 6.4e-68*O(1) (the j-amplification
#      cancels via k ~ alpha*j), amplified by j^11 in es -> at j=1e6 it is
#      ~6.4e-2 (one decade worse than the 10th-order floor) -> use
#      j=1e4,1e5 where the channel is ~7e-13 and the Richardson truncation
#      ~c13/(j1*j2) ~ 1e-8; tol 1e-5.
#  (D) W10 preview: [x^11](cos(w)-1) structure - the tau^11 pure constant
#      is ABSENT (odd W order; cos has even powers only, so the pure
#      constant appears exactly when the W order is even:
#      tau^8 in W7 -> tau^9 absent in W8 -> tau^10 in W9 -> tau^11 absent
#      in W10). Exactly 5 monomials with B-exponents {1,3,5,7,9}
#      (w^k = (2*tau*x)^k/(1-Bx)^k -> [x^11] = (2*tau)^k*C(10,k-1)*B^(11-k)),
#      and peval(b=0) = 0 (w = 2*tau*x exactly, cos(2*tau*x)-1 has even
#      powers of x only).
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decimal import Decimal as D, getcontext

import engine10 as e10
import engine11 as e11
import hhisixth as hh

getcontext().prec = 72
ZERO, ONE = D(0), D(1)

TH10 = e10.build_T_hi()
TL10 = e10.build_T_lo()
TH11 = e11.build_T_hi()
TL11 = e11.build_T_lo()


def _norm(p):
    return {k: str(v) for k, v in p.items()} if p else {}


def main():
    out = []
    P = out.append
    P(f"tau  = {str(hh.TAU)[:60]}")
    P(f"engine11 ORD = {e11.ORD} (x^0..x^11); engine10 ORD = {e10.ORD}")

    # --- mode A: regression x^0..x^10 + degrees + G/H closed-form cross-check
    P("")
    P("=== mode A: regression vs engine10 (K2787 kit) ===")
    okA = True
    bad = []
    for i in range(11):
        if _norm(TH10[i]) != _norm(TH11[i]):
            bad.append(f"T_hi x^{i}")
            okA = False
        if _norm(TL10[i]) != _norm(TL11[i]):
            bad.append(f"T_lo x^{i}")
            okA = False
    P(f"  x^0..x^10 dict-exact identical to engine10: {okA}"
      + (f"  MISMATCH: {bad}" if bad else ""))
    degs_hi = [e11.poly_deg_B(TH11[i]) for i in range(1, 12)]
    degs_lo = [e11.poly_deg_B(TL11[i]) for i in range(1, 12)]
    P(f"  degrees B T_hi G..W = {degs_hi}")
    P(f"  degrees B T_lo G..W = {degs_lo}  (expect 1..11)")
    okA = okA and degs_hi == list(range(1, 12)) and degs_lo == list(range(1, 12))
    for b in (D("-1.3"), D("-1"), D("-0.6"), D("0")):
        g = hh.peval(TH11[1], b)
        h = hh.peval(TH11[2], b)
        gi, hi_ = hh.GHI(b), hh.HHI(b)
        dg, dh = abs(g - gi), abs(h - hi_)
        good = dg <= D(10) ** -60 and dh <= D(10) ** -58
        okA = okA and good
        P(f"  b={b}: G vs GHI |d|={dg:.2E}  H vs HHI |d|={dh:.2E}"
          f" {'OK' if good else 'FAIL'}")
    glo, hlo = hh.GH_lo(D("-0.5"))
    g2 = hh.peval(TL11[1], D("-0.5"))
    h2 = hh.peval(TL11[2], D("-0.5"))
    good = abs(g2 - glo) <= D(10) ** -60 and abs(h2 - hlo) <= D(10) ** -58
    okA = okA and good
    P(f"  T_lo b=-0.5: G vs GH_lo |d|={abs(g2 - glo):.2E}"
      f"  H |d|={abs(h2 - hlo):.2E} {'OK' if good else 'FAIL'}")
    P(f"  mode A: {'ALL OK' if okA else 'FAIL'}")

    # --- mode B: sign guards
    P("")
    P("=== mode B: sin/cos sign guards (pure-linear delta t*x) ===")
    okB = True
    _t = D("0.7")
    _delta = [e11.const(D(0)), e11.const(_t)] + [e11.const(D(0))] * 10
    _sd, _cd = e11.sin_cos_of_small(_delta)
    key0 = tuple([0] * e11.SYMS)
    _c9 = _sd[9].get(key0, D(0))
    d9 = abs(_c9 - _t ** 9 / D(362880))
    good = d9 <= D(10) ** -70
    okB = okB and good
    P(f"  sin d^9 sign guard (+t^9/362880): |d| = {d9:.2E}"
      f" {'OK' if good else 'FAIL'}")
    _c10 = _cd[10].get(key0, D(0))
    d10 = abs(_c10 + _t ** 10 / D(3628800))
    good = d10 <= D(10) ** -70
    okB = okB and good
    P(f"  cos d^10 sign guard (-t^10/3628800): |d| = {d10:.2E}"
      f" {'OK' if good else 'FAIL'}")
    _c11 = _sd[11].get(key0, D(0))
    d11 = abs(_c11 + _t ** 11 / D(39916800))
    good = d11 <= D(10) ** -70
    okB = okB and good
    P(f"  sin d^11 sign guard (-t^11/39916800, NEW): |d| = {d11:.2E}"
      f" {'OK' if good else 'FAIL'}")
    # cos must NOT carry an x^11 constant-channel term (d^12 = O(x^12)):
    _s11c = _cd[11].get(key0, D(0))
    good = _s11c == 0
    okB = okB and good
    P(f"  cos x^11 pure-t channel is empty (no d^12 at eleventh order):"
      f" {_s11c == 0} {'OK' if good else 'FAIL'}")
    P(f"  mode B: {'ALL OK' if okB else 'FAIL'}")

    # --- mode C: numerical Richardson for W_hi / W_lo (census j=1e4,1e5)
    P("")
    P("=== mode C: W_hi / W_lo vs numerical Richardson (census, j=1e4,1e5) ===")
    okC = True
    js = (10 ** 4, 10 ** 5)
    for c_off in (-2, -1, 0, 1, 2):
        c = hh.CHI0 + c_off
        bw = hh.bw_of_c(c)
        cs = [hh.peval(TH11[i], bw) for i in range(1, 12)]
        es = []
        for j in js:
            T, _ = hh.tHiX(j, hh.ALPHA * j + c)
            r = T - 1
            for k in range(1, 11):
                r -= cs[k - 1] / D(j) ** k
            es.append(D(j) ** 11 * r)
        v_num = (D(js[1]) * es[1] - D(js[0]) * es[0]) / (D(js[1]) - D(js[0]))
        v_ = cs[10]
        d = abs(v_num - v_)
        good = d < D(10) ** -5
        okC = okC and good
        P(f"  T_hi c=chi0{c_off:+d}: W poly={str(v_)[:34]}"
          f" num={str(v_num)[:34]} |d|={d:.2E} {'OK' if good else 'FAIL'}")
    for c_off in (-2, -1, 0, 1, 2):
        c = hh.C0 + c_off
        b = hh.b_of_c(c)
        cs = [hh.peval(TL11[i], b) for i in range(1, 12)]
        es = []
        for j in js:
            T, _ = hh.tLoX(j, hh.ALPHA * j + c)
            r = T - 1
            for k in range(1, 11):
                r -= cs[k - 1] / D(j) ** k
            es.append(D(j) ** 11 * r)
        v_num = (D(js[1]) * es[1] - D(js[0]) * es[0]) / (D(js[1]) - D(js[0]))
        v_ = cs[10]
        d = abs(v_num - v_)
        good = d < D(10) ** -5
        okC = okC and good
        P(f"  T_lo c=c0{c_off:+d}: W poly={str(v_)[:34]}"
          f" num={str(v_num)[:34]} |d|={d:.2E} {'OK' if good else 'FAIL'}")
    P("  (11th-order census-pi channel ~6.4e-68*j^11: ~6.4e-2 at j=1e6 -"
      " one decade worse than the 10th-order floor - hence j=1e4,1e5;")
    P("   Richardson truncation ~c13/(j1*j2) ~ 1e-8; tol 1e-5)")
    P(f"  mode C: {'ALL OK' if okC else 'FAIL'}")

    # --- mode D: W10 preview - [x^11](cos(w)-1) structure
    P("")
    P("=== mode D: W10 preview - [x^11](cos(w)-1) structure ===")
    okD = True
    geom = e11._geom_series(e11.TAU)
    w = [{} for _ in range(e11.ORD)]
    for i in range(1, e11.ORD):
        w[i] = e11.pscale(geom[i - 1], D(2))
    w2 = e11.smul(w, w)
    w4 = e11.smul(w2, w2)
    w6 = e11.smul(w4, w2)
    w8 = e11.smul(w4, w4)
    w10 = e11.smul(w8, w2)
    cw = e11.sadd(e11.sadd(e11.s_const(e11.const(1)),
                           e11.sscale(w4, e11.const(D(1) / D(24)))),
                  e11.sadd(e11.sscale(w2, e11.const(D(-1) / D(2))),
                           e11.sscale(w6, e11.const(D(-1) / D(720)))))
    cw = e11.sadd(cw, e11.sscale(w8, e11.const(D(1) / D(40320))))
    cw = e11.sadd(cw, e11.sscale(w10, e11.const(D(-1) / D(3628800))))
    cm1 = e11.ssub(cw, e11.s_const(e11.const(1)))
    c11 = cm1[11]
    bexps = sorted(k[6] for k in c11)
    P(f"  [x^11](cos(w)-1): {len(c11)} monomials, B-exponents {bexps}")
    good = bexps == [1, 3, 5, 7, 9]
    okD = okD and good
    P(f"  B-exponents are exactly {{1,3,5,7,9}} (all odd, no B^0):"
      f" {'OK' if good else 'FAIL'}")
    # tau^11 pure constant (B-free) must be ABSENT (odd W order):
    key11 = (0, 0, 0, 0, 0, 11, 0)
    pt = c11.get(key11, None)
    good = pt is None
    okD = okD and good
    P(f"  tau^11 pure constant is ABSENT (odd W order): {pt is None}"
      f" {'OK' if good else 'FAIL'}")
    P("  (tau-pure-constant series: tau^8 in W7 (K2785) -> tau^9 absent"
      " in W8 (K2786) -> tau^10 in W9 (K2787) -> tau^11 absent in W10:")
    P("   the pure constant appears exactly when the W order is even,"
      " since cos has even powers only)")
    # per-monomial closed form: [x^11]w^k = (2*tau)^k*C(10,k-1)*B^(11-k)
    # for k in {2,4,6,8,10} with cos coefficients -1/2,+1/24,-1/720,
    # +1/40320,-1/3628800
    coscf = {2: D(-1) / D(2), 4: D(1) / D(24), 6: D(-1) / D(720),
             8: D(1) / D(40320), 10: D(-1) / D(3628800)}

    def binom(n, m):
        r = D(1)
        for i in range(m):
            r = r * D(n - i) / D(i + 1)
        return r

    for k, cf in coscf.items():
        key = (0, 0, 0, 0, 0, k, 11 - k)
        got = c11.get(key, None)
        exp = cf * (D(2) ** k) * binom(10, k - 1)
        dd = abs(got - exp) if got is not None else None
        good = got is not None and dd <= D(10) ** -70
        okD = okD and good
        P(f"  w^{k} monomial tau^{k}*B^{11-k}: got={got} expected={exp}"
          f" {'OK' if good else 'FAIL'}")
    # b=0 evaluation: w = 2*tau*x exactly -> cos(2*tau*x)-1 has even powers
    # of x only -> [x^11] = 0
    val = hh.peval(c11, D(0))
    good = val == 0
    okD = okD and good
    P(f"  peval(b=0) = {val} (cos(2*tau*x)-1 is even in x):"
      f" {'OK' if good else 'FAIL'}")
    P(f"  mode D: {'ALL OK' if okD else 'FAIL'}")

    P("")
    allok = okA and okB and okC and okD
    P("ALL MODES: " + ("ALL OK" if allok else "FAIL"))
    print("\n".join(out))
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
