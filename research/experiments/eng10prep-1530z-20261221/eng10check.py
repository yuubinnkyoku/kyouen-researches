#!/usr/bin/env python3
# eng10check.py - engine10 (tenth-order, ORD=11, x^0..x^10) verification for
# the K_9 preparation kit. Four deterministic modes, 72-digit Decimal:
#
#  (A) regression: engine10 T_hi/T_lo coefficients x^0..x^9 are dict-exact
#      identical to engine9 (post-corrigendum), x^10 (V_hi/V_lo) is new;
#      poly_deg_B(V) == 10 expected; G/H cross-check against the published
#      closed forms GHI/HHI/GH_lo (K2778/K2761) at sample b.
#  (B) sign guards on sin_cos_of_small with a pure-linear delta t*x:
#      sin x^9 coeff = +t^9/362880  (K2786 corrigendum guard, carried over)
#      cos x^10 coeff = -t^10/3628800  (NEW tenth-order term)
#      Note: sin needs NO d^11 term at tenth order (d^11 = O(x^11) is beyond
#      x^10); the new series content vs engine9 is exactly cos's -d^10/3628800
#      (in sin_cos_of_small) and cosw's -w^10/3628800 (in both builders).
#  (C) numerical Richardson: V_hi(c)/V_lo(c) polynomials vs census numerical
#      extrapolation es(j) = j^10*(T - 1 - sum_{k<=9} coeff_k/j^k) at
#      j=1e5,1e6, v_num = (j2*es2 - j1*es1)/(j2-j1); 10 points per side,
#      |v_num - v_poly| < 1e-7 expected (truncation ~X/(j1*j2) ~ 1e-10).
#  (D) W9 preview: [x^10](cos(w)-1) structure - the pure tau^10 constant
#      -(2*tau)^10/3628800 = -4*tau^10/14175 is PRESENT (tau-pure-constant
#      series: tau^8 in W7 -> tau^9 absent in W8 -> tau^10 revives in W9,
#      exactly when the W order is even since cos has even powers only).
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decimal import Decimal as D, getcontext

import engine9 as e9
import engine10 as e10
import hhisixth as hh

getcontext().prec = 72
ZERO, ONE = D(0), D(1)

TH9 = e9.build_T_hi()
TL9 = e9.build_T_lo()
TH10 = e10.build_T_hi()
TL10 = e10.build_T_lo()


def _norm(p):
    return {k: str(v) for k, v in p.items()} if p else {}


