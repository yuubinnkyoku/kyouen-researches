#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""caps-slope-20261230 addendum: tightened d0(eps) table for Theorem SLOPE (K8123).

Parent kit: scripts/derive_slope.py + scripts/slope_universal.py (18 + 32 gates
ALL PASS). This addendum improves ONLY the lower-side constant of the same
theorem; the upper side (unconditional for d >= 28, Cu = -1.511511 < 0),
window constants, eps <= 1 (C(n,5) construction) and Kei-T are inherited
unchanged from the parent kit.

  old:  f_d(t0) >= (eps-DALPHA)d - Cl,  Cl  = 2A_LO + A_HI/C1L + 2e_hi*K_l
        = 8.559179   (Lemma B: Sl_min >= 1 - K_l/d, K_l = 1/20)
  new:  f_d(t0) >= (eps-DALPHA)d - Cl', Cl' = 2A_LO + A_LO/C1L - Kc,
        Kc = 2*(13/14)*(1651/1676)*e_lo*(29/50), Cl' = 5.403048...
        (Lemma B': Sl_min >= 1 + (29/50)/d on [28,inf), proved twice:
         sympy real_roots + own stdlib Sturm chain)

New lower chain (t0 = floor((alpha-eps)d), d >= 28, eps <= 1):
  (i)   B = (d-2)(t0-1)/t0 = (d-2)(1-1/t0) exactly.
  (ii)  t0 >= (A_LO-eps)d - 1 >= (C1L+1-eps)d - 1 >= C1L*d - 1
        (eps <= 1, win-l-lo)  =>  1-1/t0 >= 1-1/(C1L*d-1) =: w(d).
  (iii) L >= Sl_min >= 1 + c/d, c = 29/50   (Lemma B', Sturm x2).
  (iv)  R-1 = e^L - 1 >= e_lo*(1+c/d) - 1 = (e_lo-1) + e_lo*c/d
        (e >= e_lo, e^x >= 1+x for x = c/d >= 0).
  (v)   2B(R-1) >= 2(d-2)*w(d)*((e_lo-1)+e_lo*c/d)   [product of positive
        lower bounds: B = (d-2)(1-1/t0) >= (d-2)w(d) > 0, R-1 >= xlb > 0]
        first part  2(d-2)w(d)(e_lo-1) >= A_LO*(d-2) - A_LO/C1L
        ( identity: difference = 2(e_lo-1)(2C1L-1)/(C1L(C1L d-1)) >= 0,
          needs C1L >= 1/2; no upper bound on R-1 needed, unlike the old
          chain which paid A_HI/C1L for the 1/t term )
        second part 2(d-2)w(d)*e_lo*c/d >= 2*(13/14)*(1651/1676)*e_lo*c = Kc
        ( (d-2)/d = 13/14 + (d-28)/(14d) >= 13/14 for d >= 28;
          w(d) - w(28) = C1L(d-28)/((C1L*28-1)(C1L*d-1)) >= 0, w(28) = 1651/1676 )
  (vi)  -(t0-1) >= -(A_HI-eps)d + 1   [t0 <= (alpha-eps)d <= (A_HI-eps)d]
        -eps >= -1  [eps <= 1, parent kit].
  => f_d(t0) >= (eps-DALPHA)d - Cl',  Cl' = 2A_LO + A_LO/C1L - Kc.

Theorem SLOPE with d0'(eps) = max(28, floor(Cl'/(eps-DALPHA))+1):
  d0' table: 1->28, 0.5->28, 0.2->28, 0.1->55, 0.05->109, 0.02->271,
             0.01->541, 0.005->1081, 0.003->1802
  (old: 28, 28, 43, 86, 172, 428, 856, 1712, 2854; -37% at eps=0.003).

