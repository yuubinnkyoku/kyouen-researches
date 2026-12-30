#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""excplus_derive.py — Theorem EXC+ (Exc+ = empty): t_d(d) <= ceil(x(d)) for ALL d >= 28.

THEOREM EXC+ (universal, unconditional upper one-sided closure):
  e = TRUE Euler number, v := e-1, beta(v) = (1+3v-6v^2)/(2v), x(d) = 2(e-1)d + beta(e),
  t_d(d) := min{t >= 3 : I_d(t) < 0}  (K8118 diagonal axis, same normalization),
  E(d) := t_d(d) - x(d),  s(d) := ceil(x(d)) - x(d) = 1 - {x(d)} in (0,1).
  Then for ALL integers d >= 28:
      t_d(d) <= ceil(x(d)),   i.e.   E(d) < 1 unconditionally.
  Equivalently Exc+ = {d : t_d = floor(x)+2} = EMPTY: the E>1 exception type never
  occurs; every exception is E<0 type (t_d = floor(x)).  This closes the upper
  fringe of Theorem EW (K8135) — its (4) says t_d = floor(x)+2 => {x} >= 1-(C_u+KE/d^8)/d,
  and the new chain shows the complementary region never produces floor(x)+2 either.

PROOF STRUCTURE (3 cases on s = 1-{x} in (0,1)):
  [A] s > 2/d:  {x} < 1 - 2/d <= 1 - (C_u+KE/d^8)/d  (elementary: C_u+KE/d^8 < 2, see gate E1)
      => by EW(4) contrapositive + EW(1) (K8135): t_d <= floor(x)+1 = ceil(x).   [cite]
  [B] s <= 2/d: t* := ceil(x) in [x, x+2/d].  Region-B chain (THIS KIT, v = v_true):
      f_d(t*) = 2B(t*)(R(t*)-1) - (t*-1) - eps
       <= 2*B(x+W)*inner3 - (x-1) - s - eps        [B increasing, t* <= x+W, -(t*-1) exact]
       =  R3+ - s - eps  <=  -c0/d - s - eps < 0    [gate Gmain: d*R3+ <= -c0 < 0]
      => (T) (K8098): t_d <= t* = ceil(x).
  where W = 2/d,
      Lbar3 = pA + pB + W*RBsup + Em3   (upper bound of log R on the model window,
             slack Theta(d^-3): all EU-chain O(1/d^2) losses removed),
      delta3 = Lbar3 - 1,   inner3 = v + (1+v)*(delta3 + delta3^2/(2(1-delta3)))
             [e^delta <= 1+delta+delta^2/(2(1-delta)) for delta in [0,1) (gated: Gd0, Gd); e = 1+v_true EXACT],
      R3+ = 2*B(x+W)*inner3 - (x-1),   c0 sized (gate-verified).

  The log R bound (sandwich), for t in [x, x+W], u = t-1 in [u_lo, u_lo+W], u_lo = x-1:
      log R(t) = M(u) + rho(t)   [EXACT: Euler-midpoint decomposition]
      M(u)  = c*log(b(u)/a(u)) + Phi(b(u)) - Phi(a(u)),
      b(u) = c*u+1/2, a(u) = (d-2)u-1/2, Phi(m) = (m+c)log(1+c/m) - c,
      rho(t) = R1 - R2 (midpoint-EM remainders of the two log-sums).
      M(u*) <= M(u_lo) + W * sup M'          [MVT]
      sup M' <= RBsup  [M'(u) = c*log(1+c/b) - (d-2)*log(1+c/a) (exact); termwise
              Taylor bounds log(1+z) <= z-z^2/2+z^3/3, log(1+z) >= z-z^2/2+z^3/3-z^4/4,
              each term's sup over the window at its monotone endpoint (a,b increasing)]
      M(u_lo) <= pA + pB   [same piece lemmas as EU (K8134 §4): S4+xtail, log1p_hi,
              logm1_hi, Phi_hi/Phi_lo; identity b/a = (c/(c-1))(1+1/P1)/(1-1/P2)]
      rho(t*) <= Em3 = c/(24 b_lo^2)   [per-k Lagrange bound
              R_k = log k - int_{k-1/2}^{k+1/2} log in [1/(24(k+1/2)^2), 1/(24(k-1/2)^2)]]
  All piece lemmas are elementary (hand proofs in README §L); the only cited
  machinery is (N) normalization + (T) closure (K8098/K8118) and EW(1)/(4) (K8135).

