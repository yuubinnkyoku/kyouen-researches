#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""beta_derive.py (v2) — Theorem BETA: universal two-sided stabilization window for t_d(d).

THEOREM BETA (universal, constructive):
  e_lo = sum_{k<=100} 1/k!,  e_hi = e_lo + 102/(101*101!),
  A_LO = 2e_lo-2, A_HI = 2e_hi-2,
  beta(e) = (-6e^2+15e-8)/(2(e-1))  [strictly decreasing on [e_lo,e_hi]],
  B_HI = beta(e_lo), B_LO = beta(e_hi).
  Then for all eps in (0,1] and all integers d >= d0(eps) = max(28, floor(C/eps)+1):
      floor(A_LO*d + B_LO - eps) < t_d(d) <= ceil(A_HI*d + B_HI + eps),
  with C = max(C_u, C_l + 2*KE/28^7) an explicit rational (auto-sized below, gate-verified).

v2 fixes vs v1 (all found by exact numeric diagnostics on 2026-12-30):
  (F1) log1p/logm1 pieces: P1 = 2cu, P2 = 2(d-2)u are NOT integer polys;
       v1 used W*P1 (value ~ 1/W -> term vanished). Now M = 2(d-1)U0I (=W*P1)
       with explicit W-rescaling of each series bound.
  (F2) VdtB second term c^2/(2b0^2): v1 had 2W*c^2/B0I^2 = c^2/(2W b0^2) (1/W too small).
  (F3) VdtB first term: |h(a)-h(b)| <= (b-a)*max|h'| with b-a = 2u+1; v1 used T1 = x+2
       (undercount by ~2x for all relevant d).
  (F4) the t-variation of piece A (c*log(b0/a0)) was not covered at all;
       now VdtA = c(2d-3)/(2 a0 b0) EXACTLY (dpA/dt = -c(2d-3)/(2a0b0)).
  (F5) eps-uniform windows: upper center u = x+ (t-center x+1), window [x+, x++2)
       covers t+_eps = ceil(x+ + eps) for ALL eps in (0,1]; lower center u1 = x_lo-2
       (t-center x_lo-1), window (x_lo-2, x_lo]. The eps-margin is then EXACT:
       f_d(t+_eps) <= R+ - eps (from t+_eps >= x+ + eps) and
       f_d(t-_eps) >= R- + eps (from t-_eps <= x_lo - eps). No derivative gates.

Chain (each link machine-gated here or verified in beta_verify.py):
  (N) I_d(t,d) = C(n,t-1)*f_d(t)  [K8118 exact identity]
  (T) {t>=3 : I_d<0} upward closed in t  [K8098 corollary T]
  (U) f_d(t+_eps) <= R+(d) - eps:  B(t) <= B(x+ + 2), log R(t+_eps) <= Lbar,
      e^L - 1 <= (e_hi-1) + e_hi*(1+kap/d)*delta, -(t+_eps - 1) <= -(x+ + eps - 1).
  (L) f_d(t-_eps) >= R-(d) + eps:  B(t) >= B(x_lo-3), log R(t-_eps) >= Llow,
      e^L - 1 >= e_lo*Llow - 1 (via e^x >= e*x for x>0), -(t-_eps-1) >= -(x_lo-eps-1).
  (G) R+ <= C_u/d  [G3],  R- >= -C_l/d  [G4], delta in [0, K/d]  [G1,G1b],
      Llow >= 1/2  [G7], eps-term <= KE/d^9  [G8a,b,c + rational chain].
  (P) eps*d > C >= C_u  => f_d(t+_eps) < -eps < 0 => t_d <= t+_eps;
      eps*d > C >= C_l + 2KE/28^7 => f_d(t-_eps) > eps - C_l/d - eps_term > 0
      => t_d > t-_eps.  (d0 = floor(C/eps)+1 gives eps*d > C.)