Finite cross-checks (NOT part of the proof, kept separate from the claims):
anchors, td-table exact samples, exact I_d spot checks at the new d0'
boundary points (weak bracket, implied by the theorem via Kei-T closure),
full weak-bracket sweep on the td table with the new d0'.
"""
import json, math, os, sys, time
from fractions import Fraction as F

T0 = time.time()
FAILS = []

def gate(name, cond, detail=""):
    print("[%s] %s %s" % ("PASS" if cond else "FAIL", name, detail))
    if not cond:
        FAILS.append(name)
    return cond

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "output"))
GATES_PASS = []
_orig_gate = gate

def gate(name, cond, detail=""):
    ok = _orig_gate(name, cond, detail)
    if ok:
        GATES_PASS.append(name)
    return ok

# ================= Part A: e bounds, window constants, parent claims =======
K = 100
S = sum(F(1, math.factorial(k)) for k in range(K + 1))
TAIL = F(1, math.factorial(K + 1)) * F(K + 2, K + 1)
E_LO = S
E_HI = S + TAIL
A_LO = 2 * E_LO - 2
A_HI = 2 * E_HI - 2
DALPHA = A_HI - A_LO
gate("e-bounds", E_LO < E_HI and DALPHA < F(1, 10**150),
         "e_hi-e_lo=%.3e" % float(E_HI - E_LO))
C1L, C2L = F(243, 100), F(86, 25)
gate("win-l-lo", A_LO - 1 >= C1L)
gate("win-l-hi", A_HI <= C2L)

with open(os.path.join(OUT, "constants.json")) as f:
    CJ = json.load(f)
def cf(key):
    n, d = CJ[key]
    return F(int(n), int(d))
CL_OLD = cf("Cl")
D0_OLD = {k: int(v) for k, v in CJ["d0_table"].items()}
with open(os.path.join(OUT, "td_d601_3000.json")) as f:
    TD = {int(k): int(v) for k, v in json.load(f).items()}
gate("td-table-loaded", len(TD) == 2400, "n=%d" % len(TD))


# ================= Part 3: polynomial / rational-function arithmetic =================
def ptrim(p):
    q = list(p)
    while q and q[-1] == 0:
        q.pop()
    return q
def pmul(a, b):
    if not a or not b:
        return []
    r = [F(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                r[i + j] += ai * bj
    return ptrim(r)
def padd(a, b):
    n = max(len(a), len(b))
    r = [F(0)] * n
    for i in range(len(a)): r[i] += a[i]
    for i in range(len(b)): r[i] += b[i]
    return ptrim(r)
def pneg(a): return [-c for c in a]
def psub(a, b): return padd(a, pneg(b))
def pderiv(a): return [c * i for i, c in enumerate(a)][1:] or []
def peval(a, x):
    v = F(0)
    for c in reversed(a):
        v = v * x + c
    return v
def pdivmod(a, b):
    # force exact Fraction arithmetic (int/int would silently degrade to float)
    a = ptrim([F(v) for v in list(a)])
    b = ptrim([F(v) for v in list(b)])
    db = len(b) - 1; lb = b[-1]
    if db < 0: raise ZeroDivisionError
    q = [F(0)] * max(len(a) - db, 1)
    while a and len(a) - 1 >= db:
        sh = len(a) - 1 - db
        c = a[-1] / lb
        q[sh] = c
        for i, bi in enumerate(b):
            a[sh + i] -= c * bi
        a = ptrim(a)
    return ptrim(q), ptrim(a)
def pgcd(a, b):
    a, b = ptrim(list(a)), ptrim(list(b))
    while b:
        _, r = pdivmod(a, b)
        a, b = b, r
    if a:
        s = a[-1]
        a = [c / s for c in a]
    return a
def rf_add(x, y): return (padd(pmul(x[0], y[1]), pmul(y[0], x[1])), pmul(x[1], y[1]))
def rf_sub(x, y): return rf_add(x, (pneg(y[0]), y[1]))
def rf_mul(x, y): return (pmul(x[0], y[0]), pmul(x[1], y[1]))
def rf_int(c): return ([F(c)], [F(1)])
D1 = [F(0), F(1)]           # the polynomial d
def rf_dpow(k): return ([F(1)] if k == 0 else ([F(0)] * k + [F(1)]), [F(1)])

def _primitive(p):
    """Scale p by a POSITIVE rational so it becomes a primitive integer poly.
    Positive scaling preserves all signs, so Sturm variations are unchanged."""
    L = 1
    for c in p:
        dd = c.denominator
        L = L * dd // math.gcd(L, dd)
    ri = [int(c * L) for c in p]
    g = 0
    for c in ri:
        g = math.gcd(g, abs(c))
    return [c // g for c in ri]

def sturm_chain(p):
    """Canonical Sturm chain of a squarefree polynomial p (Fraction coeffs).
    Each element is normalized to a primitive integer polynomial (positive
    scaling only), which keeps coefficients small (primitive PRS)."""
    ch = [_primitive(p), _primitive(pderiv(p))]
    while True:
        _, r = pdivmod(ch[-2], ch[-1])
        if not r:
            break
        ch.append(_primitive(pneg(r)))
    return ch
def variations(ch, x=None):
    signs = []
    for p in ch:
        v = peval(p, x) if x is not None else p[-1]  # x=None -> +infinity (lead coeff)
        if v != 0:
            signs.append(1 if v > 0 else -1)
    return sum(1 for i in range(len(signs) - 1) if signs[i] != signs[i + 1])
def roots_above(p, x0):
    """# distinct real roots of p in (x0, inf); None on chain failure.
    Runs Sturm on the squarefree part: roots of p = roots of sf."""
    g = pgcd(p, pderiv(p))
    if len(g) > 1:
        q, r = pdivmod(p, g)
        if r:
            return None
        p = q
    ch = sturm_chain(p)
    if len(ch[-1]) != 1:
        return None
    return variations(ch, x0) - variations(ch, None)

def verify_lemma(M_rf, expr_rf, name, dmin=28):
    """Prove M*expr >= 0 on [dmin, inf): exact division to a polynomial,
    then P(dmin) > 0 and no roots above dmin via own Sturm chain."""
    num = pmul(M_rf[0], expr_rf[0])
    den = pmul(M_rf[1], expr_rf[1])
    q, r = pdivmod(num, den)
    if r:
        return gate(name, False, "division not exact")
    L = 1
    for c in q:
        dd = c.denominator
        L = L * dd // math.gcd(L, dd)
    Pi = [int(c * L) for c in q]
    p28 = peval(Pi, dmin)
    if p28 <= 0:
        return gate(name, False, "P(%d)=%d" % (dmin, p28))
    n_roots = roots_above(Pi, dmin)
    if n_roots is None:
        return gate(name, False, "sturm chain failed")
    return gate(name, n_roots == 0, "deg=%d P(%d)=%d roots>%d: %d"
                % (len(Pi) - 1, dmin, p28, dmin, n_roots))

def sl_min_rf():
    Zl = (pmul([C2L], D1),
          pmul(psub(D1, [F(2)]), psub(pmul([C2L], D1), [F(1)])))
    Zl2 = rf_mul(Zl, Zl)
    term1 = rf_mul((psub(D1, [F(1)]), [F(1)]),
                   rf_sub(Zl, rf_mul(([F(1, 2)], [F(1)]), Zl2)))
    Da = psub(pmul(psub(D1, [F(2)]), psub(pmul([C1L], D1), [F(2)])), [F(1, 2)])
    Db = padd(pmul(psub(D1, [F(1)]), psub(pmul([C1L], D1), [F(2)])), [F(1, 2)])
    U2 = rf_sub(([F(1)], Da), ([F(1)], Db))
    term2 = rf_mul((pmul(psub(D1, [F(1)]), psub(D1, [F(1)])), [F(2)]), U2)
    return rf_sub(term1, term2)

SL_RF = sl_min_rf()

# ================= Part B: Lemma B' via own Sturm chain (stdlib) =============
# Claim: Sl_min(d) >= 1 + (29/50)/d for all d >= 28.
# Multiplier (positive on [28,inf), same shape as the parent kit's M_B):
#   M_B = d * ((d-2)(C2L*d-1))^2 * (2(d-2)(C1L*d-2)-1) * (2(d-1)(C1L*d-2)+1)
C_BP = F(29, 50)
mb1 = pmul(psub(D1, [F(2)]), psub(pmul([C2L], D1), [F(1)]))
mb2 = psub(pmul([F(2)], pmul(psub(D1, [F(2)]), psub(pmul([C1L], D1), [F(2)]))), [F(1)])
mb3 = padd(pmul([F(2)], pmul(psub(D1, [F(1)]), psub(pmul([C1L], D1), [F(2)]))), [F(1)])
fac_ok = (peval(mb1, 28) > 0 and roots_above(mb1, 28) == 0 and
          peval(mb2, 28) > 0 and roots_above(mb2, 28) == 0 and
          peval(mb3, 28) > 0 and roots_above(mb3, 28) == 0)
gate("M_Bp-factors-positive", fac_ok, "mb1/mb2/mb3 > 0 on [28,inf) via roots_above")
M_B = (pmul(pmul(D1, pmul(mb1, mb1)), pmul(mb2, mb3)), [F(1)])
exprBp = rf_sub(rf_sub(SL_RF, rf_int(1)), (pmul([C_BP], [F(1)]), D1))
verify_lemma(M_B, exprBp, "lemma-Bp-sturm")

# ================= Part C: Lemma B' via sympy real_roots (independent) =====
import sympy as sp
ds = sp.symbols('d', positive=True)
C1L_s, C2L_s = sp.Rational(243, 100), sp.Rational(86, 25)
Zl_s = C2L_s * ds / ((ds - 2) * (C2L_s * ds - 1))
term1_s = (ds - 1) * (Zl_s - Zl_s**2 / 2)
Da_s = (ds - 2) * (C1L_s * ds - 2) - sp.Rational(1, 2)
Db_s = (ds - 1) * (C1L_s * ds - 2) + sp.Rational(1, 2)
U2_s = 1 / Da_s - 1 / Db_s
term2_s = (ds - 1)**2 / 2 * U2_s
Sl_s = sp.cancel(term1_s - term2_s)
expr_s = sp.cancel(Sl_s - 1 - sp.Rational(29, 50) / ds)
P_s = sp.cancel(ds * ((ds - 2) * (C2L_s * ds - 1))**2 * (2 * Da_s) * (2 * Db_s) * expr_s)
gate("lemma-Bp-sympy-poly", sp.denom(P_s, ds) == 1 and sp.degree(P_s, ds) >= 1,
     "deg=%d" % sp.degree(P_s, ds))
P28_s = P_s.subs(ds, 28)
gate("lemma-Bp-sympy-P28", P28_s > 0, "P(28)=%s..." % str(P28_s)[:40])
rr = sp.real_roots(sp.Poly(P_s, ds))
n_ab = sum(1 for r in rr if r > 28)
gate("lemma-Bp-sympy-roots", n_ab == 0, "real roots %d, >28: %d" % (len(rr), n_ab))
xc_ok = True
for dv in [28, 29, 55, 100, 541, 1000, 3000]:
    v_std = peval(SL_RF[0], dv) / peval(SL_RF[1], dv)
    v_sym = Sl_s.subs(ds, dv)
    if sp.Rational(v_std.numerator, v_std.denominator) != v_sym:
        xc_ok = False
        print("  lane mismatch d=%d" % dv)
gate("lane-cross-check", xc_ok, "7 points: stdlib rf == sympy cancel, exact")
# informational: maximality of c at 1/200 granularity
expr_m = sp.cancel(Sl_s - 1 - sp.Rational(117, 200) / ds)
P_m = sp.cancel(ds * ((ds - 2) * (C2L_s * ds - 1))**2 * (2 * Da_s) * (2 * Db_s) * expr_m)
rrm = sp.real_roots(sp.Poly(P_m, ds))
n_abm = sum(1 for r in rrm if r > 28)
print("[INFO] c=117/200 (=29/50+1/200): P(28)>0? %s, roots>28: %d"
      % (bool(P_m.subs(ds, 28) > 0), n_abm))

# ================= Part D: new lower chain (exact) ==========================
xs = sp.symbols('x', positive=True)
FR_13_14 = F(13, 14)
FR_1651_1676 = F(1651, 1676)
gate("frac-1651-1676", C1L * 28 - 1 == F(1676, 25) and
     1 - 1 / (C1L * 28 - 1) == FR_1651_1676, "w(28) = 1651/1676")
gate("link-frac-C1L", C1L >= F(1, 2), "(d-2)/(C1L*d-1) <= 1/C1L iff C1L >= 1/2")
gate("frac-13-14-identity",
     sp.simplify((ds - 2) / ds - sp.Rational(13, 14) - (ds - 28) / (14 * ds)) == 0,
     "(d-2)/d = 13/14 + (d-28)/(14d)")
gate("w-mono-identity",
     sp.simplify((1 - 1 / (C1L_s * ds - 1)) - (1 - 1 / (C1L_s * 28 - 1))
                 - C1L_s * (ds - 28) / ((C1L_s * 28 - 1) * (C1L_s * ds - 1))) == 0,
     "w(d) - w(28) = C1L(d-28)/((C1L*28-1)(C1L*d-1)) >= 0 for d >= 28")
gate("chain-first-identity",
     sp.simplify(2 * (ds - 2) * (1 - 1 / (C1L_s * ds - 1)) * xs
                 - (2 * xs * (ds - 2) - 2 * xs / C1L_s)
                 - 2 * xs * (2 * C1L_s - 1) / (C1L_s * (C1L_s * ds - 1))) == 0,
     "2(d-2)w x - (2x(d-2) - 2x/C1L) = 2x(2C1L-1)/(C1L(C1L d-1)) >= 0 (x>0, C1L>=1/2)")
Kc = 2 * FR_13_14 * FR_1651_1676 * E_LO * C_BP
CL_NEW = 2 * A_LO + A_LO / C1L - Kc
gate("CL-new-positive", CL_NEW > 0,
     "Cl'=%.6f (old Cl=%.6f)" % (float(CL_NEW), float(CL_OLD)))
gate("CL-new-improves", CL_NEW < CL_OLD, "delta=%.6f" % float(CL_OLD - CL_NEW))
asm_first = asm_second = asm_total = True
for dv in [28, 29, 55, 100, 271, 1000, 3000, 10000]:
    w = 1 - 1 / (C1L * dv - 1)
    xlb = (E_LO - 1) + E_LO * C_BP / dv
    if 2 * (dv - 2) * w * (E_LO - 1) < A_LO * (dv - 2) - A_LO / C1L:
        asm_first = False
    if 2 * (dv - 2) * w * E_LO * C_BP / dv < Kc:
        asm_second = False
    if 2 * (dv - 2) * w * xlb < (A_LO * (dv - 2) - A_LO / C1L) + Kc:
        asm_total = False
gate("chain-assembly-samples", asm_first and asm_second and asm_total,
     "8 sample points, exact Fractions (first/second/total)")

# ================= Part E: new d0 table ====================================
EPS_LIST = ["1", "0.5", "0.2", "0.1", "0.05", "0.02", "0.01", "0.005", "0.003"]
D0_NEW = {}
imp_ok = True
for k in EPS_LIST:
    e = F(k)
    q = CL_NEW / (e - DALPHA)
    d0n = max(28, q.numerator // q.denominator + 1)
    D0_NEW[k] = d0n
    if not (28 <= d0n <= D0_OLD[k]):
        imp_ok = False
        print("  invalid: eps=%s new=%d old=%d" % (k, d0n, D0_OLD[k]))
gate("d0-new-table", imp_ok,
     "all eps: 28 <= d0' <= d0_old; e.g. 0.003: %d (old %d)"
     % (D0_NEW["0.003"], D0_OLD["0.003"]))

# ================= Part F: finite cross-checks (not part of the proof) =====
sys.set_int_max_str_digits(200000)

def I_d(dv, tv):
    N = tv * (dv - 1); n = (dv - 1) * (tv - 1)
    return (2 * (math.comb(N, tv) - math.comb(n, tv))
            - (tv - 1) * math.comb(n, tv - 1) - 2 * dv - tv + 3)

gate("anchor-10", I_d(10, 30) >= 0 and I_d(10, 31) < 0, "t_d(10)=31")
gate("anchor-1000", I_d(1000, 3433) >= 0 and I_d(1000, 3434) < 0, "t_d(1000)=3434")

def fl(x): return x.numerator // x.denominator
def ce(x): return -((-x.numerator) // x.denominator)

td_ok = True
for dv in [601, 700, 1000, 1500, 2000, 3000]:
    t = TD[dv]
    if not (I_d(dv, t - 1) >= 0 and I_d(dv, t) < 0):
        td_ok = False
        print("  td fail d=%d" % dv)
gate("td-table-exact-sample", td_ok, "6 entries checked by exact I_d")

spot_ok = True
for k in EPS_LIST:
    e = F(k); dv = D0_NEW[k]
    t0w = fl((A_LO - e) * dv)
    t1w = ce((A_HI + e) * dv)
    if not (I_d(dv, t0w) >= 0 and I_d(dv, t1w) < 0):
        spot_ok = False
        print("  spot fail eps=%s d=%d t0w=%d t1w=%d" % (k, dv, t0w, t1w))
gate("exact-spot-new-d0", spot_ok,
     "9 new-d0' boundary points, weak bracket (implied by theorem)")

strong_ok = True
for k in EPS_LIST:
    e = F(k); dv = D0_NEW[k]
    t0s = fl((A_HI - e) * dv)
    t1s = ce((A_LO + e) * dv)
    if not (I_d(dv, t0s) >= 0 and I_d(dv, t1s) < 0):
        strong_ok = False
        print("  [INFO] strong bracket fails at eps=%s d=%d" % (k, dv))
print("[INFO] strong bracket at new d0' boundary: %s"
      % ("all 9 pass" if strong_ok else "see lines above"))

sweep_ok = True; sweep_n = 0
for k in EPS_LIST:
    e = F(k); d0v = D0_NEW[k]
    for dv in range(max(d0v, 601), 3001):
        t0w = fl((A_LO - e) * dv)
        t1w = ce((A_HI + e) * dv)
        if not (t0w < TD[dv] <= t1w):
            sweep_ok = False
            print("  sweep fail eps=%s d=%d td=%d t0=%d t1=%d"
                  % (k, dv, TD[dv], t0w, t1w))
            break
        sweep_n += 1
    if not sweep_ok:
        break
gate("sweep-new-d0", sweep_ok,
     "%d (d,eps) points, weak bracket, exact Fractions" % sweep_n)
old_n = sum(3001 - max(D0_OLD[k], 601) for k in EPS_LIST)
print("[INFO] sweep coverage [601,3000]: old %d pts -> new %d pts" % (old_n, sweep_n))

# ================= Part G: output ==========================================
ALL_PASS = not FAILS
print()
if ALL_PASS:
    print("%d pass, 0 fail, elapsed %.1fs" % (len(GATES_PASS), time.time() - T0))
    res = {
        "experiment": "caps-slope-20261230-tighten-d0",
        "parent": "K8123 Theorem SLOPE (derive_slope.py + slope_universal.py, 18+32 gates)",
        "claim": ("Theorem SLOPE holds with d0'(eps) = max(28, floor(Cl'/(eps-DALPHA))+1); "
                  "upper side / window / eps<=1 / Kei-T inherited from parent kit"),
        "lemma_bp": "Sl_min >= 1 + (29/50)/d on [28,inf)",
        "c_lemma_bp": [29, 50],
        "Kc": [Kc.numerator, Kc.denominator],
        "Cl_new": [CL_NEW.numerator, CL_NEW.denominator],
        "Cl_new_float": float(CL_NEW),
        "Cl_old": CJ["Cl"],
        "d0_new": D0_NEW,
        "d0_old": D0_OLD,
        "gates_pass": GATES_PASS,
        "gates_fail": [],
        "all_pass": True,
        "elapsed_sec": round(time.time() - T0, 1),
    }
    with open(os.path.join(OUT, "d0_tight.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("ALL PASS -> d0_tight.json written")
else:
    print("FAIL: %s" % ", ".join(FAILS))
    sys.exit(1)