GATES (bivariate, exact, all-PASS required):
  factor>0 x18 (strict), E1 (C_u+KE/d^8 < 2), Gd0 (delta3 >= 0), Gd (delta3 < 1, strict),
  Gd1b (d*delta3 <= 7/10), G1c3 (lim d*delta3 = (2v+1)/(4v) symbolic identity),
  Gmain (d*R3+ <= -c0 on {d>=28} x box).
  Method (identical to caps-boxuniform kit): d = 28+y, per-coefficient v-box check
  via magnitude -> Taylor -> Sturm, all exact rationals.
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
Cu = Fr(187, 100)
print("box: VLO=%.30f  DV~%.3e  KE=%.12f" % (float(VLO), float(DV), float(KEr)), flush=True)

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
ATN = d * ALN + 4 * v * (d - 2)                 # a_top = ATN/(2vd) = a_lo + (d-2)*2/d
BTN = d * BLN + 4 * v * (d - 1)                 # b_top = BTN/(2vd)
P1N = (d - 1) * ULN                             # P1 = 2c*u_lo = P1N/v
P2N = (d - 2) * ULN                             # P2 = 2(d-2)u_lo = P2N/v
P2Nm = P2N - v                                  # P2 - 1 = P2Nm/v
XWd = d * XN + 4 * v                            # x + W = XWd/(2vd),  W = 2/d
UWd = d * ULN + 4 * v                           # x + W - 1 = UWd/(2vd)

# ================= pieces =================
S4 = RF(12 * c**3 + 6 * c**2 + 4 * c + 3, [c, c, c, c, 12])       # sum_{k<=4} 1/(k c^k)
xtail = RF(1, [c, c, c, c, d - 2, 5])                              # (1/c)^5/(5(1-1/c))
log1p_hi = RF(6 * P1N**2 * v - 3 * P1N * v**2 + 2 * v**3, [P1N, P1N, P1N, 6])
logm1_hi = RF((2 * P2N - v) * v, [P2N, P2Nm, 2])
pA = RF(c).mul(S4.add(xtail).add(log1p_hi).add(logm1_hi))

def Phi_hi_rf(MI, DIv):
    N = (30 * c**2 * MI**4 - 10 * c**3 * MI**3 * DIv + 5 * c**4 * MI**2 * DIv**2
         + 3 * c**5 * MI * DIv**3 + 12 * c**6 * DIv**4)
    return RF(DIv * N, [MI, MI, MI, MI, MI, 60])

def Phi_lo_rf(MI, DIv):
    N = (30 * c**2 * MI**4 - 10 * c**3 * MI**3 * DIv + 5 * c**4 * MI**2 * DIv**2
         - 15 * c**5 * MI * DIv**3 / 2)
    return RF(DIv * N, [MI, MI, MI, MI, MI, 60])

pB = Phi_hi_rf(BLN, 2 * v).sub(Phi_lo_rf(ALN, 2 * v))

# RBsup: sup over the model window of M'(u) = c*log(1+c/b(u)) - (d-2)*log(1+c/a(u)),
# termwise Taylor with per-term monotone-endpoint evaluation (a,b increasing in u):
#   c*log(1+z_b) <= z_b - z_b^2/2 + z_b^3/3        (z_b = c/b, alternating)
#   -(d-2)*log(1+z_a) <= -(z_a - z_a^2/2 + z_a^3/3 - z_a^4/4)   (lower bound of log)
# term sups: c^k/b^j decreasing in u -> u_lo;  -c^k/a^j increasing -> u_top.
T1 = RF(2 * v * c**2, [BLN])                       # c^2/b_lo
T2 = RF(-2 * v**2 * d**2 * c**3, [BTN, BTN])       # -c^3/(2 b_top^2)
T3 = RF(8 * v**3 * c**4, [BLN, BLN, BLN, 3])        # c^4/(3 b_lo^3)
T4 = RF(-2 * v * d * c * (d - 2), [ATN])            # -c(d-2)/a_top
T5 = RF(2 * v**2 * (d - 2) * c**2, [ALN, ALN])     # (d-2)c^2/(2 a_lo^2)
T6 = RF(-8 * v**3 * d**3 * (d - 2) * c**3, [ATN, ATN, ATN, 3])   # -(d-2)c^3/(3 a_top^3)
T7 = RF(4 * v**4 * (d - 2) * c**4, [ALN, ALN, ALN, ALN])         # (d-2)c^4/(4 a_lo^4)
RBsup = T1.add(T2).add(T3).add(T4).add(T5).add(T6).add(T7)
WRB = RBsup.mul(RF(2, [d]))                        # W*RBsup, W = 2/d
Em3 = RF(c * v**2, [BLN, BLN, 6])                  # c/(24 b_lo^2)