Gate method: y-expansion (d = base + y, all coefficients >= 0), fallback exact
Sturm root count (sympy count_roots) above 28. All arithmetic exact.
"""
import json, math, sys, time
sys.set_int_max_str_digits(600000)
from fractions import Fraction as Fr
import sympy as sp

T0W = time.time()
d = sp.symbols('d')
GATES = []
def gate(name, ok, info=""):
    GATES.append({"gate": name, "pass": bool(ok), "info": info})
    print(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""), flush=True)
    return ok

# ================= constants =================
KF = 100  # truncation order (verified rungs: 100, 200, 400)
E_LOr = sum(Fr(1, math.factorial(k)) for k in range(KF+1))
E_HIr = E_LOr + Fr(KF+2, (KF+1)*math.factorial(KF+1))
A_LOr, A_HIr = 2*E_LOr - 2, 2*E_HIr - 2
beta_of = lambda e: (-6*e*e + 15*e - 8)/(2*(e-1))
B_HIr, B_LOr = beta_of(E_LOr), beta_of(E_HIr)
# eps-term bound: eps_term = (2d+t-3)/C(n,t-1) <= KE/d^9 for d >= 28 (chain in README)
KEr = Fr(120) * (2 + A_HIr) * Fr(567,566)**6 * Fr(28,27)**5 / Fr(3)**5

def lcm_all(fracs):
    r = 1
    for f in fracs: r = math.lcm(r, f.denominator)
    return r
W = lcm_all([E_LOr, E_HIr, A_LOr, A_HIr, B_LOr, B_HIr])
e_loI, e_hiI = int(E_LOr*W), int(E_HIr*W)
a_loI, a_hiI = int(A_LOr*W), int(A_HIr*W)
b_loI, b_hiI = int(B_LOr*W), int(B_HIr*W)
print("W: %d digits; A_LO=%.18f A_HI=%.18f B_HI=%.18f B_LO=%.18f" %
      (len(str(W)), A_LOr, A_HIr, B_HIr, B_LOr), flush=True)
print("KE=%.12f" % KEr, flush=True)
# beta'(e) = -3 - 1/(2(e-1)^2) < 0 for all e > 1: beta strictly decreasing on [e_lo, e_hi].
# (v1 gate cited 18e^2-42e+23 roots, which is unrelated to beta'; replaced by the exact
#  symbolic differentiation check below.)
_e = sp.symbols('e')
_bp = sp.diff((-6*_e**2 + 15*_e - 8)/(2*(_e - 1)), _e)
gate("beta-monotone", sp.simplify(_bp - (-3 - 1/(2*(_e-1)**2))) == 0 and E_LOr > 1,
     "beta'(e) = -3 - 1/(2(e-1)^2) < 0 for e>1 (sympy diff) => beta decreasing on [e_lo,e_hi]")
gate("x_hi>x_lo", (a_hiI-a_loI)*28 + (b_hiI-b_loI) > 0 and a_hiI > a_loI,
     "A_HI>A_LO, B_HI>B_LO => x+ > x_lo for d>=28")

# ================= RF: integer-coefficient rational function =================
class RF:
    """num: integer-coefficient poly in d. den: dict key->(expr,count); every factor > 0 on d>=28."""
    def __init__(self, num, den=None):
        self.num = sp.expand(num)
        if den is None: den = {}
        if isinstance(den, (list, tuple)):
            dd_ = {}
            for e in den:
                k = sp.sstr(e)
                dd_[k] = (e, dd_.get(k, (e, 0))[1] + 1)
            den = dd_
        self.den = dict(den)
    @staticmethod
    def dprod(dend, mult=None):
        r = sp.Integer(1)
        for k, (e, c) in dend.items():
            r *= e**(mult[k] if mult else c)
        return sp.expand(r)
    def _full(self, other):
        full = dict(self.den)
        for k, (e, c) in other.den.items():
            if k in full: full[k] = (e, max(full[k][1], c))
            else: full[k] = (e, c)
        return full
    def _mulc(self, full, own):
        # denominator multiplier lifting own's den-exponents to full's
        return RF.dprod(full, {k: full[k][1] - own.get(k, (e,0))[1] for k, (e, c) in full.items()})
    def add(self, o):
        full = self._full(o)
        a = self._mulc(full, self.den)
        b = self._mulc(full, o.den)
        return RF(self.num*a + o.num*b, full)
    def sub(self, o):
        full = self._full(o)
        a = self._mulc(full, self.den)
        b = self._mulc(full, o.den)
        return RF(self.num*a - o.num*b, full)
    def mul(self, o):
        if isinstance(o, sp.Expr): o = RF(o)
        den = dict(self.den)
        for k, (e, c) in o.den.items():
            den[k] = (e, den.get(k, (e,0))[1] + c)
        return RF(self.num*o.num, den)
    def denprod(self): return RF.dprod(self.den)

# Phi pieces: m = MI/(2W), c = d-1;  Phi(m) = (m+c)log(1+c/m)-c
#   Phi_hi = (30c^2 m^4 - 10c^3 m^3 + 5c^4 m^2 + 3c^5 m + 12c^6)/(60 m^5)
#   Phi_lo = (30c^2 m^4 - 10c^3 m^3 + 5c^4 m^2 - 15c^5 m)       /(60 m^5)
#   with m = MI/(2W):  Phi = N*W/(30*MI^5)
def Phi_rf(MI, hi):
    c = d - 1
    if hi:
        N = (30*c**2*MI**4 - 20*c**3*W*MI**3 + 20*c**4*W**2*MI**2
             + 24*c**5*W**3*MI + 192*c**6*W**4)
    else:
        N = (30*c**2*MI**4 - 20*c**3*W*MI**3 + 20*c**4*W**2*MI**2
             - 60*c**5*W**3*MI)
    return RF(N*W, [MI, MI, MI, MI, MI, 30])

# ================= upper side (eps-uniform window) =================
# u = x+ = A_HI*d + B_HI  (t-center = u+1 = x+ + 1); window for t+_eps: [x+, x++2)
U0I = a_hiI*d + b_hiI                 # W*u
A0I = 2*(d-2)*U0I - W                 # 2W*a0, a0 = (d-2)u - 1/2
B0I = 2*(d-1)*U0I + W                 # 2W*b0, b0 = c*u + 1/2
T1I = a_hiI*d + b_hiI + 2*W           # W*(x+ + 2)  window top
M1U = 2*(d-1)*U0I                     # W*P1, P1 = 2cu
M2U = 2*(d-2)*U0I                     # W*P2, P2 = 2(d-2)u
M2Um = M2U - W                        # W*(P2-1)

c = d - 1
S4 = RF(12*c**3 + 6*c**2 + 4*c + 3, [c, c, c, c, 12])       # sum_{k=1..4} 1/(k c^k)
xtail = RF(1, [c, c, c, c, d-2, 5])                          # x^5/(5(1-x)), x=1/c
Slog_hi = S4.add(xtail)                                      # >= -log(1-1/c)
# log(1+1/P1) <= (6P1^2-3P1+2)/(6P1^3);  P1 = M1U/W
log1p_hi = RF(W*(6*M1U**2 - 3*M1U*W + 2*W**2), [M1U, M1U, M1U, 6])
# -log(1-1/P2) <= (2P2-1)/(2P2(P2-1)) = W*(2M2U-W)/(2*M2U*(M2U-W));  P2 = M2U/W
logm1_hi = RF(W*(2*M2U - W), [M2U, M2Um, 2])
pA_hi = RF(c).mul(Slog_hi.add(log1p_hi).add(logm1_hi))
pB_hi = Phi_rf(B0I, True).sub(Phi_rf(A0I, False))
# VdtA = |dpA/dt| = c(2d-3)/(2 a0 b0)  (exact)
VdtA = RF(2*W**2*(d-1)*(2*d-3), [A0I, B0I])
# VdtB = (d-2)(2u+1)c^2/a0^3 + c^2/(2b0^2);  2u+1 = (2U0I+W)/W
VdtB = RF(8*W**3*(d-2)*(2*U0I + W)*(d-1)**2, [W, A0I, A0I, A0I]).add(
       RF(2*W**2*(d-1)**2, [B0I, B0I]))
# Emax = T1*c*(2a0+c)/(24 a0^3), T1 = x+ + 2 (t-factor; |E_mid| <= t*max|g''|/24)
Emax = RF(T1I*(d-1)*(A0I + (d-1)*W)*W**2, [W, A0I, A0I, A0I, 3])
Lbar = pA_hi.add(pB_hi).add(VdtA).add(VdtB).add(Emax)
NL, DL = Lbar.num, Lbar.denprod()
print("deg NL=%d DL=%d (%.0fs)" % (sp.Poly(NL,d).degree(), sp.Poly(DL,d).degree(), time.time()-T0W), flush=True)

delta = RF(NL - DL, Lbar.den)
Bbar = RF((d-2)*(T1I - W), [T1I])          # (d-2)(T1-1)/T1
ehi_m1 = RF(e_hiI - W, [W])

def build_Rplus(kap):
    # e_hi*(1+kap/d) = e_hiI*(qk*d+pk)/(qk*W*d)  for kap = pk/qk
    pk, qk = kap.numerator, kap.denominator
    ehi_fac = RF(e_hiI*(qk*d + pk), [W, qk, d])
    inner = ehi_m1.add(ehi_fac.mul(delta))
    return Bbar.mul(RF(2)).mul(inner).sub(RF(a_hiI*d + b_hiI - W, [W]))

# ================= lower side =================
# u1 = x_lo - 2 (t-center = x_lo - 1); window for t-_eps: (x_lo-2, x_lo]
U1I = a_loI*d + b_loI - 2*W             # W*u1
A1I = 2*(d-2)*U1I - W                   # 2W*a1
B1I = 2*(d-1)*U1I + W                   # 2W*b1
S1I = a_loI*d + b_loI                   # W*x_lo (t-factor for Emax_l)
S0I = a_loI*d + b_loI - 2*W             # W*(x_lo-2)
M1L = 2*(d-1)*U1I                       # W*Q1p, Q1p = 2c*u1
M2L = 2*(d-2)*U1I                       # W*Q2p
# log(1+1/Q1p) >= (2Q1p-1)/(2Q1p^2)
log1p_lo = RF(W*(2*M1L - W), [M1L, M1L, 2])
# -log(1-1/Q2p) >= 1/Q2p
inv_Q2 = RF(W, [M2L])
pA_lo = RF(c).mul(S4.add(log1p_lo).add(inv_Q2))
pB_lo = Phi_rf(B1I, False).sub(Phi_rf(A1I, True))
VdtA_l = RF(2*W**2*(d-1)*(2*d-3), [A1I, B1I])
VdtB_l = RF(8*W**3*(d-2)*(2*U1I + W)*(d-1)**2, [W, A1I, A1I, A1I]).add(
         RF(2*W**2*(d-1)**2, [B1I, B1I]))
Emax_l = RF(S1I*(d-1)*(A1I + (d-1)*W)*W**2, [W, A1I, A1I, A1I, 3])
Llow = pA_lo.add(pB_lo).sub(VdtA_l).sub(VdtB_l).sub(Emax_l)
NLl, DLl = Llow.num, Llow.denprod()
print("deg NLl=%d DLl=%d (%.0fs)" % (sp.Poly(NLl,d).degree(), sp.Poly(DLl,d).degree(), time.time()-T0W), flush=True)

Blo = RF((d-2)*(S0I - W), [S0I])        # (d-2)(S0-1)/S0 = B(x_lo-3)
elo_m1 = RF(e_loI - W, [W])
elo = RF(e_loI, [W])
inner_l = elo_m1.add(elo.mul(Llow.sub(RF(1))))
Rminus = Blo.mul(RF(2)).mul(inner_l).sub(RF(a_loI*d + b_loI - W, [W]))
Nm, Dm = Rminus.num, Rminus.denprod()
print("deg Nm=%d Dm=%d (%.0fs)" % (sp.Poly(Nm,d).degree(), sp.Poly(Dm,d).degree(), time.time()-T0W), flush=True)

# ================= exact integer-d scan for constant sizing =================
def rf_eval(rf, dd):
    """exact Fraction value of RF at integer d."""
    def pe(expr):
        expr = sp.sympify(expr)
        return int(expr) if not expr.free_symbols else int(expr.subs(d, dd))
    num = 0
    for coef, powers in _poly_terms(rf.num):
        num += coef * dd**powers
    den = 1
    for k, (e, cnt) in rf.den.items():
        den *= pe(e)**cnt
    return Fr(num, den)

_poly_cache = {}
def _poly_terms(expr):
    key = id(expr)
    if key in _poly_cache: return _poly_cache[key]
    P = sp.Poly(expr, d)
    terms = [(int(c), p) for c, p in zip(P.all_coeffs(), range(P.degree(), -1, -1))]
    _poly_cache[key] = terms
    return terms

def scan_sup(rf, dlist, dmul=False):
    sup = None; arg = None
    for dd in dlist:
        v = rf_eval(rf, dd)
        if dmul: v = v*dd
        if sup is None or v > sup: sup, arg = v, dd
    return sup, arg

DSCAN = list(range(28, 501)) + list(range(505, 3001, 5)) + [5000, 10000]
print("scanning %d points for sizing..." % len(DSCAN), flush=True)
t = time.time()
sup_ddelta, arg_d = scan_sup(delta, DSCAN, dmul=True)
print("sup d*delta = %.8f at d=%d (%.0fs)" % (float(sup_ddelta), arg_d, time.time()-t), flush=True)

inf_dRm = None; arg_m = None
for dd in DSCAN:
    v = -dd*rf_eval(Rminus, dd)
    if inf_dRm is None or v > inf_dRm: inf_dRm, arg_m = v, dd
sup_dRm = inf_dRm
print("sup -d*R- = %.8f at d=%s (%.0fs)" % (float(sup_dRm), arg_m, time.time()-t), flush=True)

def kap_of(K):
    return 14*K/(28 - K)

# size K above sup d*delta (integer points; gates verify universally, auto-bump on fail)
K = Fr(math.ceil(float(sup_ddelta)*100)+2, 100)
print("K seed = %s" % K, flush=True)

# ================= gate machinery =================
def ycoeffs(pl, base):
    y = sp.symbols('y')
    return sp.Poly(sp.expand(sp.expand(pl).subs(d, y + base)), y).all_coeffs()
def ygate(pl, base, strict=False):
    cs = ycoeffs(pl, base)
    if strict: return all(cc >= 0 for cc in cs) and cs[-1] > 0
    return all(cc >= 0 for cc in cs)

def prove_nonneg(name, pl, bases=(28, 56, 112, 300, 3000), extra=""):
    for base in bases:
        t = time.time()
        try:
            if ygate(pl, base):
                if base == 28:
                    gate(name, True, "y-expansion base=%d deg=%d (%.0fs) %s" %
                         (base, sp.Poly(pl,d).degree(), time.time()-t, extra))
                    return "y:%d" % base
                # y-gate covers [base, inf); complete [28, base) by Sturm root count
                P = sp.Poly(pl, d)
                v28 = P.eval(28)
                if v28 < 0:
                    gate(name, False, "P(28) = neg < 0 %s" % extra); return None
                nroots = sp.polys.polytools.count_roots(pl, 28, base)
                if nroots == 0:
                    gate(name, True, "y-expansion base=%d + Sturm(28,%d)=0 roots deg=%d (%.0fs) %s" %
                         (base, base, sp.Poly(pl,d).degree(), time.time()-t, extra))
                    return "y+%d" % base
                print("  ygate base %d: %d roots in (28,%d), trying next" % (base, nroots, base), flush=True)
        except Exception as ex:
            print("  ygate base %d error %r" % (base, ex), flush=True)
    t = time.time()
    P = sp.Poly(pl, d)
    v28 = P.eval(28)
    if v28 < 0:
        gate(name, False, "P(28) = neg < 0 %s" % extra); return None
    nroots = sp.polys.polytools.count_roots(pl, 28, sp.oo)
    ok = (nroots == 0) and (P.LC() > 0 or v28 > 0)
    gate(name, ok, "Sturm: roots in (28,oo) = %d, P(28) sign %s, LC sign %s (%.0fs) %s"
         % (nroots, "+" if v28 > 0 else ("0" if v28 == 0 else "-"),
            "+" if P.LC() > 0 else "-", time.time()-t, extra))
    return "sturm" if ok else None

def prove_pos(name, pl, bases=(28, 56, 112, 300, 3000)):
    for base in bases:
        try:
            if ygate(pl, base, strict=True):
                if base == 28:
                    gate(name, True, "y-expansion base=%d" % base); return "y:%d" % base
                P = sp.Poly(pl, d)
                v28 = P.eval(28)
                if v28 <= 0:
                    continue
                nroots = sp.polys.polytools.count_roots(pl, 28, base)
                if nroots == 0:
                    gate(name, True, "y-expansion base=%d + Sturm(28,%d)=0" % (base, base))
                    return "y+%d" % base
        except Exception as ex:
            print("  ygate base %d error %r" % (base, ex), flush=True)
    t = time.time()
    P = sp.Poly(pl, d)
    v28 = P.eval(28); nroots = sp.polys.polytools.count_roots(pl, 28, sp.oo)
    ok = (nroots == 0) and v28 > 0 and P.LC() > 0
    gate(name, ok, "Sturm: roots=%d P(28)>0:%s LC>0:%s (%.0fs)"
         % (nroots, v28 > 0, P.LC() > 0, time.time()-t))
    return "sturm" if ok else None

# ================= basic factor positivity =================
print("\n-- basic factor positivity --", flush=True)
basic = [d-1, d-2, U0I, A0I, B0I, T1I, M1U, M2U, M2Um, U1I, A1I, B1I, S1I, S0I, M1L, M2L]
# Phi series validity: a0,b0,a1,b1 >= c/3 (alternating terms decreasing)
basic += [3*A0I - 2*W*(d-1), 3*B0I - 2*W*(d-1), 3*A1I - 2*W*(d-1), 3*B1I - 2*W*(d-1)]
seen = set()
for f in basic:
    k = sp.sstr(f)
    if k in seen: continue
    seen.add(k)
    prove_pos("factor>0:" + k, f)

# ================= G1: delta >= 0 =================
print("\n-- delta gates --", flush=True)
prove_nonneg("G1:delta>=0 (NL-DL)", NL - DL)

# ================= G1b + G3 loop (K and C_u) =================
def g1b_poly(K):
    return K.numerator*DL - K.denominator*d*(NL - DL)

best = None
for attempt in range(12):
    kap = kap_of(K)
    Rplus = build_Rplus(kap)
    Np, Dp = Rplus.num, Rplus.denprod()
    print("deg N+=%d D+=%d" % (sp.Poly(Np,d).degree(), sp.Poly(Dp,d).degree()), flush=True)
    sup_dRp = None; arg_p = None
    t = time.time()
    for dd in DSCAN:
        v = rf_eval(Rplus, dd)
        v = dd*v
        if sup_dRp is None or v > sup_dRp: sup_dRp, arg_p = v, dd
    print("K=%s kap=%s: sup d*R+ = %.8f at d=%d (%.0fs)" %
          (K, kap, float(sup_dRp), arg_p, time.time()-t), flush=True)
    C_u = Fr(math.ceil(float(sup_dRp)*100)+2, 100)
    ok1 = prove_nonneg("G1b:d*delta<=%s (K*DL-d*(NL-DL))" % K, g1b_poly(K))
    ok3 = prove_nonneg("G3:R+<=Cu/d (Cu*Dp-d*Np) Cu=%s" % C_u,
                       C_u.numerator*Dp - C_u.denominator*d*Np)
    if ok1 and ok3:
        best = (K, kap, C_u, Np, Dp)
        break
    if not ok1:
        K = K + Fr(1, 100)
        print("G1b failed -> bump K to %s" % K, flush=True)
    # if only G3 failed, loop retries with same K but larger C_u seed
    elif not ok3:
        # retry G3 with progressively larger C_u
        ok3b = None
        for bump in range(10):
            C_u = C_u + Fr(1, 100)
            ok3b = prove_nonneg("G3:R+<=Cu/d (Cu*Dp-d*Np) Cu=%s" % C_u,
                                C_u.numerator*Dp - C_u.denominator*d*Np)
            if ok3b: break
        if ok3b:
            best = (K, kap, C_u, Np, Dp)
            break
        K = K + Fr(1, 100)
        print("G3 still failing -> bump K to %s" % K, flush=True)

assert best is not None, "failed to size K/C_u"
K, kap, C_u, Np, Dp = best

# ================= G4 + G7 (lower side) =================
print("\n-- lower gates --", flush=True)
C_l = Fr(math.ceil(float(sup_dRm)*100)+2, 100)
ok4 = None
for bump in range(12):
    ok4 = prove_nonneg("G4:-R-<=Cl/d (Cl*Dm+d*Nm) Cl=%s" % C_l,
                       C_l.numerator*Dm + C_l.denominator*d*Nm)
    if ok4: break
    C_l = C_l + Fr(1, 100)
assert ok4, "failed to size C_l"
prove_nonneg("G7:Llow>=1/2 (2NLl-DLl)", 2*NLl - DLl)

# ================= eps-chain gates =================
print("\n-- eps-chain gates --", flush=True)
# x+ >= 3d+1  (t+_eps >= x+ >= 3d+1  =>  t-1 >= 3d  =>  n >= 3d(d-1), t-1>=5)
prove_nonneg("G8a:x+>=3d+1", (a_hiI - 3*W)*d + (b_hiI - W))
# x_lo - 2 >= 3d+1  (t-_eps > x_lo-2)
prove_nonneg("G8b:x_lo-2>=3d+1", (a_loI - 3*W)*d + (b_loI - 3*W))
# 3d(d-1) - 4 >= 3d(d-1)*566/567  (n-4 >= 3d(d-1)-4)
prove_nonneg("G8c:567*(3dd-3d-4)>=566*(3dd-3d)",
            567*(3*d*(d-1) - 4) - 566*(3*d*(d-1)))
# (2+A_HI)*d + B_HI - 1 <= (2+A_HI)*(567/566)*d  <=> 566*(B_HI-1) <= (2+A_HI)*d
prove_nonneg("G8d:566*(b_hiI-W)<=W*(2*W+a_hiI)*d  [2d+t-3 bound]",
            (2*W + a_hiI)*d*W - 566*(b_hiI - W))

# ================= final constants =================
C_final = max(C_u, C_l + 2*KEr/Fr(28**7))
print("\n================ =================", flush=True)
print("K = %s (=%.6f)   kappa = %s (=%.8f)" % (K, float(K), kap, float(kap)), flush=True)
print("C_u = %s (=%.6f)" % (C_u, float(C_u)), flush=True)
print("C_l = %s (=%.6f)" % (C_l, float(C_l)), flush=True)
print("KE  = %.12e" % float(KEr), flush=True)
print("C   = %s (=%.12f)" % (C_final, float(C_final)), flush=True)
for e in [1, Fr(1,2), Fr(1,5), Fr(1,10), Fr(1,20), Fr(1,50), Fr(1,100)]:
    d0 = max(28, int(C_final/e) + 1)
    print("d0(eps=%s) = %d" % (e, d0), flush=True)

npass = sum(1 for g in GATES if g["pass"])
print("gates: %d/%d PASS  (%.0fs)" % (npass, len(GATES), time.time()-T0W), flush=True)

out = {
    "theorem": "BETA",
    "constants": {
        "K": [K.numerator, K.denominator], "kappa": [kap.numerator, kap.denominator],
        "C_u": [C_u.numerator, C_u.denominator], "C_l": [C_l.numerator, C_l.denominator],
        "KE": [KEr.numerator, KEr.denominator],
        "C": [C_final.numerator, C_final.denominator],
        "e_lo": [E_LOr.numerator, E_LOr.denominator],
        "e_hi": [E_HIr.numerator, E_HIr.denominator],
        "A_LO": [A_LOr.numerator, A_LOr.denominator],
        "A_HI": [A_HIr.numerator, A_HIr.denominator],
        "B_LO": [B_LOr.numerator, B_LOr.denominator],
        "B_HI": [B_HIr.numerator, B_HIr.denominator],
        "W_digits": len(str(W)),
    },
    "scan": {
        "sup_d_delta_int": str(float(sup_ddelta)), "arg_d": arg_d,
        "sup_neg_d_Rminus_int": str(float(sup_dRm)), "arg_m": arg_m,
        "scan_points": len(DSCAN),
    },
    "gates": GATES,
}
json.dump(out, open("constants_beta.json", "w"), indent=1)
print("wrote constants_beta.json", flush=True)