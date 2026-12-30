# -*- coding: utf-8 -*-
"""
beta_verify.py — INDEPENDENT verification lane for Theorem BETA (caps, q-point / fixed-width).

No sympy, no import of beta_derive: every quantity is re-implemented from the
mathematical definitions with stdlib Fraction (exact) and mpmath (log-gamma lane).

Checks
  V0  constants: recompute e_lo, e_hi, A_LO/A_HI, B_LO/B_HI, KE, C from definitions,
      compare exactly against constants_beta.json pairs.
  V1  anchors: I_d(t_d) < 0 and I_d(t_d - 1) >= 0 for known t_d values.
  V2  sandwich (mpmath): for all integers d in [28, 3000] and eps in {0.001, 0.5, 1}:
        log R(t+_eps) <= Lbar(d)   and   log R(t-_eps) >= Llow(d)
      plus exact-Fraction re-check for d in [28, 60].
  V3  constant sizing scan (mpmath, integer d in [28,3000]):
        d*delta <= K,  d*R+ <= C_u,  -d*R- <= C_l.
  V4  exact R-bounds (Fraction): d in {28,40,100,200,500,1000}, eps in {1,1/10,1/20,1/50,1/100}:
        f_d(t+_eps) <= R+ - eps        (upper; the -eps is exact from t+_eps >= x+ + eps)
        f_d(t-_eps) >= R- + eps - eps_term   (lower chain endpoint)
  V5  theorem instances (exact): eps in {1,1/2,1/5,1/10,1/20,1/50,1/100} at
      d0(eps) = max(28, floor(C/eps)+1)  (plus d0+1 and 2*d0 for eps=1/100):
        I_d(ceil(x+ + eps)) < 0   and   I_d(floor(x_lo - eps)) >= 0.
  V6  eps-term bound spot check: eps_term(28, t+_1) <= KE / 28^9 (exact).

Mathematical definitions (independent re-implementation)
  e_lo = sum_{k<=100} 1/k!,  e_hi = e_lo + 102/(101*101!)
  A_LO = 2 e_lo - 2,  A_HI = 2 e_hi - 2
  beta(e) = (-6e^2 + 15e - 8) / (2(e-1)),  B_HI = beta(e_lo),  B_LO = beta(e_hi)
  x+ = A_HI d + B_HI,  x_lo = A_LO d + B_LO
  upper center u = x+ (t-center u+1), window [x+, x+ + 2):
    a0 = (d-2)u - 1/2,  b0 = (d-1)u + 1/2,  c = d-1
    P1 = 2 c u,  P2 = 2 (d-2) u
    S4 = sum_{k=1..4} 1/(k c^k),  xtail = (1/c)^5 / (5(1 - 1/c))
    pA_hi = c * (S4 + xtail + (6P1^2-3P1+2)/(6P1^3) + (2P2-1)/(2P2(P2-1)))
    Phi_hi(m) = (30c^2 m^4 - 10c^3 m^3 + 5c^4 m^2 + 3c^5 m + 12c^6)/(60 m^5)
    Phi_lo(m) = (30c^2 m^4 - 10c^3 m^3 + 5c^4 m^2 - 15c^5 m)/(60 m^5)
    pB_hi = Phi_hi(b0) - Phi_lo(a0)
    VdtA = c(2d-3)/(2 a0 b0)          (exact |dpA/dt|)
    VdtB = (d-2)(2u+1) c^2/a0^3 + c^2/(2 b0^2)
    Emax = (x+ + 2) c (2a0 + c)/(24 a0^3)
    Lbar = pA_hi + pB_hi + VdtA + VdtB + Emax
    delta = Lbar - 1
    Bbar = (d-2)(x+ + 1)/(x+ + 2)
    inner = (e_hi - 1) + e_hi (1 + kappa/d) delta
    R+ = 2 Bbar * inner - (x+ - 1)
  lower center u1 = x_lo - 2 (t-center x_lo - 1), window (x_lo - 2, x_lo]:
    a1 = (d-2)u1 - 1/2,  b1 = (d-1)u1 + 1/2
    Q1p = 2 c u1,  Q2p = 2 (d-2) u1
    pA_lo = c * (S4 + (2Q1p-1)/(2Q1p^2) + 1/Q2p)
    pB_lo = Phi_lo(b1) - Phi_hi(a1)
    VdtA_l = c(2d-3)/(2 a1 b1)
    VdtB_l = (d-2)(2u1+1) c^2/a1^3 + c^2/(2 b1^2)
    Emax_l = x_lo * c * (2a1 + c)/(24 a1^3)
    Llow = pA_lo + pB_lo - VdtA_l - VdtB_l - Emax_l
    Blo = (d-2)(x_lo - 3)/(x_lo - 2)
    inner_l = (e_lo - 1) + e_lo (Llow - 1)
    R- = 2 Blo * inner_l - (x_lo - 1)
  game quantities:
    N = t(d-1),  n = (d-1)(t-1)
    I_d(t) = 2(C(N,t) - C(n,t)) - (t-1)C(n,t-1) - 2d - t + 3
    f_d(t) = I_d(t) / C(n,t-1),  eps_term(t) = (2d + t - 3)/C(n,t-1)
    t_d = min{t >= 3 : I_d(t) < 0}
"""
import json, math, sys, time
sys.set_int_max_str_digits(2000000)
from fractions import Fraction as Fr
import mpmath as mp

