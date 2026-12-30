#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""boxuniform_derive.py — Theorem EU (box-uniform exact-coefficient window for t_d(d)).

THEOREM EU (universal, constructive; box-uniform upgrade of K8128/K8130):
  Let v = e-1 with e the TRUE Euler number, and let the rational box
      [VLO, VHI] = [S_100 - 1, S_100 + 102/(101*101!) - 1]   (S_100 = sum_{k<=100} 1/k!)
  contain v (machine gate: e in (S_400, S_400+tailb(400)) subset (S_100, e_hi(100))).
  With A(v) = 2v, beta(v) = (1+3v-6v^2)/(2v)  [= beta(e) at e = 1+v], x(d,v) = A(v)*d + beta(v),
  and constants K, kappa = 14K/(28-K), C_u, C_l, KE = 120(2+2*VHI)(567/566)^6(28/27)^5/3^5,
  C = max(C_u, C_l + 2*KE/28^7), d0(eps) = max(28, floor(C/eps)+1)  (auto-sized, gate-verified):
  for all eps in (0,1] and ALL integers d >= d0(eps):
      floor(x(d,v_true) - eps) < t_d(d) <= ceil(x(d,v_true) + eps),
  i.e.  t_d(d) - 2(e-1)d - beta(e) in (-1-eps, 1+eps]   for ALL d >= d0(eps)
  (no D(eps) ceiling — this removes the range restriction of Theorem EC, K8130).

Proof chain: identical to Theorem BETA (K8128) with the window center replaced by the
single exact center x(d,v) and every gate polynomial promoted from a univariate
polynomial in d to a bivariate polynomial in (d, v), proven nonnegative on the whole
domain {d >= 28} x [VLO, VHI] by the y-shift + per-coefficient box check below.
Since the true v lies in the box (E1), every gate holds at the true constants.
The inner terms of the (U)/(L) links use the BOX VARIABLE v as their constant part:
  (U) e^Lbar - 1 = (1+v)*e^delta - 1 <= v + (1+VHI)*(1+kap/d)*delta
      [e = 1+v exactly at v = v_true; e^delta <= 1+(1+kap/d)*delta for delta <= K/d
       (kappa lemma, gate G2k); coefficient inflated to 1+VHI >= e]
  (L) e^Llow - 1 = (1+v)*e^(Llow-1) - 1 >= v + (1+VLO)*(Llow-1)
      [e^x >= 1+x; coefficient deflated to 1+VLO <= e; valid for any sign of Llow-1]
This v-matching is what cancels the leading-d term of R+ = 2*Bbar*inner - (x-1) and
R- = 2*Blo*inner_l - (x-1) at EVERY v of the box, making G3/G4 provable for all d >= 28
and removing the D(eps) range restriction of Theorem EC (K8130).

Gate method (bivariate, exact):
  P(d,v) >= 0 on {d>=28} x [VLO,VHI]:
    substitute d = 28+y  ->  P = sum_i q_i(v) * y^i  (y >= 0),
    check each q_i(v) >= 0 on [VLO,VHI]:
      (b) magnitude fast path: q_i(VLO) >= 0 and
          sum_k |c_k| * k * VHI^(k-1) * DV <= q_i(VLO)  (exact rationals);
      (a) Taylor fast path: all coefficients of q_i(VLO + w*DV) in w are >= 0;
      (c) Sturm: count_roots(q_i, VLO, VHI) == 0 and q_i(VLO) >= 0.
  Strict positivity (factors): same with > 0 on the y^0 coefficient.
