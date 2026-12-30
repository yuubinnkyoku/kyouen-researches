#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""excminus2_derive.py — Theorem EXC-2: t_d(d) = floor(x(d)) => {x(d)} <= (c0m+KE/d^8)/d, ALL d >= 28.

THEOREM EXC-2 (universal lower-fringe sharpening of Theorem EW, K8135, and of EXC- K8141):
  e = TRUE Euler number, v := e-1, beta(v) = (1+3v-6v^2)/(2v), x(d) = 2(e-1)d + beta(e),
  t_d(d) := min{t >= 3 : I_d(t) < 0}  (K8118 diagonal axis, same normalization),
  {x(d)} := x(d) - floor(x(d)) in (0,1)  (x transcendental => never 0).
  Then for ALL integers d >= 28:
      t_d(d) = floor(x(d))  =>  {x(d)} <= (c0m + KE/d^8)/d,   c0m = 463/1000.
  This shrinks the lower fringe constant of EXC- (K8141: c0m = 47/100) by adding a
  third, narrower window tier; combined with the empirical exception d=5819
  (frac*d = 0.364) the true threshold theta* is now bracketed in [0.364, 0.463].

PROOF STRUCTURE (4 cases on {x} in (0,1); W1 = 4/d, W2 = (3/5)/d, W3 = (47/100)/d,
c01 = 51/100, c02 = 93/200, c03 = 463/1000 sized+gated below; KE from EW (K8135),
eps <= KE/d^9 cited as EW-W3):
  [A'] {x} > 4/d:  4 >= C_l + KE/28^8 (gate E0) => {x} > (C_l+KE/d^8)/d
      => EW(3) contrapositive (K8135): E(d) >= -(C_l+KE/d^8)/d gives
         t_d >= x - (C_l+KE/d^8)/d > x - {x} = floor(x)  =>  t_d != floor(x).  [cite]
  [B1] (3/5)/d < {x} <= 4/d:  tier-1 chain, window W1 = 4/d (this kit, v = v_true):
      f_d(floor x) = 2B(R-1) - (floor x - 1) - eps
       >= 2*B(x-W1)*inner3m - (x-1) + {x} - eps        [B increasing; -(t-1) exact]
       =  R3m1 + {x} - eps >= -c01/d + {x} - KE/d^9
       >  -c01/d + (3/5)/d - KE/d^9 > 0                [gate E1a: c01+KE/28^8 < 3/5]
      => I_d(floor x) > 0 => t_d != floor x.
  [B2] W3num/d < {x} <= (3/5)/d:  tier-2 chain, window W2 = (3/5)/d:
      f_d(floor x) >= R3m2 + {x} - eps >= -c02/d + {x} - KE/d^9
      >  -c02/d + W3num/d - KE/d^9 > 0    [gates Gmain2, E1b, E2a: c02+KE/28^8 < W3num]
      => t_d != floor x.
  [B3] (c03+KE/d^8)/d < {x} <= W3num/d:  tier-3 chain, window W3 = (47/100)/d:
      f_d(floor x) >= R3m3 + {x} - eps >= -c03/d + {x} - KE/d^9 > 0   [gate Gmain3]
      => t_d != floor x.
  Remaining region {x} <= (c03+KE/d^8)/d is the theorem's fringe. QED.
  (Handoff: [B3] covers up to W3num/d = (47/100)/d >= (c02+KE/28^8)/d >= (c02+KE/d^8)/d,
   where [B2] takes over; gate E2a pins c02+KE/28^8 < W3num. c02 is re-gated at
   93/200 — weaker than K8141's 47/100 claim, which tier-3 now covers below.)

  Tier-i chain pieces (LOWER sandwich of log R on t in [x-Wi, x], u = t-1,
  u_lo = x-1, u_bot = u_lo - Wi, a(u) = (d-2)u-1/2, b(u) = cu+1/2):
      log R(t) = M(u) + rho(t)   [EXACT Euler-midpoint decomposition]
      M(u)  = c*log(b/a) + Phi(b) - Phi(a),  Phi(m) = (m+c)log(1+c/m) - c
      rho(t) = Sum_top R_k - Sum_bot R_k  (midpoint-EM remainders; c terms each;
              top k in {b+1/2..b+c-1/2}, bottom k in {a+1/2..a+c-1/2})
      M(u) >= M(u_lo)          [M' <= 0 on the window — NEW GATE Gm0, see below]
      M(u_lo) >= pAp + pBp     [lower pieces: S4 (positive-series partial sum),
              log1p_lo (L2), logm1_lo (positive series), Phi_lo(b)-Phi_hi(a) (L5);
              identity b/a = (c/(c-1))(1+1/P1)/(1-1/P2) (L8)]
      rho(t) >= Elo = c/(24(b_lo+c)^2) - c/(24 a_bot^2)   [per-k Lagrange (L6):
              R_k in [1/(24(k+1/2)^2), 1/(24(k-1/2)^2)]; top k+1/2 <= b_lo+c,
              bottom k-1/2 = a(u) >= a_bot on the window]
      Llow = pAp + pBp + Elo,  delta^- = Llow - 1 >= 0   [gate Gd0m]
      R - 1 = e^{logR} - 1 >= e^{Llow} - 1 = (1+v)e^{delta^-} - 1
            >= v + (1+v)(delta^- + delta^-2/2) = inner3m
             [e^delta >= 1+delta+delta^2/2 for ALL delta >= 0 — termwise; NO upper
              constraint needed, unlike EXC+ which used the (L7) two-sided form]
      B(floor x) >= B(x-Wi)   [B(t) = (d-2)(t-1)/t increasing, {x} <= Wi]
      => f_d(floor x) >= 2*B(x-Wi)*inner3m - (x-1) + {x} - eps
                      =  R3mi + {x} - eps,   eps <= KE/d^9   [EW-W3, cited]

  Gm0 (M' <= 0 on [u_lo-W1, u_lo], NEW elementary construction):
      M'(u) = c*log(1+c/b) - (d-2)*log(1+c/a)   [exact]
      (L1) log(1+z) <= z - z^2/2 + z^3/3,  (L2) log(1+z) >= z - z^2/2  (z >= 0) give
      M' <= c^2/b - c(d-2)/a - c^3/(2b^2) + (d-2)c^2/(2a^2) + c^4/(3b^3).
      EXACT identities (elementary algebra, u-independent resp. quadratic):
          c*a - (d-2)*b = -(2d-3)/2
          (d-2)*b^2 - c*a^2 = c(d-2)u(u+2) - 1/4
      turn the first two brackets into
      M' <= -c(2d-3)/(2ab) + c^2[c(d-2)u(u+2)-1/4]/(2a^2b^2) + c^4/(3b^3).
      Window-uniform (a, b increasing in u; u in [u_bot, u_lo]):
        -c(2d-3)/(2ab)      <= -c(2d-3)/(2 a_lo b_lo)          [ab largest at u_lo]
        c^2[c(d-2)u(u+2)-1/4]/(2a^2b^2) <= c^3(d-2)u_lo(u_lo+2)/(2 a_bot^2 b_bot^2)
        c^4/(3b^3)         <= c^4/(3 b_bot^3)
      => sup M' <= Gm0UB := -c(2d-3)/(2 a_lo b_lo)
                            + c^3(d-2)u_lo(u_lo+2)/(2 a_bot^2 b_bot^2)
                            + c^4/(3 b_bot^3)  <= 0   [GATE Gm0, tier-1 window]
      (tier-2 and tier-3 windows are subsets, so one Gm0 gate serves all tiers.)

GATES (bivariate, exact, all-PASS required):
  factor>0 strict x29, E0 (Clp < 4), E1a (c01+KE/28^8 < 3/5), E1b (c02+KE/28^8 < 3/5),
  E2a (c02+KE/28^8 < W3num), E2b (c03+KE/28^8 < W3num),
  Gm0 (-Gm0UB.num >= 0), Gd0m x3 (delta^- >= 0), Gd1bm x3 (d*delta^- <= 7/10, info),
  G1cm x3 (lim d*delta^- = (2v+1)/(4v) identity), Gmain x3 (c0i*DR + d*NR >= 0).
  Method (identical to caps-boxuniform / caps-excplus kits): d = 28+y, per-coefficient
  v-box check via magnitude -> Taylor -> Sturm, all exact rationals.
"""
import json, math, os, sys, time
here = os.path.dirname(os.path.abspath(__file__))
sys.set_int_max_str_digits(600000)
from fractions import Fraction as Fr
import sympy as sp

T0 = time.time()
d, v = sp.symbols('d v')
GATES = []
def gate(name, ok, info=""):
    GATES.append({"gate": name, "pass": bool(ok), "info": str(info)})
    print(("PASS " if ok else "FAIL ") + name + ("  " + str(info) if info else ""), flush=True)
    return ok

def SR(f):
    return sp.Rational(f.numerator, f.denominator)

def P_(x):
    if isinstance(x, sp.Poly):
        return x if x.gens == (d, v) else x.set_domain(sp.QQ)
    return sp.Poly(sp.expand(x), d, v)

def constp(q):
    return sp.Poly(sp.Integer(q) if isinstance(q, int) else q, d, v)

# ================= constants =================
KF = 100
E_LOr = sum(Fr(1, math.factorial(k)) for k in range(KF + 1))
E_HIr = E_LOr + Fr(KF + 2, (KF + 1) * math.factorial(KF + 1))
VLO = E_LOr - 1
VHI = E_HIr - 1
DV = VHI - VLO
KEr = Fr(120) * (2 + 2 * VHI) * Fr(567, 566) ** 6 * Fr(28, 27) ** 5 / Fr(3) ** 5
Cl = Fr(393, 100)                 # EW (K8135) lower fringe constant C_l
Clp = Cl + KEr / 28 ** 8          # C_l + KE/28^8  (>= C_l + KE/d^8 for d >= 28)
W1num = Fr(4)                     # tier-1 window W1 = W1num/d  (>= Clp, gate E0)
W2num = Fr(3, 5)                  # tier-2 window W2 = W2num/d
W3num = Fr(47, 100)               # tier-3 window W3 = W3num/d  (> c02+KE/28^8, gate E2a)
print("box: VLO=%.30f  DV~%.3e  KE=%.12f  Clp=%.12f" %
      (float(VLO), float(DV), float(KEr), float(Clp)), flush=True)

# ================= RF on sp.Poly in (d,v) =================
class RF:
    """num: Poly(d,v). den: dict key->(Poly,count); every factor > 0 on the domain."""
    def __init__(self, num, den=None):
        self.num = P_(num)
        if den is None:
            den = {}
        if isinstance(den, (list, tuple)):
            dd_ = {}
            for e in den:
                k = sp.sstr(e)
                dd_[k] = (P_(e), dd_.get(k, (P_(e), 0))[1] + 1)
            den = dd_
        self.den = dict(den)
        self._dp = None
    def denprod(self):
        if self._dp is None:
            r = sp.Poly(1, d, v)
            for k, (e, cnt) in self.den.items():
                r = r * e ** cnt
            self._dp = r
        return self._dp
    def _full(self, other):
        full = dict(self.den)
        for k, (e, cnt) in other.den.items():
            if k in full:
                full[k] = (e, max(full[k][1], cnt))
            else:
                full[k] = (e, cnt)
        return full
    @staticmethod
    def _mult(full, own):
        r = sp.Poly(1, d, v)
        for k, (e, cnt) in full.items():
            m = cnt - own.get(k, (e, 0))[1]
            if m:
                r = r * e ** m
        return r
    def add(self, o):
        o = RF._coerce(o)
        full = self._full(o)
        a = RF._mult(full, self.den)
        b = RF._mult(full, o.den)
        return RF(self.num * a + o.num * b, full)
    def sub(self, o):
        o = RF._coerce(o)
        full = self._full(o)
        a = RF._mult(full, self.den)
        b = RF._mult(full, o.den)
        return RF(self.num * a - o.num * b, full)
    def mul(self, o):
        o = RF._coerce(o)
        den = dict(self.den)
        for k, (e, cnt) in o.den.items():
            den[k] = (e, den.get(k, (e, 0))[1] + cnt)
        return RF(self.num * o.num, den)
    @staticmethod
    def _coerce(o):
        if isinstance(o, RF):
            return o
        if isinstance(o, Fr):
            return RF(constp(SR(o)))
        if isinstance(o, (int, sp.Rational)):
            return RF(constp(sp.Integer(o) if isinstance(o, int) else o))
        return RF(P_(o))

# ================= primitives =================
c = d - 1
XN = 4 * v**2 * d + 3 * v - 6 * v**2 + 1       # x = XN/(2v)
ULN = XN - 2 * v                                # u_lo = x-1 = ULN/(2v)
ALN = (d - 2) * ULN - v                         # a_lo = ALN/(2v) = (d-2)u_lo - 1/2
BLN = (d - 1) * ULN + v                         # b_lo = BLN/(2v) = c*u_lo + 1/2
P1N = (d - 1) * ULN                             # P1 = 2c*u_lo = P1N/v
P2N = (d - 2) * ULN                             # P2 = 2(d-2)u_lo = P2N/v
BLPC = BLN + 2 * v * c                          # b_lo + c = BLPC/(2v)

def tier_prims(Wnum):
    """Window W = Wnum/d:  u_bot = UWmN/(2vd), x-W = XWmN/(2vd),
    a_bot = ABOT/(2vd), b_bot = BBOT/(2vd)."""
    UWmN = d * ULN - 2 * v * Wnum
    XWmN = d * XN - 2 * v * Wnum
    ABOT = (d - 2) * UWmN - v * d
    BBOT = (d - 1) * UWmN + v * d
    return UWmN, XWmN, ABOT, BBOT

UW1, XW1, AB1, BB1 = tier_prims(W1num)
UW2, XW2, AB2, BB2 = tier_prims(W2num)
UW3, XW3, AB3, BB3 = tier_prims(W3num)

# ================= lower pieces =================
S4 = RF(12 * c**3 + 6 * c**2 + 4 * c + 3, [c, c, c, c, 12])       # sum_{k<=4} 1/(k c^k)
log1p_lo = RF(v * (2 * P1N - v), [P1N, P1N, 2])                   # 1/P1 - 1/(2 P1^2)  (L2)
logm1_lo = RF(v * (2 * P2N + v), [P2N, P2N, 2])                   # 1/P2 + 1/(2 P2^2)  (pos. series)
pAp = RF(c).mul(S4.add(log1p_lo).add(logm1_lo))

def Phi_hi_rf(MI, DIv):
    N = (30 * c**2 * MI**4 - 10 * c**3 * MI**3 * DIv + 5 * c**4 * MI**2 * DIv**2
         + 3 * c**5 * MI * DIv**3 + 12 * c**6 * DIv**4)
    return RF(DIv * N, [MI, MI, MI, MI, MI, 60])

def Phi_lo_rf(MI, DIv):
    N = (30 * c**2 * MI**4 - 10 * c**3 * MI**3 * DIv + 5 * c**4 * MI**2 * DIv**2
         - 15 * c**5 * MI * DIv**3 / 2)
    return RF(DIv * N, [MI, MI, MI, MI, MI, 60])

pBp = Phi_lo_rf(BLN, 2 * v).sub(Phi_hi_rf(ALN, 2 * v))   # Phi_lo(b_lo) - Phi_hi(a_lo)

def chain_tier(ABOT):
    """Lower sandwich Llow = pAp + pBp + Elo, delta^-, inner3m for one window."""
    Elo = RF(c * v**2, [BLPC, BLPC, 6]).sub(RF(c * v**2 * d**2, [ABOT, ABOT, 6]))
    Llow = pAp.add(pBp).add(Elo)
    NLw, DLw = Llow.num, Llow.denprod()
    dm = RF(NLw - DLw, Llow.den)                    # delta^- = Llow - 1
    den2 = dict(Llow.den)
    den2[sp.sstr(P_(DLw))] = (P_(DLw), 1)
    den2[sp.sstr(constp(2))] = (constp(2), 1)
    d2 = RF((NLw - DLw) ** 2, den2)                 # delta^-^2 * DLw / (2 DLw) -> delta^-2/2
    inner3m = RF(v).add(RF(1 + v).mul(dm.add(d2)))
    return Llow, NLw, DLw, dm, inner3m

Llow1, NLw1, DLw1, dm1, inner1 = chain_tier(AB1)
Llow2, NLw2, DLw2, dm2, inner2 = chain_tier(AB2)
Llow3, NLw3, DLw3, dm3, inner3 = chain_tier(AB3)
print("deg NLw1=(d:%d,v:%d) DLw1=(d:%d,v:%d)  NLw2=(d:%d,v:%d) DLw2=(d:%d,v:%d)  NLw3=(d:%d,v:%d) DLw3=(d:%d,v:%d) (%.0fs)" %
      (NLw1.degree(d), NLw1.degree(v), DLw1.degree(d), DLw1.degree(v),
       NLw2.degree(d), NLw2.degree(v), DLw2.degree(d), DLw2.degree(v),
       NLw3.degree(d), NLw3.degree(v), DLw3.degree(d), DLw3.degree(v), time.time() - T0), flush=True)

XM1 = RF(ULN, [2 * v])                              # x - 1
BW1 = RF((d - 2) * UW1, [XW1])                      # B(x-W1) = (d-2)(x-W1-1)/(x-W1)
BW2 = RF((d - 2) * UW2, [XW2])
BW3 = RF((d - 2) * UW3, [XW3])
R3m1 = RF(2).mul(BW1).mul(inner1).sub(XM1)
R3m2 = RF(2).mul(BW2).mul(inner2).sub(XM1)
R3m3 = RF(2).mul(BW3).mul(inner3).sub(XM1)
NR1, DR1 = R3m1.num, R3m1.denprod()
NR2, DR2 = R3m2.num, R3m2.denprod()
NR3, DR3 = R3m3.num, R3m3.denprod()
print("deg NR1=(d:%d,v:%d) DR1=(d:%d,v:%d)  NR2=(d:%d,v:%d) DR2=(d:%d,v:%d)  NR3=(d:%d,v:%d) DR3=(d:%d,v:%d) (%.0fs)" %
      (NR1.degree(d), NR1.degree(v), DR1.degree(d), DR1.degree(v),
       NR2.degree(d), NR2.degree(v), DR2.degree(d), DR2.degree(v),
       NR3.degree(d), NR3.degree(v), DR3.degree(d), DR3.degree(v), time.time() - T0), flush=True)

# Gm0UB: sup M' <= Gm0UB <= 0 on the TIER-1 window (tier-2 window is a subset)
Gm0UB = (RF(-2 * v**2 * c * (2 * d - 3), [ALN, BLN])
         .add(RF(2 * v**2 * d**4 * c**3 * (d - 2) * ULN * (ULN + 4 * v), [AB1, AB1, BB1, BB1]))
         .add(RF(8 * v**3 * d**3 * c**4, [BB1, BB1, BB1, 3])))
print("deg Gm0UB.num=(d:%d,v:%d) (%.0fs)" %
      (Gm0UB.num.degree(d), Gm0UB.num.degree(v), time.time() - T0), flush=True)

# ================= exact/fixed-point evaluation =================
def poly_terms(P):
    return [(Fr(int(coef.p), int(coef.q)), int(m[0]), int(m[1])) for m, coef in P.terms()]

_tr = {}
def terms_of(P):
    key = id(P)
    ent = _tr.get(key)
    if ent is None or ent[0] is not P:
        ent = (P, poly_terms(P))
        _tr[key] = ent
    return ent[1]

def ev(P, dd, vv):
    num = Fr(0)
    for coef, pd, pv in terms_of(P):
        num += coef * dd ** pd * vv ** pv
    return num

def rf_eval(rf, dd, vv):
    num = ev(rf.num, dd, vv)
    den = Fr(1)
    for k, (e, cnt) in rf.den.items():
        den *= ev(e, dd, vv) ** cnt
    return num / den

def poly_terms_f(P):
    return [(float(coef), int(m[0]), int(m[1])) for m, coef in P.terms()]

_tf = {}
def termsf_of(P):
    key = id(P)
    ent = _tf.get(key)
    if ent is None or ent[0] is not P:
        ent = (P, poly_terms_f(P))
        _tf[key] = ent
    return ent[1]

def evf(P, dd, vv):
    return sum(coef * dd ** pd * vv ** pv for coef, pd, pv in termsf_of(P))

def rf_evalf(rf, dd, vv):
    num = evf(rf.num, dd, vv)
    den = 1.0
    for k, (e, cnt) in rf.den.items():
        den *= evf(e, dd, vv) ** cnt
    return num / den

def ev_int(P, dd, vv):
    """Exact Poly evaluation with pure integer arithmetic (fast path for Fr vv).
    Avoids the quadratic Fraction blowup of ev() on high-degree v powers."""
    ts = terms_of(P)
    if not ts:
        return Fr(0)
    degv = max(pv for _, _, pv in ts)
    vn, vd = vv.numerator, vv.denominator
    vnpow = [1] * (degv + 1)
    vdpow = [1] * (degv + 1)
    for k in range(1, degv + 1):
        vnpow[k] = vnpow[k - 1] * vn
        vdpow[k] = vdpow[k - 1] * vd
    L = 1
    for coef, pd, pv in ts:
        q = coef.denominator
        if q != 1:
            L = L * q // math.gcd(L, q)
    N = 0
    for coef, pd, pv in ts:
        t = coef.numerator * (L // coef.denominator) * dd ** pd * vnpow[pv] * vdpow[degv - pv]
        N += t
    return Fr(N, L * vdpow[degv])

def rf_eval_fast(rf, dd, vv):
    num = ev_int(rf.num, dd, vv)
    den = Fr(1)
    for k, (e, cnt) in rf.den.items():
        den *= ev_int(e, dd, vv) ** cnt
    return num / den

# ================= sizing scan (float, PIECEWISE) =================
TIER_AB = {W1num: AB1, W2num: AB2, W3num: AB3}
TIER_BW = {W1num: BW1, W2num: BW2, W3num: BW3}

def chain_valf(dd, vv, Wnum):
    """Tier chain from its small pieces (float) — mirrors the verifier's
    independent implementation. Returns (Llow, R3m)."""
    AB = TIER_AB[Wnum]
    L3 = rf_evalf(pAp, dd, vv) + rf_evalf(pBp, dd, vv) \
        + rf_evalf(RF(c * v**2, [BLPC, BLPC, 6]), dd, vv) \
        - rf_evalf(RF(c * v**2 * d**2, [AB, AB, 6]), dd, vv)
    dl = L3 - 1.0
    inner = vv + (1.0 + vv) * (dl + dl ** 2 / 2.0)
    BWf = rf_evalf(TIER_BW[Wnum], dd, vv)
    xm1 = rf_evalf(XM1, dd, vv)
    return L3, 2.0 * BWf * inner - xm1

DSCAN = list(range(28, 301)) + list(range(305, 2001, 5)) + [3000, 5000, 10000, 20000]
VGRID = [float(VLO), float(VLO) + float(DV) / 3, float(VLO) + float(DV) / 2,
         float(VLO) + 2 * float(DV) / 3, float(VHI)]
print("scanning %d x %d points x 3 tiers (float, piecewise)..." % (len(DSCAN), len(VGRID)), flush=True)
t_ = time.time()
sup1 = -1e30; arg1 = None
sup2 = -1e30; arg2 = None
sup3 = -1e30; arg3 = None
supdl1 = -1e30; supdl2 = -1e30; supdl3 = -1e30
for dd in DSCAN:
    for vv in VGRID:
        L3a, R3a = chain_valf(dd, vv, W1num)
        val = -dd * R3a
        if val > sup1:
            sup1, arg1 = val, (dd, vv)
        supdl1 = max(supdl1, dd * (L3a - 1.0))
        L3b, R3b = chain_valf(dd, vv, W2num)
        val = -dd * R3b
        if val > sup2:
            sup2, arg2 = val, (dd, vv)
        supdl2 = max(supdl2, dd * (L3b - 1.0))
        L3c, R3c = chain_valf(dd, vv, W3num)
        val = -dd * R3c
        if val > sup3:
            sup3, arg3 = val, (dd, vv)
        supdl3 = max(supdl3, dd * (L3c - 1.0))
print("tier1: sup(-d*R3m1) = %.8f at d=%d" % (sup1, arg1[0]), flush=True)
print("tier2: sup(-d*R3m2) = %.8f at d=%d" % (sup2, arg2[0]), flush=True)
print("tier3: sup(-d*R3m3) = %.8f at d=%d" % (sup3, arg3[0]), flush=True)
print("sup d*delta^-_1 = %.8f   sup d*delta^-_2 = %.8f   sup d*delta^-_3 = %.8f" %
      (supdl1, supdl2, supdl3), flush=True)

c01 = Fr(math.floor(sup1 * 100) + 1, 100)
c02 = Fr(math.floor(sup2 * 200) + 1, 200)
c03 = Fr(math.floor(sup3 * 1000) + 1, 1000)
print("c01 = %s (%.4f)   c02 = %s (%.4f)   c03 = %s (%.4f)   [%.0fs]" %
      (c01, float(c01), c02, float(c02), c03, float(c03), time.time() - t_), flush=True)

# ================= bivariate gate machinery (identical to caps-excplus kit) =================
def dcoeffs(P):
    n = P.degree(d)
    out = [sp.Poly(0, v)] * (n + 1)
    for m, coef in P.terms():
        pd, pv = int(m[0]), int(m[1])
        out[pd] = out[pd] + sp.Poly(coef * v ** pv, v)
    return out

def shift_y(a_list, base):
    n = len(a_list) - 1
    b = [sp.Poly(0, v)] * (n + 1)
    for i in range(n + 1):
        if a_list[i].is_zero:
            continue
        ai = a_list[i]
        for j in range(i + 1):
            b[j] = b[j] + ai * sp.Integer(math.comb(i, j) * base ** (i - j))
    return b

PMAX = 160
VLOP = [Fr(1)] * (PMAX + 1)
VHIP = [Fr(1)] * (PMAX + 1)
for k in range(1, PMAX + 1):
    VLOP[k] = VLOP[k - 1] * VLO
    VHIP[k] = VHIP[k - 1] * VHI

def v_frac_terms(Q):
    return [(Fr(int(coef.p), int(coef.q)), int(m[0])) for m, coef in Q.terms()]

def q_box_ok(Q, strict=False):
    """Q(v) >= 0 (or > 0) on [VLO, VHI]; exact. Returns (ok, method)."""
    if Q.is_zero:
        return not strict, "zero"
    ts = v_frac_terms(Q)
    if not Q.free_symbols:
        val = ts[0][0]
        return (val > 0 if strict else val >= 0), "const"
    deg = max(pv for _, pv in ts)
    assert deg <= PMAX, "v-degree %d exceeds precomputed powers" % deg
    q0 = sum((coef * VLOP[pv] for coef, pv in ts), Fr(0))
    mag = sum((abs(coef) * pv * VHIP[pv - 1] * DV for coef, pv in ts if pv >= 1), Fr(0))
    if (q0 > 0 and q0 - mag > 0) if strict else (q0 >= 0 and q0 - mag >= 0):
        return True, "magnitude"
    a = [Fr(0)] * (deg + 1)
    for coef, pv in ts:
        a[pv] = coef
    b = [Fr(0)] * (deg + 1)
    for i in range(deg + 1):
        if a[i] == 0:
            continue
        for j in range(i + 1):
            b[j] += a[i] * Fr(math.comb(i, j)) * VLOP[i - j] * (DV ** j)
    if all(bb >= 0 for bb in b) and (b[0] > 0 if strict else b[0] >= 0):
        return True, "taylor"
    try:
        nroots = sp.polys.polytools.count_roots(Q.as_expr(), SR(VLO), SR(VHI))
        if nroots == 0:
            ok = q0 > 0 if strict else q0 >= 0
            if ok:
                return True, "sturm"
    except Exception as ex:
        print("  sturm error: %r" % ex, flush=True)
    return False, "none"

def prove2(name, P, strict=False, extra=""):
    t_ = time.time()
    P = P_(P)
    b_list = shift_y(dcoeffs(P), 28)
    meth_summary = {}
    ok = True
    nchk = 0
    for j, q in enumerate(b_list):
        if q.is_zero:
            continue
        qok, meth = q_box_ok(q, strict=(strict and j == 0))
        nchk += 1
        meth_summary[meth] = meth_summary.get(meth, 0) + 1
        if not qok:
            ok = False
            print("  coeff y^%d FAILS on box (method %s)" % (j, meth), flush=True)
            break
    gate(name, ok,
         "deg(d=%d,v=%d) coeffs checked %d: %s (%.0fs) %s" %
         (P.degree(d), P.degree(v), nchk, dict(sorted(meth_summary.items())), time.time() - t_, extra))
    return ok

# ================= gates =================
print("\n-- factor positivity (strict) --", flush=True)
basic = [d, c, d - 2, v, 2 * v, XN, ULN, ALN, BLN, P1N, P2N, BLPC,
         UW1, XW1, AB1, BB1, UW2, XW2, AB2, BB2, UW3, XW3, AB3, BB3,
         ULN + 4 * v, ALN - 2 * v * c, BLN - 2 * v * c, XN - 2 * v * (3 * d + 1),
         (d - 2) * XW1 - 2 * v * d * (d - 1),
         (d - 2) * XW3 - 2 * v * d * (d - 1)]
seen = set()
for f in basic:
    k = sp.sstr(sp.expand(f))
    if k in seen:
        continue
    seen.add(k)
    prove2("factor>0:" + k[:60], P_(f), strict=True)

# E0/E1a/E1b: elementary exact-Fraction gates
gate("E0:Clp<4 (A' valid: 4/d >= (Cl+KE/d^8)/d for d>=28)", Clp < Fr(4),
     "Clp=393/100+KE/28^8=%s < 4" % ("TRUE" if Clp < 4 else "FALSE"))
gate("E1a:c01+KE/28^8<3/5 (B1 region kills exceptions)", c01 + KEr / 28 ** 8 < W2num,
     "c01=%s: %s < 3/5" % (c01, "TRUE" if c01 + KEr / 28 ** 8 < W2num else "FALSE"))
gate("E1b:c02+KE/28^8<3/5 (B2 region nonempty)", c02 + KEr / 28 ** 8 < W2num,
     "c02=%s: %s < 3/5" % (c02, "TRUE" if c02 + KEr / 28 ** 8 < W2num else "FALSE"))
gate("E2a:c02+KE/28^8<W3num (B3->B2 handoff: no gap)", c02 + KEr / 28 ** 8 < W3num,
     "c02=%s: %s < W3num=47/100" % (c02, "TRUE" if c02 + KEr / 28 ** 8 < W3num else "FALSE"))
gate("E2b:c03+KE/28^8<W3num (B3 region nonempty)", c03 + KEr / 28 ** 8 < W3num,
     "c03=%s: %s < W3num=47/100" % (c03, "TRUE" if c03 + KEr / 28 ** 8 < W3num else "FALSE"))

print("\n-- Gm0 (M' <= 0 on tier-1 window) --", flush=True)
prove2("Gm0:sup M' <= Gm0UB <= 0", -Gm0UB.num,
       extra="den {ALN,BLN,AB1,BB1,3} all factor-gated > 0")

print("\n-- delta^- gates --", flush=True)
prove2("Gd0m1:delta^-_1 >= 0 (NLw1-DLw1)", NLw1 - DLw1)
prove2("Gd0m2:delta^-_2 >= 0 (NLw2-DLw2)", NLw2 - DLw2)
prove2("Gd0m3:delta^-_3 >= 0 (NLw3-DLw3)", NLw3 - DLw3)
prove2("Gd1bm1:d*delta^-_1 <= 7/10", 7 * DLw1 - 10 * d * NLw1 + 10 * d * DLw1)
prove2("Gd1bm2:d*delta^-_2 <= 7/10", 7 * DLw2 - 10 * d * NLw2 + 10 * d * DLw2)
prove2("Gd1bm3:d*delta^-_3 <= 7/10", 7 * DLw3 - 10 * d * NLw3 + 10 * d * DLw3)

def dcoeff_v(P, k):
    return sp.Poly(sum((coef * v ** int(m[1]) for m, coef in P.terms() if int(m[0]) == k), sp.Integer(0)), v)

for (nm, NLw, DLw) in [("G1cm1", NLw1, DLw1), ("G1cm2", NLw2, DLw2), ("G1cm3", NLw3, DLw3)]:
    kdeg = (NLw - DLw).degree(d)
    c_k = dcoeff_v(NLw - DLw, kdeg)
    c_k1 = dcoeff_v(DLw, kdeg + 1)
    idok = sp.expand(4 * v * c_k.as_expr() - (2 * v + 1) * c_k1.as_expr()) == 0
    gate("%s:lim d*delta^- = (2v+1)/(4v) [identity]" % nm, idok,
         "deg(Nd)=%d, deg(DLw)=%d; exact symbolic 4v*c_k==(2v+1)*c_k1" % (kdeg, DLw.degree(d)))

print("\n-- main gates --", flush=True)
prove2("Gmain1:d*R3m1 >= -c01 (c01=%s)" % c01, SR(c01) * DR1 + d * NR1)
prove2("Gmain2:d*R3m2 >= -c02 (c02=%s)" % c02, SR(c02) * DR2 + d * NR2)
prove2("Gmain3:d*R3m3 >= -c03 (c03=%s)" % c03, SR(c03) * DR3 + d * NR3)

# ================= sample dumps for independent verification =================
samples = []
for (dd, vv) in [(28, VLO), (28, VHI), (29, VLO), (60, Fr(1, 3) * VLO + Fr(2, 3) * VHI),
                 (100, VHI), (281, VLO), (1000, VLO), (1000, VHI), (5000, VLO)]:
    l1 = rf_eval_fast(Llow1, dd, vv)
    r1 = rf_eval_fast(R3m1, dd, vv)
    l2 = rf_eval_fast(Llow2, dd, vv)
    r2 = rf_eval_fast(R3m2, dd, vv)
    l3 = rf_eval_fast(Llow3, dd, vv)
    r3 = rf_eval_fast(R3m3, dd, vv)
    samples.append({"d": dd,
                    "v": [str(vv.numerator), str(vv.denominator)],
                    "Llow1": [str(l1.numerator), str(l1.denominator)],
                    "R3m1": [str(r1.numerator), str(r1.denominator)],
                    "Llow2": [str(l2.numerator), str(l2.denominator)],
                    "R3m2": [str(r2.numerator), str(r2.denominator)],
                    "Llow3": [str(l3.numerator), str(l3.denominator)],
                    "R3m3": [str(r3.numerator), str(r3.denominator)]})
    print("sample d=%d: Llow1=%.10f R3m1=%.10f | Llow2=%.10f R3m2=%.10f | Llow3=%.10f R3m3=%.10f" %
          (dd, float(l1), float(r1), float(l2), float(r2), float(l3), float(r3)), flush=True)

npass = sum(1 for g in GATES if g["pass"])
print("\ngates: %d/%d PASS  (%.0fs)" % (npass, len(GATES), time.time() - T0), flush=True)

out = {
    "theorem": "EXC-2",
    "constants": {
        "c01": [c01.numerator, c01.denominator],
        "c02": [c02.numerator, c02.denominator],
        "c03": [c03.numerator, c03.denominator],
        "c0m": [c03.numerator, c03.denominator],
        "W1num": [W1num.numerator, W1num.denominator],
        "W2num": [W2num.numerator, W2num.denominator],
        "W3num": [W3num.numerator, W3num.denominator],
        "Cl": [Cl.numerator, Cl.denominator],
        "Clp": [Clp.numerator, Clp.denominator],
        "KE": [KEr.numerator, KEr.denominator],
        "e_lo100": [E_LOr.numerator, E_LOr.denominator],
        "e_hi100": [E_HIr.numerator, E_HIr.denominator],
        "VLO": [VLO.numerator, VLO.denominator],
        "VHI": [VHI.numerator, VHI.denominator],
    },
    "scan": {
        "sup_m_d_R3m1": str(sup1), "arg1_d": arg1[0],
        "sup_m_d_R3m2": str(sup2), "arg2_d": arg2[0],
        "sup_m_d_R3m3": str(sup3), "arg3_d": arg3[0],
        "sup_d_delta1": str(supdl1), "sup_d_delta2": str(supdl2),
        "sup_d_delta3": str(supdl3),
        "scan_points": len(DSCAN) * len(VGRID),
    },
    "samples": samples,
    "gates": GATES,
    "all_pass": npass == len(GATES),
}
json.dump(out, open(os.path.join(here, "..", "output", "constants_excminus2.json"), "w"), indent=1)
print("wrote constants_excminus2.json", flush=True)