mp.mp.dps = 80
T0 = time.time()
RES = []

def check(name, ok, info=""):
    RES.append({"check": name, "pass": bool(ok), "info": info})
    print("%s %s  %s" % ("PASS" if ok else "FAIL", name, info), flush=True)

# ---------------- exact constants ----------------
E100 = sum(Fr(1, math.factorial(k)) for k in range(0, 101))   # sum_{k<=100} 1/k!
E_LO = E100
E_HI = E100 + Fr(102, 101 * math.factorial(101))
A_LO = 2 * E_LO - 2
A_HI = 2 * E_HI - 2

def beta_of(e):
    return (-6 * e * e + 15 * e - 8) / (2 * (e - 1))
B_HI = beta_of(E_LO)   # beta decreasing on [e_lo, e_hi]
B_LO = beta_of(E_HI)

K   = Fr(18, 25)
KAP = Fr(126, 341)
C_U = Fr(187, 100)
C_L = Fr(393, 100)
KE  = Fr(120) * (2 + A_HI) * Fr(567, 566) ** 6 * Fr(28, 27) ** 5 / Fr(3) ** 5
C_CONST = max(C_U, C_L + 2 * KE / Fr(28 ** 7))

j = json.load(open("constants_beta.json"))
def pair_eq(key, val):
    p = j["constants"][key]
    return Fr(p[0], p[1]) == val

ok = all([pair_eq("e_lo", E_LO), pair_eq("e_hi", E_HI), pair_eq("A_LO", A_LO),
          pair_eq("A_HI", A_HI), pair_eq("B_LO", B_LO), pair_eq("B_HI", B_HI),
          pair_eq("KE", KE), pair_eq("C", C_CONST), pair_eq("K", K),
          pair_eq("kappa", KAP), pair_eq("C_u", C_U), pair_eq("C_l", C_L)])
check("V0 constants recomputed == JSON", ok,
      "C = %.12f, KE = %.10f" % (float(C_CONST), float(KE)))

# beta decreasing on [e_lo, e_hi]: B_HI = beta(e_lo) > beta(e_hi) = B_LO exactly
check("V0b beta(e_lo) > beta(e_hi) (exact)", B_HI > B_LO,
      "diff = %.3e (positive)" % float(B_HI - B_LO))

# ---------------- game quantities (exact) ----------------
def I_d(d, t):
    N = t * (d - 1)
    n = (d - 1) * (t - 1)
    return (2 * (math.comb(N, t) - math.comb(n, t))
            - (t - 1) * math.comb(n, t - 1) - 2 * d - t + 3)

def Cnm1(d, t):
    return math.comb((d - 1) * (t - 1), t - 1)

def f_d(d, t):
    return Fr(I_d(d, t), Cnm1(d, t))

def eps_term(d, t):
    return Fr(2 * d + t - 3, Cnm1(d, t))

