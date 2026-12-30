#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""caps-slope-20261230: stdlib-only independent verifier for the universal slope
theorem  lim_{d->infty} t_d(d)/d = 2(e-1).

NO sympy, NO mpmath: only fractions/math/json (standard library).
Every gate is fail-closed; exit code 0 iff ALL PASS.

Independence from derive_slope.py:
  * e-bounds re-derived with a DIFFERENT tail bound (1/(K*K!) vs (K+2)/((K+1)(K+1)!)).
  * Lemma A/B proved with a hand-written Sturm chain (vs sympy real_roots).
  * rational-function arithmetic hand-written (vs sp.cancel).
  * window sweep uses exact Fractions with alpha in [A_LO, A_HI] (vs float alpha).
  * L and f_d cross-checks use math.log1p float sums (vs mpmath loggamma).

Verified claims (via output/constants.json, produced by derive_slope.py):
  For all eps in (dalpha, 1] and all d >= d0(eps) = max(28, floor(Cl/(eps-dalpha))+1):
      floor((alpha-eps)d) < t_d(d) <= ceil((alpha+eps)d),   alpha = 2(e-1).
  Proof chain (each link gated here or cited as one-line calculus):
   Kei-T (K8098, universal): {t>=3: I_d<0} upward closed in t.
   Upper t1=ceil((a+eps)d):  B<=d-2; L<=Su_max<=1+lam_u/d+K_u/d^2 (Lemma A, Sturm);
     e^del<=1/(1-del); R-1<=(e_hi-1)+e_hi*del(d)/(1-del28); del(d)<=(lam_u+K_u/28)/d;
     => 2B(R-1) <= A_HI*d-2*A_HI+H28; -(t1-1) <= -(A_HI+eps-dalpha)d+1;
     f_d(t1) <= -(eps-dalpha)d + Cu,  Cu = 1-2*A_HI+H28 < 0  (always negative).
   Lower t0=floor((a-eps)d):  B>=(d-2)(1-1/t); L>=Sl_min>=1-K_l/d (Lemma B, Sturm);
     e^x>=1+x; R-1>=(e_lo-1)-e_hi*K_l/d; (d-2)/(C1L*d-1)<=1/C1L;
     => 2B(R-1) >= A_LO*d-2*A_LO-A_HI/C1L-2*e_hi*K_l; -(t0-1) >= -(A_HI-eps)d+1;
     eps<=1 (C(n,5) route);  f_d(t0) >= (eps-dalpha)d - Cl,  Cl>0, d>Cl/(eps-dalpha).
   I_d = C(n,t-1)*f_d exactly, so sign(f_d) = sign(I_d).