def main():
    out = []
    P = out.append
    P(f"tau  = {str(hh.TAU)[:60]}")
    P(f"engine10 ORD = {e10.ORD} (x^0..x^10); engine9 ORD = {e9.ORD}")

    # --- mode A: regression x^0..x^9 + degrees + G/H closed-form cross-check
    P("")
    P("=== mode A: regression vs engine9 (post-corrigendum) ===")
    okA = True
    bad = []
    for i in range(10):
        if _norm(TH9[i]) != _norm(TH10[i]):
            bad.append(f"T_hi x^{i}")
            okA = False
        if _norm(TL9[i]) != _norm(TL10[i]):
            bad.append(f"T_lo x^{i}")
            okA = False
    P(f"  x^0..x^9 dict-exact identical to engine9: {okA}"
      + (f"  MISMATCH: {bad}" if bad else ""))
    degs_hi = [e10.poly_deg_B(TH10[i]) for i in range(1, 11)]
    degs_lo = [e10.poly_deg_B(TL10[i]) for i in range(1, 11)]
    P(f"  degrees B T_hi G..V = {degs_hi}")
    P(f"  degrees B T_lo G..V = {degs_lo}  (expect 1..10)")
    okA = okA and degs_hi == list(range(1, 11)) and degs_lo == list(range(1, 11))
    for b in (D("-1.3"), D("-1"), D("-0.6"), D("0")):
        g = hh.peval(TH10[1], b)
        h = hh.peval(TH10[2], b)
        gi, hi_ = hh.GHI(b), hh.HHI(b)
        dg, dh = abs(g - gi), abs(h - hi_)
        good = dg <= D(10) ** -60 and dh <= D(10) ** -58
        okA = okA and good
        P(f"  b={b}: G vs GHI |d|={dg:.2E}  H vs HHI |d|={dh:.2E}"
          f" {'OK' if good else 'FAIL'}")
    glo, hlo = hh.GH_lo(D("-0.5"))
    g2 = hh.peval(TL10[1], D("-0.5"))
    h2 = hh.peval(TL10[2], D("-0.5"))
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
    _delta = [e10.const(D(0)), e10.const(_t)] + [e10.const(D(0))] * 9
    _sd, _cd = e10.sin_cos_of_small(_delta)
    _c9 = _sd[9].get(tuple([0] * e10.SYMS), D(0))
    _e9v = _t ** 9 / D(362880)
    d9 = abs(_c9 - _e9v)
    good = d9 <= D(10) ** -70
    okB = okB and good
    P(f"  sin d^9 sign guard (+t^9/362880): |d| = {d9:.2E}"
      f" {'OK' if good else 'FAIL'}")
    _c10 = _cd[10].get(tuple([0] * e10.SYMS), D(0))
    _e10v = -_t ** 10 / D(3628800)
    d10 = abs(_c10 - _e10v)
    good = d10 <= D(10) ** -70
    okB = okB and good
    P(f"  cos d^10 sign guard (-t^10/3628800): |d| = {d10:.2E}"
      f" {'OK' if good else 'FAIL'}")
    # sin must NOT carry an x^10 constant-channel term (d^11 would be O(x^11)):
    _s10 = _sd[10].get(tuple([0] * e10.SYMS), D(0))
    good = _s10 == 0
    okB = okB and good
    P(f"  sin x^10 pure-t channel is empty (no d^11 at tenth order):"
      f" {_s10 == 0} {'OK' if good else 'FAIL'}")
    P(f"  mode B: {'ALL OK' if okB else 'FAIL'}")

    # --- mode C: numerical Richardson for V_hi / V_lo
    P("")
    P("=== mode C: V_hi / V_lo vs numerical Richardson (census, j=1e5,1e6) ===")
    okC = True
    js = (10 ** 5, 10 ** 6)
    for c_off in (-2, -1, 0, 1, 2):
        c = hh.CHI0 + c_off
        bw = hh.bw_of_c(c)
        cs = [hh.peval(TH10[i], bw) for i in range(1, 11)]
        es = []
        for j in js:
            T, _ = hh.tHiX(j, hh.ALPHA * j + c)
            r = T - 1
            for k in range(1, 10):
                r -= cs[k - 1] / D(j) ** k
            es.append(D(j) ** 10 * r)
        v_num = (D(js[1]) * es[1] - D(js[0]) * es[0]) / (D(js[1]) - D(js[0]))
        v_ = cs[9]
        d = abs(v_num - v_)
        good = d < D(10) ** -7
        okC = okC and good
        P(f"  T_hi c=chi0{c_off:+d}: V poly={str(v_)[:34]}"
          f" num={str(v_num)[:34]} |d|={d:.2E} {'OK' if good else 'FAIL'}")
    for c_off in (-2, -1, 0, 1, 2):
        c = hh.C0 + c_off
        b = hh.b_of_c(c)
        cs = [hh.peval(TL10[i], b) for i in range(1, 11)]
        es = []
        for j in js:
            T, _ = hh.tLoX(j, hh.ALPHA * j + c)
            r = T - 1
            for k in range(1, 10):
                r -= cs[k - 1] / D(j) ** k
            es.append(D(j) ** 10 * r)
        v_num = (D(js[1]) * es[1] - D(js[0]) * es[0]) / (D(js[1]) - D(js[0]))
        v_ = cs[9]
        d = abs(v_num - v_)
        good = d < D(10) ** -7
        okC = okC and good
        P(f"  T_lo c=c0{c_off:+d}: V poly={str(v_)[:34]}"
          f" num={str(v_num)[:34]} |d|={d:.2E} {'OK' if good else 'FAIL'}")
    P(f"  mode C: {'ALL OK' if okC else 'FAIL'}")

    # --- mode D: W9 preview - [x^10](cos(w)-1) structure
    P("")
    P("=== mode D: W9 preview - [x^10](cos(w)-1) structure ===")
    okD = True
    geom = e10._geom_series(e10.TAU)
    w = [{} for _ in range(e10.ORD)]
    for i in range(1, e10.ORD):
        w[i] = e10.pscale(geom[i - 1], D(2))
    w2 = e10.smul(w, w)
    w4 = e10.smul(w2, w2)
    w6 = e10.smul(w4, w2)
    w8 = e10.smul(w4, w4)
    w10 = e10.smul(w8, w2)
    cw = e10.sadd(e10.sadd(e10.s_const(e10.const(1)),
                           e10.sscale(w4, e10.const(D(1) / D(24)))),
                  e10.sadd(e10.sscale(w2, e10.const(D(-1) / D(2))),
                           e10.sscale(w6, e10.const(D(-1) / D(720)))))
    cw = e10.sadd(cw, e10.sscale(w8, e10.const(D(1) / D(40320))))
    cw = e10.sadd(cw, e10.sscale(w10, e10.const(D(-1) / D(3628800))))
    cm1 = e10.ssub(cw, e10.s_const(e10.const(1)))
    c10 = cm1[10]
    P(f"  [x^10](cos(w)-1): {len(c10)} monomials, "
      f"B-exponents {sorted(k[6] for k in c10)}")
    # pure tau^10 constant (B-free) must be -(2*tau)^10/3628800 = -4/14175:
    key = (0, 0, 0, 0, 0, 10, 0)
    pt = c10.get(key, None)
    exp = D(-4) / D(14175)
    good = pt is not None and abs(pt - exp) <= D(10) ** -71
    okD = okD and good
    P(f"  pure tau^10 constant: {str(pt)[:44]}"
      f" expected -4/14175 = {str(exp)[:44]} {'OK' if good else 'FAIL'}")
    P("  (tau-pure-constant series: tau^8 in W7 (K2785) -> tau^9 absent"
      " in W8 (K2786) -> tau^10 REVIVES in W9: cos has even powers only,")
    P("   so the pure constant appears exactly when the W order is even)")
    # b=0 evaluation: w = 2*tau*x exactly, so [x^10] = -(2*tau)^10/3628800
    val = hh.peval(c10, D(0))
    expv = -(D(2) * hh.TAU) ** 10 / D(3628800)
    good = abs(val - expv) <= D(10) ** -70
    okD = okD and good
    P(f"  peval(b=0) vs -(2*tau)^10/3628800: |d| = {abs(val - expv):.2E}"
      f" {'OK' if good else 'FAIL'}")
    P(f"  mode D: {'ALL OK' if okD else 'FAIL'}")

    P("")
    allok = okA and okB and okC and okD
    P("ALL MODES: " + ("ALL OK" if allok else "FAIL"))
    print("\n".join(out))
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