# ---------------- Lbar / Llow / R+ / R- : generic over a rational type ----------------
def build(d, exact):
    """exact=True: Fraction lane. exact=False: mpmath lane. Returns dict with all pieces."""
    if exact:
        half = Fr(1, 2)
        mk = lambda p, q: Fr(p, q)
        def cv(x):
            return Fr(x)
    else:
        half = mp.mpf('0.5')
        mk = lambda p, q: mp.mpf(p) / mp.mpf(q)
        def cv(x):
            if isinstance(x, mp.mpf):
                return x
            if isinstance(x, Fr):
                return mp.mpf(x.numerator) / mp.mpf(x.denominator)
            return mp.mpf(x)
    d_ = cv(d)
    c = d_ - 1
    x_hi = cv(A_HI) * d_ + cv(B_HI)
    x_lo = cv(A_LO) * d_ + cv(B_LO)
    def Phi(m, hi):
        m2, m3, m4, m5 = m*m, m*m*m, m**4, m**5
        c2, c3, c4, c5, c6 = c*c, c**3, c**4, c**5, c**6
        if hi:
            return (30*c2*m4 - 10*c3*m3 + 5*c4*m2 + 3*c5*m + 12*c6) / (60*m5)
        return (30*c2*m4 - 10*c3*m3 + 5*c4*m2 - 15*c5*m) / (60*m5)
    # --- upper ---
    u = x_hi
    a0 = (d_ - 2) * u - half
    b0 = c * u + half
    P1 = 2 * c * u
    P2 = 2 * (d_ - 2) * u
    # S4 = sum_{k=1..4} 1/(k c^k)
    S4 = mk(1, 1) / c + mk(1, 2) / (c*c) + mk(1, 3) / (c**3) + mk(1, 4) / (c**4)
    xc = 1 / c
    xtail = xc**5 / (5 * (1 - xc))
    log1p_hi = (6*P1*P1 - 3*P1 + 2) / (6*P1**3)
    logm1_hi = (2*P2 - 1) / (2 * P2 * (P2 - 1))
    pA_hi = c * (S4 + xtail + log1p_hi + logm1_hi)
    pB_hi = Phi(b0, True) - Phi(a0, False)
    VdtA = c * (2*d_ - 3) / (2 * a0 * b0)
    VdtB = (d_ - 2) * (2*u + 1) * c*c / (a0**3) + c*c / (2 * b0 * b0)
    Emax = (x_hi + 2) * c * (2*a0 + c) / (24 * a0**3)
    Lbar = pA_hi + pB_hi + VdtA + VdtB + Emax
    delta = Lbar - 1
    Bbar = (d_ - 2) * (x_hi + 1) / (x_hi + 2)
    inner = (cv(E_HI) - 1) + cv(E_HI) * (1 + cv(KAP)/d_) * delta
    Rplus = 2 * Bbar * inner - (x_hi - 1)
    # --- lower ---
    u1 = x_lo - 2
    a1 = (d_ - 2) * u1 - half
    b1 = c * u1 + half
    Q1p = 2 * c * u1
    Q2p = 2 * (d_ - 2) * u1
    log1p_lo = (2*Q1p - 1) / (2 * Q1p * Q1p)
    inv_Q2 = 1 / Q2p
    pA_lo = c * (S4 + log1p_lo + inv_Q2)
    pB_lo = Phi(b1, False) - Phi(a1, True)
    VdtA_l = c * (2*d_ - 3) / (2 * a1 * b1)
    VdtB_l = (d_ - 2) * (2*u1 + 1) * c*c / (a1**3) + c*c / (2 * b1 * b1)
    Emax_l = x_lo * c * (2*a1 + c) / (24 * a1**3)
    Llow = pA_lo + pB_lo - VdtA_l - VdtB_l - Emax_l
    Blo = (d_ - 2) * (x_lo - 3) / (x_lo - 2)
    inner_l = (cv(E_LO) - 1) + cv(E_LO) * (Llow - 1)
    Rminus = 2 * Blo * inner_l - (x_lo - 1)
    return dict(x_hi=x_hi, x_lo=x_lo, Lbar=Lbar, Llow=Llow, Rplus=Rplus,
                Rminus=Rminus, delta=delta)

def build_exact(d):
    return build(d, True)

def build_mp(d):
    return build(d, False)

def xhi_xlo_exact(d):
    return Fr(A_HI) * d + Fr(B_HI), Fr(A_LO) * d + Fr(B_LO)

def t_plus(d, eps):   # eps: Fraction or float
    xh, _ = xhi_xlo_exact(d)
    return math.ceil(float(xh + (eps if not isinstance(eps, Fr) else float(eps))))
def t_minus(d, eps):
    _, xl = xhi_xlo_exact(d)
    return math.floor(float(xl - (eps if not isinstance(eps, Fr) else float(eps))))

def logR_mp(d, t):
    N = t * (d - 1)
    n = (d - 1) * (t - 1)
    return (mp.loggamma(N + 1) - mp.loggamma(N - t + 1)
            - mp.loggamma(n + 1) + mp.loggamma(n - t + 1))

def logR_exact(d, t):
    """log of the EXACT ratio C(N,t)/C(n,t), via mpmath log on exact integers
    (rounding ~1e-75 at dps 80, margins are ~1e-7: unambiguous)."""
    N = t * (d - 1)
    n = (d - 1) * (t - 1)
    R = Fr(math.comb(N, t), math.comb(n, t))
    return mp.log(mp.mpf(R.numerator) / mp.mpf(R.denominator))