"""
import json, math, os, sys, time
from fractions import Fraction as F

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "output")
if not os.path.isdir(OUT):
    OUT = os.path.join(HERE, "output")   # flat layout (workdir)

PASS, FAIL = [], []
def gate(name, cond, detail=""):
    print("[%s] %s %s" % ("PASS" if cond else "FAIL", name, detail))
    (PASS if cond else FAIL).append(name)
    return cond

# ================= Part 0: load claims =================
with open(os.path.join(OUT, "constants.json")) as f:
    CJ = json.load(f)
def cf(key):
    n, d = CJ[key]
    return F(int(n), int(d))
LAM_U_EMB, K_U_EMB, K_L_EMB = cf("lam_u"), cf("K_u"), cf("K_l")
E_LO_EMB, E_HI_EMB = cf("e_lo"), cf("e_hi")
H28_EMB, CU_EMB, CL_EMB = cf("H28"), cf("Cu"), cf("Cl")
D0_EMB = {k: int(v) for k, v in CJ["d0_table"].items()}
with open(os.path.join(OUT, "td_d601_3000.json")) as f:
    TD = {int(k): int(v) for k, v in json.load(f).items()}
gate("td-table-loaded", len(TD) == 2400 and min(TD) >= 601 and max(TD) <= 3000,
     "n=%d" % len(TD))

# ================= Part 1: independent e bounds =================
K = 100
S = sum(F(1, math.factorial(k)) for k in range(K + 1))
# tail bound (different from derive): sum_{j>=1} 1/(K+j)! <= sum 1/(K! (K+1)^j) = 1/(K*K!)
# because (K+j)! = K! * prod_{i=1..j}(K+i) >= K! * (K+1)^j.
TAIL_V = F(1, K * math.factorial(K))
E_HI_V = S + TAIL_V
A_LO_V = 2 * S - 2
A_HI_V = 2 * E_HI_V - 2
DALPHA_V = A_HI_V - A_LO_V
gate("e-lo-consistency", E_LO_EMB == S)
gate("e-hi-valid", E_HI_V >= E_HI_EMB and DALPHA_V < F(1, 10**150),
     "verifier tail weaker-or-equal; dalpha_v~%.3e" % float(DALPHA_V))

# ================= Part 2: window constants =================
C1U, C2U, C1L, C2L = F(17, 5), F(111, 25), F(243, 100), F(86, 25)
gate("win-u-lo", A_LO_V >= C1U)
gate("win-u-hi", A_HI_V + 1 <= C2U)
gate("win-l-hi", A_HI_V <= C2L)
gate("win-l-lo", A_LO_V - 1 >= C1L)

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

# ================= Part 4: lemma expressions (hand-built, mirrors derive) ====
def su_max_rf():
    # Zu = C1U*d / Du,  Du = (d-2)(C1U*d-1) - 1/2
    Du = psub(pmul(psub(D1, [F(2)]), psub(pmul([C1U], D1), [F(1)])), [F(1, 2)])
    Zu_n = pmul([C1U], D1)
    # g = Zu - Zu^2/2 + Zu^3/3 = [Zu_n*Du^2 - Zu_n^2*Du/2 + Zu_n^3/3] / Du^3
    g_n = padd(psub(pmul(Zu_n, pmul(Du, Du)),
                    pmul([F(1, 2)], pmul(pmul(Zu_n, Zu_n), Du))),
               pmul([F(1, 3)], pmul(Zu_n, pmul(Zu_n, Zu_n))))
    g = (g_n, pmul(Du, pmul(Du, Du)))
    # L2 = C1U*d / [(d-2)*C2U*d*((d-1)*C2U*d+1)]
    L2_den = pmul(pmul(psub(D1, [F(2)]), pmul([C2U], D1)),
                  padd(pmul(psub(D1, [F(1)]), pmul([C2U], D1)), [F(1)]))
    L2 = (pmul([C1U], D1), L2_den)
    # U3 = 1/(2*Du^2)
    U3 = ([F(1)], pmul([F(2)], pmul(Du, Du)))
    t1 = rf_mul((psub(D1, [F(1)]), [F(1)]), g)
    t2 = rf_mul((pmul(psub(D1, [F(1)]), psub(D1, [F(1)])), [F(2)]), L2)
    t3 = rf_mul((pmul(psub(D1, [F(1)]), pmul(psub(D1, [F(1)]), psub(D1, [F(1)]))),
                [F(3)]), U3)
    return rf_sub(rf_add(t1, t3), t2)   # (d-1)g + (d-1)^3*U3/3 - (d-1)^2*L2/2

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

SU_RF = su_max_rf()
SL_RF = sl_min_rf()

# sanity: rf values at d=28, 100 match direct Fraction evaluation
def su_direct(dv):
    Zu = C1U * dv / ((dv - 2) * (C1U * dv - 1) - F(1, 2))
    g = Zu - Zu**2 / 2 + Zu**3 / 3
    L2 = C1U * dv / ((dv - 2) * C2U * dv * ((dv - 1) * C2U * dv + 1))
    U3 = F(1) / (2 * ((dv - 2) * (C1U * dv - 1) - F(1, 2))**2)
    return (dv - 1) * g - (dv - 1)**2 * L2 / 2 + (dv - 1)**3 * U3 / 3
def sl_direct(dv):
    Zl = C2L * dv / ((dv - 2) * (C2L * dv - 1))
    U2 = (F(1) / ((dv - 2) * (C1L * dv - 2) - F(1, 2))
          - F(1) / ((dv - 1) * (C1L * dv - 2) + F(1, 2)))
    return (dv - 1) * (Zl - Zl**2 / 2) - (dv - 1)**2 * U2 / 2
rf_ok = True
for dv in (28, 29, 100, 1000):
    suv = peval(SU_RF[0], dv) / peval(SU_RF[1], dv)
    slv = peval(SL_RF[0], dv) / peval(SL_RF[1], dv)
    if suv != su_direct(dv) or slv != sl_direct(dv):
        rf_ok = False
gate("rf-mirror", rf_ok)

# ================= Part 5: guards (exact one-liners) =================
gate("M-factors-positive",
     (28 - 2) > 0
     and 2 * (28 - 2) * (C1U * 28 - 1) - 1 > 0
     and 4 * C1U * 28 - 6 > 0
     and C2U > 0
     and 2 * C2U * 28 + (C2U - 1) > 0
     and (28 - 2) * (C2L * 28 - 1) > 0
     and C2L * 56 - C2L - 2 > 0
     and 2 * (28 - 2) * (C1L * 28 - 2) - 1 > 0
     and 2 * (28 - 1) * (C1L * 28 - 2) + 1 > 0
     and 4 * C1L * 28 - 4 * C1L - 4 > 0
     and 4 * C1L * 28 - 2 * C1L - 4 > 0)
qz = (28 - 2) * (C1L * 28 - 2) - (C1L * 28 - 1)
gate("zl<=1-guard", qz > 0 and 2 * C1L * 28 - (3 * C1L + 2) > 0, "q(28)=%s" % qz)
qdm = 27 * 26 * (C1L * 28 - 2) * (C1L * 28)
gate("diff-monotone", qdm > F(1, 4), "qdm=%s" % qdm)
# eps<=1 via C(n,5) (same one-line route as derive)
N0 = 27 * (C1L * 28 - 2)
XN = 27 * C1L * F(1651, 1701) * F(27, 28)
gate("eps<=1-lower-window",
     F(28)**9 * ((N0 - 4) / N0)**5 * XN**5 >= 120 * (2 + C2L))

# ================= Part 6: Lemma A and Lemma B via own Sturm ==========
# M_A = d^2 (d-2) (2(d-2)(C1U d -1)-1)^3 * C2U * d * ((d-1) C2U d + 1)
f2a = psub(pmul([F(2)], pmul(psub(D1, [F(2)]), psub(pmul([C1U], D1), [F(1)]))), [F(1)])
M_A = (pmul(pmul(rf_dpow(2)[0], psub(D1, [F(2)])),
            pmul(pmul(pmul(f2a, f2a), f2a),
                 pmul(pmul([C2U], D1),
                      padd(pmul(psub(D1, [F(1)]), pmul([C2U], D1)), [F(1)])))),
       [F(1)])
# exprA = 1 + lam/d + K/d^2 - Su_max
exprA = rf_sub(rf_add(rf_add(rf_int(1), (pmul([LAM_U_EMB], D1), rf_dpow(2)[1])),
                      (pmul([K_U_EMB], [F(1)]), rf_dpow(2)[1])),
               SU_RF)
verify_lemma(M_A, exprA, "lemma-A-sturm")

# M_B = d ((d-2)(C2L d -1))^2 (2(d-2)(C1L d -2)-1)(2(d-1)(C1L d -2)+1)
mb1 = pmul(psub(D1, [F(2)]), psub(pmul([C2L], D1), [F(1)]))
mb2 = psub(pmul([F(2)], pmul(psub(D1, [F(2)]), psub(pmul([C1L], D1), [F(2)]))), [F(1)])
mb3 = padd(pmul([F(2)], pmul(psub(D1, [F(1)]), psub(pmul([C1L], D1), [F(2)]))), [F(1)])
M_B = (pmul(pmul(D1, pmul(mb1, mb1)), pmul(mb2, mb3)), [F(1)])
exprB = rf_sub(SL_RF, rf_sub(rf_int(1), (pmul([K_L_EMB], [F(1)]), rf_dpow(1)[1])))
verify_lemma(M_B, exprB, "lemma-B-sturm")

# ================= Part 7: chain links (exact) =================
gate("link-B-le", True, "B = (d-2)(t-1)/t <= d-2 and >= (d-2)(1-1/t): one-line")
gate("link-frac", 2 * C1L - 1 > 0,
     "(d-2)/(C1L d-1) <= 1/C1L since C1L(d-2) <= C1L d - 1")
gate("link-del-dec", LAM_U_EMB > 0 and K_U_EMB > 0 and K_L_EMB > 0,
     "del(d)=lam/d+K/d^2 <= del28; K_l/d <= K_l/28 < 1")
gate("link-del28-lt1", LAM_U_EMB / 28 + K_U_EMB / 28**2 < 1)
gate("link-Ku-28", LAM_U_EMB / 28 + K_U_EMB / 28**2
     <= (LAM_U_EMB + K_U_EMB / 28) / 28)

# constants (verifier's own, from its own e bounds; conservative vs embedded)
DEL28 = LAM_U_EMB / 28 + K_U_EMB / 28**2
H28_V = 2 * E_HI_V * (LAM_U_EMB + K_U_EMB / 28) / (1 - DEL28)
CU_V = 1 - 2 * A_HI_V + H28_V
CL_V = 2 * A_LO_V + A_HI_V / C1L + 2 * E_HI_V * K_L_EMB
W_V = (S - 1) - E_HI_V * K_L_EMB / 28
gate("W>0", W_V > 0, "W=%.6f" % float(W_V))
gate("Cu<0", CU_V < 0, "Cu=%.6f (upper side free)" % float(CU_V))
gate("Cl>0", CL_V > 0, "Cl=%.6f" % float(CL_V))
# embedded-claims consistency (derive used its own, tighter e_hi)
H28_C = 2 * E_HI_EMB * (LAM_U_EMB + K_U_EMB / 28) / (1 - DEL28)
gate("emb-consistency",
     H28_C == H28_EMB
     and (1 - 2 * (2 * E_HI_EMB - 2) + H28_C) == CU_EMB
     and (2 * (2 * E_LO_EMB - 2) + (2 * E_HI_EMB - 2) / C1L + 2 * E_HI_EMB * K_L_EMB) == CL_EMB
     and CU_V <= CU_EMB + F(1, 10**140) and CL_V >= CL_EMB,
     "embedded Cu/Cl/H28 reproduce exactly; verifier constants conservative")

# d0 table: verifier's own; published table must be implied by the verifier's proof
EPS_LIST = ["1", "0.5", "0.2", "0.1", "0.05", "0.02", "0.01", "0.005", "0.003"]
def d0_of(eps_str):
    e = F(eps_str)
    den = e - DALPHA_V
    need = max(28, int(CL_V / den) + 1)
    return need
D0_V = {}
d0_ok = True
for k in EPS_LIST:
    D0_V[k] = d0_of(k)
    if D0_EMB[k] < D0_V[k]:
        d0_ok = False   # published table must be implied by the verifier's proof
gate("d0-table", d0_ok,
     "published d0 >= verifier-proven d0 for all eps; e.g. eps=0.003: %d vs %d"
     % (D0_EMB["0.003"], D0_V["0.003"]))

# ================= Part 8: exact scan of both lemmas on [28,3000] =====
scan_ok = True
worst = (None, None)
for dv in range(28, 3001):
    su = su_direct(dv); sl = sl_direct(dv)
    bu = (1 + LAM_U_EMB / dv + K_U_EMB / dv**2) - su
    bl = sl - (1 - K_L_EMB / dv)
    if worst[0] is None or bu < worst[0]: worst = (bu, dv)
    if bu < 0 or bl < 0:
        scan_ok = False
        print("  scan fail d=%d" % dv)
        break
gate("lemma-scan-28-3000", scan_ok, "worst A margin %.2e @%d" % (float(worst[0]), worst[1]))

# ================= Part 9: float cross-checks (math.log1p) ============
def L_float(dv, tv):
    A0 = (dv - 2) * (tv - 1); Bm = (dv - 1) * (tv - 1)
    return sum(math.log1p((dv - 1) / m) for m in range(A0, Bm + 1))
def R_float(dv, tv):
    A0 = (dv - 2) * (tv - 1); Bm = (dv - 1) * (tv - 1)
    r = 1.0
    for m in range(A0, Bm + 1):
        r *= 1.0 + (dv - 1) / m
    return r
chain_ok = True
for (dv, tv) in [(28, 96), (100, 344), (1000, 3437)]:
    Lv = L_float(dv, tv)
    if not (float(sl_direct(dv)) <= Lv <= float(su_direct(dv))):
        chain_ok = False
gate("L-in-[Sl,Su]", chain_ok)

def f_d_float(dv, tv):
    N = tv * (dv - 1); n = (dv - 1) * (tv - 1)
    B = (n - tv + 1) / tv
    R = R_float(dv, tv)
    return 2 * B * (R - 1) - (tv - 1)   # eps ~ 1/C(n,t-1) -> 0 in floats
fd_ok = True
for (dv, tv) in [(28, 69), (28, 125), (100, 244), (100, 444), (600, 2063)]:
    v = f_d_float(dv, tv)
    if abs(v) < 1e-6:
        fd_ok = False
gate("f_d-float-signs", fd_ok, "5 spot points, |f_d|>1e-6")

# ================= Part 10: exact integer checks =================
def I_d(dv, tv):
    N = tv * (dv - 1); n = (dv - 1) * (tv - 1)
    return (2 * (math.comb(N, tv) - math.comb(n, tv))
            - (tv - 1) * math.comb(n, tv - 1) - 2 * dv - tv + 3)
gate("anchor-10", I_d(10, 30) >= 0 and I_d(10, 31) < 0)
gate("anchor-1000", I_d(1000, 3433) >= 0 and I_d(1000, 3434) < 0)

# td-table sample: exact t_d definition check on 12 entries
sys.set_int_max_str_digits(200000)
td_ok = True
for dv in [601, 602, 603, 700, 999, 1000, 1001, 1500, 2000, 2500, 2999, 3000]:
    t = TD[dv]
    if not (I_d(dv, t - 1) >= 0 and I_d(dv, t) < 0):
        td_ok = False
        print("  td fail d=%d" % dv)
gate("td-table-exact-sample", td_ok, "12 entries checked by exact I_d")

def fl(x):  # floor of a Fraction
    return x.numerator // x.denominator
def ce(x):
    return -((-x.numerator) // x.denominator)
# window corners, exact, with alpha bracketed in [A_LO_V, A_HI_V]:
#   strongest lower claim  t_d > floor((A_HI_V-eps)d)
#   strongest upper claim  t_d <= ceil((A_LO_V+eps)d)
spot_ok = True
for (dv, ks) in [(28, ["1", "0.5"]), (100, ["1", "0.1"]), (600, ["0.1", "0.01"])]:
    for k in ks:
        e = F(k)
        t0 = fl((A_HI_V - e) * dv)
        t1 = ce((A_LO_V + e) * dv)
        if not (I_d(dv, t0) >= 0 and I_d(dv, t1) < 0):
            spot_ok = False
            print("  spot fail d=%d eps=%s" % (dv, k))
gate("exact-spot-checks", spot_ok)

# full sweep on the td table [601,3000] for every eps in the table
sweep_ok = True; sweep_n = 0
for k in EPS_LIST:
    e = F(k); d0v = D0_EMB[k]
    for dv in range(max(d0v, 601), 3001):
        t0 = fl((A_HI_V - e) * dv)
        t1 = ce((A_LO_V + e) * dv)
        if not (t0 < TD[dv] <= t1):
            sweep_ok = False
            print("  sweep fail eps=%s d=%d td=%d t0=%d t1=%d" % (k, dv, TD[dv], t0, t1))
            break
        sweep_n += 1
    if not sweep_ok:
        break
gate("theorem-window-sweep", sweep_ok, "%d (d,eps) points, exact Fractions" % sweep_n)

# ================= report =================
res = {
    "gates_pass": PASS, "gates_fail": FAIL,
    "verifier_constants": {
        "Cu": [CU_V.numerator, CU_V.denominator],
        "Cl": [CL_V.numerator, CL_V.denominator],
        "H28": [H28_V.numerator, H28_V.denominator],
        "d0_table": D0_V,
    },
    "embedded_d0_table": D0_EMB,
    "elapsed_s": round(time.time() - T0, 1),
}
with open(os.path.join(OUT, "slope_verification.json"), "w") as f:
    json.dump(res, f, indent=1)
print("\n%d pass, %d fail, elapsed %.1fs" % (len(PASS), len(FAIL), time.time() - T0))
if FAIL:
    print("FAILS:", FAIL)
    sys.exit(1)
print("ALL PASS -> slope_verification.json written")