All arithmetic is exact (Fraction / sympy Rational). No floats enter any gate.
"""
import json, math, sys, time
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
    """coerce to sympy Poly in (d, v)"""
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
print("box: VLO=%.30f VHI-VLO ~ %.3e" % (float(VLO), float(DV)), flush=True)
print("KE=%.12f" % float(KEr), flush=True)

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

# ================= primitive positive polys (gated below) =================
c = d - 1
XN = 4 * v**2 * d + 3 * v - 6 * v**2 + 1            # x = XN/(2v)
A0N = (d - 2) * XN - v                              # a0 = A0N/(2v), a0 = (d-2)x - 1/2
B0N = (d - 1) * XN + v                              # b0 = B0N/(2v), b0 = c*x + 1/2
P1N = (d - 1) * XN                                  # P1 = 2cu = P1N/v
P2N = (d - 2) * XN                                  # P2 = 2(d-2)u = P2N/v
P2Nm = P2N - v                                      # P2 - 1 = P2Nm/v
T1N = XN + 4 * v                                    # x + 2 = T1N/(2v)
U1N = XN - 4 * v                                    # u1 = x - 2 = U1N/(2v)
A1N = (d - 2) * U1N - v                             # a1 = A1N/(2v)
B1N = (d - 1) * U1N + v                             # b1 = B1N/(2v)
Q1N = (d - 1) * U1N                                 # Q1p = 2c*u1 = Q1N/v
Q2N = (d - 2) * U1N                                 # Q2p = 2(d-2)u1 = Q2N/v

# ================= upper side =================
S4 = RF(12 * c**3 + 6 * c**2 + 4 * c + 3, [c, c, c, c, 12])     # sum_{k=1..4} 1/(k c^k)
xtail = RF(1, [c, c, c, c, d - 2, 5])                            # (1/c)^5/(5(1-1/c))
# log(1+1/P1) <= (6P1^2-3P1+2)/(6P1^3) with P1 = P1N/v
log1p_hi = RF(6 * P1N**2 * v - 3 * P1N * v**2 + 2 * v**3, [P1N, P1N, P1N, 6])
# -log(1-1/P2) <= (2P2-1)/(2P2(P2-1)) with P2 = P2N/v, P2-1 = P2Nm/v
logm1_hi = RF((2 * P2N - v) * v, [P2N, P2Nm, 2])
pA_hi = RF(c).mul(S4.add(xtail).add(log1p_hi).add(logm1_hi))

def Phi_hi_rf(MI, DIv):
    # Phi_hi(m) = (30c^2 m^4 - 10c^3 m^3 + 5c^4 m^2 + 3c^5 m + 12c^6)/(60 m^5), m = MI/DIv
    N = (30 * c**2 * MI**4 - 10 * c**3 * MI**3 * DIv + 5 * c**4 * MI**2 * DIv**2
         + 3 * c**5 * MI * DIv**3 + 12 * c**6 * DIv**4)
    return RF(DIv * N, [MI, MI, MI, MI, MI, 60])

def Phi_lo_rf(MI, DIv):
    # Phi_lo(m) = (30c^2 m^4 - 10c^3 m^3 + 5c^4 m^2 - (15/2)c^5 m)/(60 m^5)  [verified K8128 form]
    N = (30 * c**2 * MI**4 - 10 * c**3 * MI**3 * DIv + 5 * c**4 * MI**2 * DIv**2
         - 15 * c**5 * MI * DIv**3 / 2)
    return RF(DIv * N, [MI, MI, MI, MI, MI, 60])

pB_hi = Phi_hi_rf(B0N, 2 * v).sub(Phi_lo_rf(A0N, 2 * v))
VdtA = RF(2 * v**2 * c * (2 * d - 3), [A0N, B0N])               # c(2d-3)/(2 a0 b0), exact
VdtB = RF(8 * v**2 * (d - 2) * (XN + v) * c**2, [A0N, A0N, A0N]).add(
         RF(2 * v**2 * c**2, [B0N, B0N]))                        # (d-2)(2u+1)c^2/a0^3 + c^2/(2b0^2)
Emax = RF(T1N * c * (A0N + c * v) * v, [A0N, A0N, A0N, 6])       # (x+2)c(2a0+c)/(24a0^3)
Lbar = pA_hi.add(pB_hi).add(VdtA).add(VdtB).add(Emax)
NL, DL = Lbar.num, Lbar.denprod()
print("deg NL=(d:%d,v:%d) DL=(d:%d,v:%d) (%.0fs)" % (NL.degree(d), NL.degree(v), DL.degree(d), DL.degree(v), time.time() - T0), flush=True)

# ================= G1c: delta1 identity (exact, symbolic) =================
# lim_{d->inf} d*delta(d,v) = (2v+1)/(4v) as an identity of rational functions:
# delta = (NL-DL)/DL with deg_d(NL-DL) = 32, deg_d(DL) = 33, so the limit is
# c32/c33 (coefficients of d^32 in NL-DL and of d^33 in DL, as v-polys).
def dcoeff_v(P, k):
    """coefficient of d^k in Poly(d,v), as Poly(v)."""
    return sp.Poly(P.as_expr().coeff(d, k), v) if P.degree(d) >= k else sp.Poly(0, v)

c32 = dcoeff_v(NL - DL, 32)
c33 = dcoeff_v(DL, 33)
_id_ok = sp.expand(4 * v * c32.as_expr() - (2 * v + 1) * c33.as_expr()) == 0
gate("G1c:lim d*delta = (2v+1)/(4v) [identity]", _id_ok,
     "exact symbolic check: 4v*c32 == (2v+1)*c33; makes R+(inf)=0, G3 universal in d")
assert _id_ok, "delta1 identity FAILED -- R+ would drift linearly for huge d"

delta = RF(NL - DL, Lbar.den)                                   # Lbar - 1
Bbar = RF((d - 2) * (XN + 2 * v), [T1N])                         # B(x+2) = (d-2)(x+1)/(x+2)

def build_Rplus(kap):
    # inner(d,v) = v + (1+v)*(1+kap/d)*delta.
    # Validity at v = v_true = e-1:  e^Lbar - 1 = e*e^delta - 1 = (1+v_true)*e^delta - 1
    #   <= (1+v_true)*(1+(1+kap/d)*delta) - 1        [e^delta <= 1+(1+kap/d)*delta, delta <= K/d]
    #   =  v_true + (1+v_true)*(1+kap/d)*delta = inner   [e = 1+v_true EXACTLY]
    # Both the constant part AND the delta-coefficient are the BOX VARIABLE:
    # the leading-d term of R+ = 2*Bbar*inner - (x-1) then cancels through the
    # exact identity  lim_{d->inf} d*(Lbar-1) = (2v+1)/(4v)  [gate G1c below;
    # O(1/d) coefficient of log R at t ~ x = 2vd: 1/(2t)+1/(2c); every piece slack
    # and every Vdt/Emax term is O(1/d^2) or smaller, so Lbar's 1/d-coefficient
    # equals log R's exactly]:
    #   R+(inf,v) = -(4v+beta(v)) + 2(1+v)*(2v+1)/(4v)
    #             = -(2v+1)(v+1)/(2v) + (2v+1)(v+1)/(2v) = 0,
    # so d*R+ stays bounded on {d>=28} x box and G3 is provable for ALL d -- no
    # D(eps) ceiling, unlike Theorem EC (K8130), whose fixed-rational inner leaves
    # a 2*d*(e_hi-1-v) ~ 1e-160*d drift that breaks G3 for huge d.
    pk, qk = kap.numerator, kap.denominator
    fac = RF((1 + v) * (qk * d + pk), [qk, d])                    # (1+v)*(1+kap/d)
    inner = RF(v).add(fac.mul(delta))
    return Bbar.mul(RF(2)).mul(inner).sub(RF(XN - 2 * v, [2 * v]))  # 2*Bbar*inner - (x-1)

# ================= lower side =================
log1p_lo = RF((2 * Q1N - v) * v, [Q1N, Q1N, 2])                 # (2Q1p-1)/(2Q1p^2)
inv_Q2 = RF(v, [Q2N])                                            # 1/Q2p
pA_lo = RF(c).mul(S4.add(log1p_lo).add(inv_Q2))
pB_lo = Phi_lo_rf(B1N, 2 * v).sub(Phi_hi_rf(A1N, 2 * v))
VdtA_l = RF(2 * v**2 * c * (2 * d - 3), [A1N, B1N])
VdtB_l = RF(8 * v**2 * (d - 2) * (U1N + v) * c**2, [A1N, A1N, A1N]).add(
          RF(2 * v**2 * c**2, [B1N, B1N]))
Emax_l = RF(XN * c * (A1N + c * v) * v, [A1N, A1N, A1N, 6])      # x*c(2a1+c)/(24a1^3)
Llow = pA_lo.add(pB_lo).sub(VdtA_l).sub(VdtB_l).sub(Emax_l)
NLl, DLl = Llow.num, Llow.denprod()
print("deg NLl=(d:%d,v:%d) DLl=(d:%d,v:%d) (%.0fs)" % (NLl.degree(d), NLl.degree(v), DLl.degree(d), DLl.degree(v), time.time() - T0), flush=True)

# G7b: delta1 identity for the lower side: lim d*(Llow-1) = (2v+1)/(4v).
c29 = dcoeff_v(NLl - DLl, 29)
c30 = dcoeff_v(DLl, 30)
_idl_ok = sp.expand(4 * v * c29.as_expr() - (2 * v + 1) * c30.as_expr()) == 0
gate("G7b:lim d*(Llow-1) = (2v+1)/(4v) [identity]", _idl_ok,
     "exact symbolic check: 4v*c29 == (2v+1)*c30; makes R-(inf)=0, G4 universal in d")
assert _idl_ok, "lower delta1 identity FAILED"

Blo = RF((d - 2) * (XN - 6 * v), [U1N])                         # B(x-2) = (d-2)(x-3)/(x-2)
# inner_l(d,v) = v + (1+v)*(Llow-1).
# Validity at v = v_true = e-1 (NO deflation needed -- e^x >= 1+x is unconditional):
#   e^Llow - 1 = e*e^(Llow-1) - 1 = (1+v_true)*e^(Llow-1) - 1
#     >= (1+v_true)*(1+(Llow-1)) - 1              [e^x >= 1+x, any sign of Llow-1]
#     =  v_true + (1+v_true)*(Llow-1) = inner_l   [e = 1+v_true EXACTLY]
# With the exact box-variable coefficient (1+v), the same delta1 identity
# (gate G7b: lim d*(Llow-1) = (2v+1)/(4v)) makes
#   R-(inf,v) = -(4v+beta(v)) + 2(1+v)*(2v+1)/(4v) = 0  EXACTLY,
# so -d*R- stays bounded and G4 is provable for ALL d (fully universal, no
# eps-range restriction).
inner_l = RF(v).add(RF(1 + v).mul(Llow.sub(RF(1))))
Rminus = Blo.mul(RF(2)).mul(inner_l).sub(RF(XN - 2 * v, [2 * v]))
Nm, Dm = Rminus.num, Rminus.denprod()
print("deg Nm=(d:%d,v:%d) Dm=(d:%d,v:%d) (%.0fs)" % (Nm.degree(d), Nm.degree(v), Dm.degree(d), Dm.degree(v), time.time() - T0), flush=True)

# ================= exact (d,v) scan for constant sizing =================
def poly_terms(P):
    return [(Fr(int(coef.p), int(coef.q)), int(m[0]), int(m[1])) for m, coef in P.terms()]

_tr = {}
def terms_of(P):
    if id(P) not in _tr:
        _tr[id(P)] = poly_terms(P)
    return _tr[id(P)]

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

# float-based sizing scan (constants are rounded UP and re-proven by exact gates;
# if a sized constant is too small the exact gate fails and the bump loop raises it)
def poly_terms_f(P):
    return [(float(coef), int(m[0]), int(m[1])) for m, coef in P.terms()]

_tf = {}
def termsf_of(P):
    if id(P) not in _tf:
        _tf[id(P)] = poly_terms_f(P)
    return _tf[id(P)]

def evf(P, dd, vv):
    return sum(coef * dd ** pd * vv ** pv for coef, pd, pv in termsf_of(P))

def rf_evalf(rf, dd, vv):
    num = evf(rf.num, dd, vv)
    den = 1.0
    for k, (e, cnt) in rf.den.items():
        den *= evf(e, dd, vv) ** cnt
    return num / den

DSCAN = list(range(28, 501)) + list(range(505, 3001, 5)) + [5000, 10000]
VGRID = [float(VLO), float(VLO) + float(DV) / 3, float(VLO) + float(DV) / 2,
         float(VLO) + 2 * float(DV) / 3, float(VHI)]
print("scanning %d x %d points for sizing (float)... (%.0fs)" % (len(DSCAN), len(VGRID), time.time() - T0), flush=True)
t = time.time()
sup_ddelta = -1e30; arg = None
for dd in DSCAN:
    for vv in VGRID:
        val = dd * rf_evalf(delta, dd, vv)
        if val > sup_ddelta:
            sup_ddelta, arg = val, (dd, vv)
print("sup d*delta = %.8f at d=%d (%.0fs)" % (float(sup_ddelta), arg[0], time.time() - t), flush=True)

inf_dRm = -1e30; argm = None
for dd in DSCAN:
    for vv in VGRID:
        val = -dd * rf_evalf(Rminus, dd, vv)
        if val > inf_dRm:
            inf_dRm, argm = val, (dd, vv)
sup_dRm = inf_dRm
print("sup -d*R- = %.8f at d=%d (%.0fs)" % (float(sup_dRm), argm[0], time.time() - t), flush=True)

def kap_of(K):
    return 14 * K / (28 - K)

K = Fr(math.ceil(float(sup_ddelta) * 100) + 2, 100)
print("K seed = %s" % K, flush=True)

# ================= bivariate gate machinery =================
def dcoeffs(P):
    """coefficients a_i(v) of P in d (P = sum a_i d^i); low->high, as Poly(v)."""
    n = P.degree(d)
    out = [sp.Poly(0, v)] * (n + 1)
    for m, coef in P.terms():
        pd, pv = int(m[0]), int(m[1])
        out[pd] = out[pd] + sp.Poly(coef * v ** pv, v)
    return out

def shift_y(a_list, base):
    """shifted coefficients b_j of sum a_i (y+base)^i, low->high in y, as Poly(v)."""
    n = len(a_list) - 1
    b = [sp.Poly(0, v)] * (n + 1)
    for i in range(n + 1):
        if a_list[i].is_zero:
            continue
        ai = a_list[i]
        for j in range(i + 1):
            b[j] = b[j] + ai * sp.Integer(math.comb(i, j) * base ** (i - j))
    return b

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
    q0 = sum((coef * VLO ** pv for coef, pv in ts), Fr(0))
    # (b) magnitude fast path
    mag = sum((abs(coef) * pv * VHI ** (pv - 1) * DV for coef, pv in ts if pv >= 1), Fr(0))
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
            b[j] += a[i] * Fr(math.comb(i, j)) * VLO ** (i - j) * DV ** j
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
    """P(d,v) >= 0 (or > 0) on {d >= 28} x [VLO, VHI]; P: Poly(d,v) or expr."""
    t_ = time.time()
    P = P_(P)
    b_list = shift_y(dcoeffs(P), 28)
    meth_summary = {}
    ok = True
    for j, q in enumerate(b_list):
        if q.is_zero:
            continue
        qok, meth = q_box_ok(q, strict=(strict and j == 0))
        meth_summary[meth] = meth_summary.get(meth, 0) + 1
        if not qok:
            ok = False
            print("  coeff y^%d FAILS on box (method %s)" % (j, meth), flush=True)
            break
    gate(name, ok,
         "deg(d=%d,v=%d) y-shift coeffs: %s (%.0fs) %s" %
         (P.degree(d), P.degree(v), dict(sorted(meth_summary.items())), time.time() - t_, extra))
    return ok

# ================= factor positivity =================
print("\n-- basic factor positivity --", flush=True)
basic = [d, c, d - 2, v, 2 * v, XN, A0N, B0N, P1N, P2N, P2Nm, T1N, U1N, A1N, B1N, Q1N, Q2N,
         3 * A0N - 2 * v * c, 3 * B0N - 2 * v * c, 3 * A1N - 2 * v * c, 3 * B1N - 2 * v * c]
seen = set()
for f in basic:
    k = sp.sstr(sp.expand(f))
    if k in seen:
        continue
    seen.add(k)
    prove2("factor>0:" + k[:60], P_(f), strict=True)

# ================= G1: delta >= 0 =================
print("\n-- delta gates --", flush=True)
prove2("G1:delta>=0 (NL-DL)", NL - DL)

# ================= G1b + G3 loop =================
def g1b_poly(K):
    return SR(K) * DL - d * (NL - DL)

best = None
for attempt in range(12):
    kap = kap_of(K)
    Rplus = build_Rplus(kap)
    Np, Dp = Rplus.num, Rplus.denprod()
    print("deg N+=(d:%d,v:%d) D+=(d:%d,v:%d)" % (Np.degree(d), Np.degree(v), Dp.degree(d), Dp.degree(v)), flush=True)
    sup_dRp = -1e30; argp = None
    t_ = time.time()
    for dd in DSCAN:
        for vv in VGRID:
            val = dd * rf_evalf(Rplus, dd, vv)
            if val > sup_dRp:
                sup_dRp, argp = val, (dd, vv)
    print("K=%s kap=%s: sup d*R+ = %.8f at d=%d (%.0fs)" %
          (K, kap, float(sup_dRp), argp[0], time.time() - t_), flush=True)
    C_u = Fr(math.ceil(float(sup_dRp) * 100) + 2, 100)
    ok1 = prove2("G1b:d*delta<=%s" % K, P_(g1b_poly(K)))
    ok3 = prove2("G3:R+<=Cu/d Cu=%s" % C_u, SR(C_u) * Dp - d * Np)
    if ok1 and ok3:
        best = (K, kap, C_u, Np, Dp)
        break
    if not ok1:
        K = K + Fr(1, 100)
        print("G1b failed -> bump K to %s" % K, flush=True)
    elif not ok3:
        ok3b = None
        for bump in range(10):
            C_u = C_u + Fr(1, 100)
            ok3b = prove2("G3:R+<=Cu/d Cu=%s" % C_u, SR(C_u) * Dp - d * Np)
            if ok3b:
                break
        if ok3b:
            best = (K, kap, C_u, Np, Dp)
            break
        K = K + Fr(1, 100)
        print("G3 still failing -> bump K to %s" % K, flush=True)

assert best is not None, "failed to size K/C_u"
K, kap, C_u, Np, Dp = best

# ================= G4 + G7 =================
print("\n-- lower gates --", flush=True)
C_l = Fr(math.ceil(float(sup_dRm) * 100) + 2, 100)
ok4 = None
for bump in range(12):
    ok4 = prove2("G4:-R-<=Cl/d Cl=%s" % C_l, SR(C_l) * Dm + d * Nm)
    if ok4:
        break
    C_l = C_l + Fr(1, 100)
assert ok4, "failed to size C_l"
prove2("G7:Llow>=1/2 (2NLl-DLl)", 2 * NLl - DLl)

# ================= eps-chain gates =================
print("\n-- eps-chain gates --", flush=True)
prove2("G8a:x>=3d+1", XN - 2 * v * (3 * d + 1))
prove2("G8b:x-2>=3d+1", U1N - 2 * v * (3 * d + 1))
prove2("G8c:567*(3dd-3d-4)>=566*(3dd-3d)", 567 * (3 * d * (d - 1) - 4) - 566 * (3 * d * (d - 1)))
# G8d: 2d+t-3 <= (2+2v)*(567/566)*d for all t <= x+2 on the box
#   <=> 566*(beta(v)-1) <= 2*d*(1+v)  <=>  4*d*v*(1+v) - 566*(1+v-6*v^2) >= 0
prove2("G8d:566*(beta(v)-1)<=2d(1+v)", 4 * d * v * (1 + v) - 566 * (1 + v - 6 * v**2))
prove2("G8e:beta(v)<0 on box (6v^2-3v-1>0)", 6 * v**2 - 3 * v - 1, strict=True)
gate("G8f:K<28 (kappa step)", K < 28, "K=%s" % K)
# kappa lemma (algebraic part): e^delta <= 1+(1+kap/d)*delta for delta in [0,K/d], d>=28.
#   e^delta <= 1+delta+delta^2/(2(1-delta))  [termwise: k! >= 2 for k >= 2]
#   delta^2/(2(1-delta)) <= kap*delta/d  <=>  delta*d <= 2*kap*(1-delta)
#   <= K <= 2*kap*(1-K/28)  [delta <= K/d <= K/28]  = K exactly when kap = 14K/(28-K).
gate("G2k:kappa=14K/(28-K), K<28", kap == 14 * K / (28 - K) and K < 28,
     "kap=%s: makes K <= 2*kap*(1-K/28) an identity; series lemma e^x<=1+x+x^2/(2(1-x)) hand-proven" % kap)

# ================= final constants =================
C_final = max(C_u, C_l + 2 * KEr / Fr(28 ** 7))
print("\n================ =================", flush=True)
print("K = %s (=%.6f)   kappa = %s (=%.8f)" % (K, float(K), kap, float(kap)), flush=True)
print("C_u = %s (=%.6f)" % (C_u, float(C_u)), flush=True)
print("C_l = %s (=%.6f)" % (C_l, float(C_l)), flush=True)
print("KE  = %.12e" % float(KEr), flush=True)
print("C   = %s (=%.12f)" % (C_final, float(C_final)), flush=True)
d0_tab = {}
for e in [1, Fr(1, 2), Fr(1, 5), Fr(1, 10), Fr(1, 20), Fr(1, 50), Fr(1, 100)]:
    d0 = max(28, int(C_final / e) + 1)
    d0_tab[str(e)] = d0
    print("d0(eps=%s) = %d" % (e, d0), flush=True)

npass = sum(1 for g in GATES if g["pass"])
print("gates: %d/%d PASS  (%.0fs)" % (npass, len(GATES), time.time() - T0), flush=True)

out = {
    "theorem": "EU",
    "constants": {
        "K": [K.numerator, K.denominator], "kappa": [kap.numerator, kap.denominator],
        "C_u": [C_u.numerator, C_u.denominator], "C_l": [C_l.numerator, C_l.denominator],
        "KE": [KEr.numerator, KEr.denominator],
        "C": [C_final.numerator, C_final.denominator],
        "e_lo100": [E_LOr.numerator, E_LOr.denominator],
        "e_hi100": [E_HIr.numerator, E_HIr.denominator],
        "VLO": [VLO.numerator, VLO.denominator], "VHI": [VHI.numerator, VHI.denominator],
        "d0_table": d0_tab,
    },
    "scan": {
        "sup_d_delta": str(float(sup_ddelta)),
        "arg": [arg[0], "lo" if arg[1] == VLO else ("hi" if arg[1] == VHI else "mid")],
        "sup_neg_d_Rminus": str(float(sup_dRm)),
        "arg_m": [argm[0], "lo" if argm[1] == VLO else ("hi" if argm[1] == VHI else "mid")],
        "scan_points": len(DSCAN) * len(VGRID),
    },
    "gates": GATES,
    "all_pass": npass == len(GATES),
}
json.dump(out, open("constants_box.json", "w"), indent=1)
print("wrote constants_box.json", flush=True)