def to_mp(fr):
    return mp.mpf(fr.numerator) / mp.mpf(fr.denominator)

# ---------------- V1 anchors ----------------
ANCHORS = [(10, 31), (200, 684), (601, 2063), (1000, 3434), (1279, 4393),
           (2000, 6870), (2548, 8754), (3000, 10307)]
allok = True
for d, td in ANCHORS:
    ok = I_d(d, td) < 0 and I_d(d, td - 1) >= 0
    allok = allok and ok
    print("  anchor d=%d t_d=%d: sign(I(t_d))=%d, I(t_d-1)>=0: %s -> %s (%.0fs)" %
          (d, td, (1 if I_d(d, td) > 0 else -1), I_d(d, td - 1) >= 0,
           "OK" if ok else "BAD", time.time()-T0), flush=True)
check("V1 anchors (t_d minimal: I<0 at t_d, I>=0 at t_d-1)", allok,
      "d in {10,200,601,1000,1279,2000,2548,3000}")

# ---------------- V2 sandwich (mpmath) ----------------
EPS_LIST = [mp.mpf('0.001'), mp.mpf('0.5'), mp.mpf(1)]
min_up = None; min_lo = None; arg_up = None; arg_lo = None
bad = 0
for d in range(28, 3001):
    bb = build_mp(d)
    Lb = bb["Lbar"]; Lw = bb["Llow"]
    xh = bb["x_hi"]; xl = bb["x_lo"]
    for eps in EPS_LIST:
        tp = math.ceil(float(xh + eps))
        tm = math.floor(float(xl - eps))
        lu = logR_mp(d, tp)
        lm = logR_mp(d, tm)
        mu = Lb - lu
        ml = lm - Lw
        if min_up is None or mu < min_up: min_up, arg_up = mu, (d, float(eps))
        if min_lo is None or ml < min_lo: min_lo, arg_lo = ml, (d, float(eps))
        if mu < 0 or ml < 0:
            bad += 1
            if bad <= 5:
                print("  VIOLATION d=%d eps=%s mu=%.3e ml=%.3e" % (d, eps, mu, ml), flush=True)
    if d % 500 == 0:
        print("  sandwich scan at d=%d (%.0fs) min_up=%.3e min_lo=%.3e" %
              (d, time.time()-T0, min_up, min_lo), flush=True)
check("V2 sandwich d in [28,3000] x eps in {0.001,0.5,1}", bad == 0,
      "violations=%d min margin up=%.3e@d=%s lo=%.3e@d=%s" %
      (bad, min_up, arg_up, min_lo, arg_lo))

# exact re-check for d in [28, 60], eps in {1, 1/2}
badx = 0
for d in range(28, 61):
    bb = build_exact(d)
    for eps in (Fr(1), Fr(1, 2)):
        tp = math.ceil(float(bb["x_hi"] + eps))
        tm = math.floor(float(bb["x_lo"] - eps))
        if logR_exact(d, tp) > to_mp(bb["Lbar"]): badx += 1
        if logR_exact(d, tm) < to_mp(bb["Llow"]): badx += 1
check("V2b sandwich exact (Fraction) d in [28,60], eps in {1,1/2}", badx == 0,
      "violations=%d" % badx)

badx2 = 0
for d in range(28, 61):
    be = build_exact(d); bm = build_mp(d)
    if abs(to_mp(be["Lbar"]) - bm["Lbar"]) > mp.mpf('1e-30'): badx2 += 1
    if abs(to_mp(be["Llow"]) - bm["Llow"]) > mp.mpf('1e-30'): badx2 += 1
    if abs(to_mp(be["Rplus"]) - bm["Rplus"]) > mp.mpf('1e-30'): badx2 += 1
    if abs(to_mp(be["Rminus"]) - bm["Rminus"]) > mp.mpf('1e-30'): badx2 += 1
check("V2c mp lane == exact lane (Lbar/Llow/R+/R-, d in [28,60])", badx2 == 0,
      "mismatches=%d" % badx2)

# ---------------- V3 constant sizing scan ----------------
sup_dd = None; sup_dRp = None; sup_dmRm = None
for d in range(28, 3001):
    bb = build_mp(d)
    v1 = d * bb["delta"]; v2 = d * bb["Rplus"]; v3 = -d * bb["Rminus"]
    if sup_dd is None or v1 > sup_dd: sup_dd = v1
    if sup_dRp is None or v2 > sup_dRp: sup_dRp = v2
    if sup_dmRm is None or v3 > sup_dmRm: sup_dmRm = v3