Lbar3 = pA.add(pB).add(WRB).add(Em3)
NL3, DL3 = Lbar3.num, Lbar3.denprod()
print("deg NL3=(d:%d,v:%d) DL3=(d:%d,v:%d) (%.0fs)" %
      (NL3.degree(d), NL3.degree(v), DL3.degree(d), DL3.degree(v), time.time() - T0), flush=True)

# delta3 = Lbar3 - 1;  delta3^2/(2(1-delta3)) = Nd^2 / (2*Dd*(Dd-Nd))
delta3 = RF(NL3 - DL3, Lbar3.den)
DNm = 2 * DL3 - NL3                                # = Dd*(1-delta3) > 0 <=> delta3 < 1
den2 = dict(Lbar3.den)
den2[sp.sstr(P_(DNm))] = (P_(DNm), 1)
den2[sp.sstr(constp(2))] = (constp(2), 1)
delta2 = RF((NL3 - DL3) ** 2, den2)
inner3 = RF(v).add(RF(1 + v).mul(delta3.add(delta2)))
BW = RF((d - 2) * UWd, [XWd])                      # B(x+W) = (d-2)(x+W-1)/(x+W)
XM1 = RF(ULN, [2 * v])                              # x - 1
R3p = RF(2).mul(BW).mul(inner3).sub(XM1)
NR3, DR3 = R3p.num, R3p.denprod()
print("deg NR3=(d:%d,v:%d) DR3=(d:%d,v:%d) (%.0fs)" %
      (NR3.degree(d), NR3.degree(v), DR3.degree(d), DR3.degree(v), time.time() - T0), flush=True)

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

# ================= sizing scan (float, PIECEWISE: no big-poly overflow) =================
def chain_valf(dd, vv):
    """Evaluate the chain from its small pieces (float) — mirrors the verifier's
    independent implementation. All piece RFs have d-degree <= ~15, no overflow."""
    L3 = (rf_evalf(pA, dd, vv) + rf_evalf(pB, dd, vv)
          + rf_evalf(WRB, dd, vv) + rf_evalf(Em3, dd, vv))
    dl3 = L3 - 1.0
    inner = vv + (1.0 + vv) * (dl3 + dl3 ** 2 / (2.0 * (1.0 - dl3)))
    BWf = rf_evalf(BW, dd, vv)
    xm1 = rf_evalf(XM1, dd, vv)
    return L3, 2.0 * BWf * inner - xm1

DSCAN = list(range(28, 301)) + list(range(305, 1001, 5)) + [2000, 5000, 10000]
VGRID = [float(VLO), float(VLO) + float(DV) / 3, float(VLO) + float(DV) / 2,
         float(VLO) + 2 * float(DV) / 3, float(VHI)]
print("scanning %d x %d points (float, piecewise)..." % (len(DSCAN), len(VGRID)), flush=True)
t_ = time.time()
sup_dR = -1e30; argp = None
sup_ddl = -1e30; argdl = None
for dd in DSCAN:
    for vv in VGRID:
        L3, R3v = chain_valf(dd, vv)
        val = dd * R3v
        if val > sup_dR:
            sup_dR, argp = val, (dd, vv)
        val2 = dd * (L3 - 1.0)
        if val2 > sup_ddl:
            sup_ddl, argdl = val2, (dd, vv)
print("sup d*R3+ = %.8f at d=%d (%.0fs)" % (sup_dR, argp[0], time.time() - t_), flush=True)
print("sup d*delta3 = %.8f at d=%d" % (sup_ddl, argdl[0]), flush=True)

c0 = Fr(-math.floor(-sup_dR * 100) - 1, 100) if False else Fr(math.floor(-sup_dR * 100) - 1, 100)
K3 = Fr(7, 10)
print("c0 = %s (%.4f)   K3 = %s" % (c0, float(c0), K3), flush=True)

# ================= bivariate gate machinery (identical to caps-boxuniform kit) =================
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

# precompute exact box powers once (VLO^k, VHI^k for k <= 160)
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
    # (a) Taylor fast path at VLO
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
    # (c) Sturm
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
basic = [d, c, d - 2, v, 2 * v, XN, ULN, ALN, BLN, ATN, BTN, P1N, P2N, P2Nm, XWd, UWd,
         ALN - 2 * v * c, BLN - 2 * v * c, XN - 2 * v * (3 * d + 1)]
seen = set()
for f in basic:
    k = sp.sstr(sp.expand(f))
    if k in seen:
        continue
    seen.add(k)
    prove2("factor>0:" + k[:60], P_(f), strict=True)