check("V3 sizing scan [28,3000]", (sup_dd <= float(K)) and (sup_dRp <= float(C_U)) and (sup_dmRm <= float(C_L)),
      "sup d*delta=%.6f<=K=%.2f  sup d*R+=%.6f<=Cu=%.2f  sup -d*R-=%.6f<=Cl=%.2f" %
      (sup_dd, float(K), sup_dRp, float(C_U), sup_dmRm, float(C_L)))

# ---------------- V4 exact R-bounds ----------------
bad4 = 0; worst = None
for d in [28, 40, 100, 200, 500, 1000]:
    bb = build_exact(d)
    Rp = bb["Rplus"]; Rm = bb["Rminus"]
    for eps in [Fr(1), Fr(1, 10), Fr(1, 20), Fr(1, 50), Fr(1, 100)]:
        tp = math.ceil(float(bb["x_hi"] + eps))
        tm = math.floor(float(bb["x_lo"] - eps))
        fu = f_d(d, tp)
        fl = f_d(d, tm)
        if not (fu <= Rp - eps):
            bad4 += 1; worst = ("up", d, eps, float(fu - (Rp - eps)))
        if not (fl >= Rm + eps - eps_term(d, tm)):
            bad4 += 1; worst = ("lo", d, eps, float(fl - (Rm + eps - eps_term(d, tm))))
    print("  V4 d=%d done (%.0fs)" % (d, time.time()-T0), flush=True)
check("V4 exact R-bounds f(t+_e)<=R+-eps, f(t-_e)>=R-+eps-eps_term", bad4 == 0,
      "violations=%d worst=%s" % (bad4, worst))

# ---------------- V5 theorem instances ----------------
def d0_of(eps):
    return max(28, math.floor(float(C_CONST / eps)) + 1)

bad5 = 0
for eps in [Fr(1), Fr(1,2), Fr(1,5), Fr(1,10), Fr(1,20), Fr(1,50), Fr(1,100)]:
    d0 = d0_of(eps)
    for d in ([d0] if eps != Fr(1,100) else [d0, d0+1, 2*d0]):
        xh, xl = xhi_xlo_exact(d)
        tp = math.ceil(float(xh + eps))
        tm = math.floor(float(xl - eps))
        iu = I_d(d, tp)
        im = I_d(d, tm)
        ok = (iu < 0) and (im >= 0)
        if not ok: bad5 += 1
        print("  V5 eps=%s d=%d: t+=%d I=%d (<0: %s)  t-=%d I=%d (>=0: %s)  %s (%.0fs)" %
              (eps, d, tp, iu, iu < 0, tm, im, im >= 0, "OK" if ok else "BAD",
               time.time()-T0), flush=True)
check("V5 theorem instances at d0(eps)", bad5 == 0,
      "d0 table: " + ", ".join("1/%d->%d" % (e, d0_of(Fr(1, e)))
                                for e in [1, 2, 5, 10, 20, 50, 100]))

# ---------------- V6 eps-term bound spot ----------------
d = 28
xh, xl = xhi_xlo_exact(d)
tp = math.ceil(float(xh + 1))
et = eps_term(d, tp)
ok6 = et <= KE / Fr(28 ** 9)
check("V6 eps_term(28, t+_1) <= KE/28^9", ok6,
      "eps_term=%.6e KE/28^9=%.6e" % (float(et), float(KE / Fr(28**9))))

# ---------------- summary ----------------
allpass = all(r["pass"] for r in RES)
out = {"theorem": "BETA", "all_pass": allpass, "checks": RES,
       "scan": {"min_margin_up": float(min_up), "arg_up": arg_up,
                "min_margin_lo": float(min_lo), "arg_lo": arg_lo,
                "sup_d_delta": float(sup_dd), "sup_d_Rplus": float(sup_dRp),
                "sup_neg_d_Rminus": float(sup_dmRm)},
       "d0_table": {"1/%d" % e: d0_of(Fr(1, e)) for e in [1, 2, 5, 10, 20, 50, 100]},
       "elapsed_s": time.time() - T0}
json.dump(out, open("beta_verification.json", "w"), indent=1)
print("\n===== %s (%d/%d checks, %.0fs) =====" %
      ("ALL PASS" if allpass else "FAILURES", sum(1 for r in RES if r["pass"]),
       len(RES), time.time() - T0), flush=True)