# E1: C_u + KE/d^8 < 2 for all d >= 28  (elementary, exact):
#   KE < 120*(2+2*VHI)*(567/566)^6*(28/27)^5/27^5*... — direct: KE < 4 (VHI<2 etc.)
#   checked exactly: 187/100 + KE/28^8 < 2.
e1_ok = (Cu + KEr / 28 ** 8) < Fr(2)
gate("E1:Cu+KE/28^8<2 (EW(4) applies on s>2/d)", e1_ok,
     "187/100+KE/28^8=%s < 2 => (C_u+KE/d^8)/d < 2/d for d>=28" % (Cu + KEr / Fr(28 ** 8)))

print("\n-- delta3 gates --", flush=True)
# Gd0: delta3 >= 0 — REQUIRED by the e^delta lemma (valid for delta in [0,1) only;
# for delta < 0 the quadratic bound fails: delta^2/(2(1-delta)) < delta^2/2).
prove2("Gd0:delta3>=0 (NL3-DL3)", NL3 - DL3)
prove2("Gd:delta3<1 (2DL3-NL3>0, strict)", DNm, strict=True)
prove2("Gd1b:d*delta3<=7/10", 7 * DL3 - 10 * d * NL3 + 10 * d * DL3)

# G1c3: lim d*delta3 = (2v+1)/(4v) — symbolic identity (structural check, not needed by Gmain)
def dcoeff_v(P, k):
    for m, coef in P.terms():
        if int(m[0]) == k:
            pass
    return sp.Poly(sum((coef * v ** int(m[1]) for m, coef in P.terms() if int(m[0]) == k), sp.Integer(0)), v)

kdeg = (NL3 - DL3).degree(d)
c_k = dcoeff_v(NL3 - DL3, kdeg)
c_k1 = dcoeff_v(DL3, kdeg + 1)
idok = sp.expand(4 * v * c_k.as_expr() - (2 * v + 1) * c_k1.as_expr()) == 0
gate("G1c3:lim d*delta3=(2v+1)/(4v) [identity]", idok,
     "deg(Nd)=%d, deg(DL3)=%d; exact symbolic 4v*c_k==(2v+1)*c_k1" % (kdeg, DL3.degree(d)))

print("\n-- main gate --", flush=True)
prove2("Gmain:d*R3+ <= -c0 (c0=%s)" % c0, -(SR(c0) * DR3 + d * NR3))

# ================= sample dumps for independent verification =================
samples = []
for (dd, vv) in [(28, VLO), (28, VHI), (29, VLO), (60, Fr(1, 3) * VLO + Fr(2, 3) * VHI),
                 (100, VHI), (281, VLO), (1000, VLO), (1000, VHI), (5000, VLO)]:
    lb = rf_eval(Lbar3, dd, vv)
    rp = rf_eval(R3p, dd, vv)
    samples.append({"d": dd,
                    "v": [str(vv.numerator), str(vv.denominator)],
                    "Lbar3": [str(lb.numerator), str(lb.denominator)],
                    "R3plus": [str(rp.numerator), str(rp.denominator)]})
    print("sample d=%d: Lbar3=%.10f R3+=%.10f" % (dd, float(lb), float(rp)), flush=True)

npass = sum(1 for g in GATES if g["pass"])
print("\ngates: %d/%d PASS  (%.0fs)" % (npass, len(GATES), time.time() - T0), flush=True)

out = {
    "theorem": "EXC+",
    "constants": {
        "c0": [c0.numerator, c0.denominator],
        "K3": [K3.numerator, K3.denominator],
        "W_num_over_d": 2,
        "Cu": [Cu.numerator, Cu.denominator],
        "KE": [KEr.numerator, KEr.denominator],
        "e_lo100": [E_LOr.numerator, E_LOr.denominator],
        "e_hi100": [E_HIr.numerator, E_HIr.denominator],
        "VLO": [VLO.numerator, VLO.denominator],
        "VHI": [VHI.numerator, VHI.denominator],
    },
    "scan": {
        "sup_d_R3plus": str(sup_dR), "arg_d": argp[0],
        "sup_d_delta3": str(sup_ddl), "argd_d": argdl[0],
        "scan_points": len(DSCAN) * len(VGRID),
    },
    "samples": samples,
    "gates": GATES,
    "all_pass": npass == len(GATES),
}
json.dump(out, open(os.path.join(here, "..", "output", "constants_excplus.json"), "w"), indent=1)
print("wrote constants_excplus.json", flush=True)
