#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""boxuniform_verify.py — independent verification of Theorem EU (box-uniform window).

V1: constants regression vs constants_box.json (K, kappa, C_u, C_l, d0 table).
V2: e-sandwich (exact): e in (S_400, S_400 + 402/(401*401!)) subset (S_100, E_HIr(100)),
    hence v_true = e-1 in (VLO, VHI) -- machine-proven with Fractions.
V3: plumbing regression: from-scratch scalar Fraction implementation of the documented
    piece formulas vs the RF/Poly machinery of boxuniform_derive.py, exact equality
    on a (d, v) grid (Lbar, Llow, R+, R-).
V4: semantic sandwich at the TRUE e (mpmath, 90 digits): log R(t+_eps) <= Lbar(d,v),
    log R(t-_eps) >= Llow(d,v), and both inner links
    e^(1+delta) - 1 <= v + (1+v)(1+kap/d)delta,  e^Llow - 1 >= v + (1+v)(Llow-1)
    for d in [28,300] step, eps in {0.001, 0.5, 1}. Validates the t-window width
    convention inherited from BETA against real binomial ratios.
V5: instance check (exact big integers): for eps in {1,1/2,1/5,1/10,1/20,1/50,1/100}
    and d in {d0(eps), d0+1, 2*d0}: f_d(ceil(x+eps)) < 0 and f_d(floor(x-eps)) > 0
    with x bracketed exactly via the V2 e-sandwich.
V6: eps-term spot check: (2d+t-3)/C(n,t-1) <= KE/d^9 at d in {28,40}, t = worst in window.
V7: gate polynomial spot check: every gate poly >= 0 (strict where required) by direct
    exact evaluation on a (d, v) grid -- cross-checks the y-shift/box method.
V8: d0 table recompute from C.

All checks exact unless explicitly marked mpmath (V4).
"""
import io, json, math, sys, time, contextlib
sys.set_int_max_str_digits(2000000)
from fractions import Fraction as Fr
import mpmath as mp

T0 = time.time()
RES = []
def check(name, ok, info=""):
    RES.append({"check": name, "pass": bool(ok), "info": str(info)})
    print(("PASS " if ok else "FAIL ") + name + ("  " + str(info) if info else ""), flush=True)
    return ok

# ================= run the derivation in a namespace (7s) =================
print("re-running boxuniform_derive.py in-process ...", flush=True)
NS = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("boxuniform_derive.py").read(), NS)
assert NS["GATES"] and all(g["pass"] for g in NS["GATES"]), "derive gates must all pass"
print("derive: %d/%d gates PASS (%.0fs)" % (sum(g['pass'] for g in NS['GATES']), len(NS['GATES']), time.time()-T0), flush=True)

# pulled from the derive namespace
VLO, VHI, DV = NS["VLO"], NS["VHI"], NS["DV"]
K, kap, C_u, C_l, KE, C = NS["K"], NS["kap"], NS["C_u"], NS["C_l"], NS["KEr"], NS["C_final"]
E_LOr, E_HIr = NS["E_LOr"], NS["E_HIr"]
Lbar, Llow, Rplus, Rminus, delta = NS["Lbar"], NS["Llow"], NS["Rplus"], NS["Rminus"], NS["delta"]
NL, DL, NLl, DLl, Nm, Dm = NS["NL"], NS["DL"], NS["NLl"], NS["DLl"], NS["Nm"], NS["Dm"]
Np, Dp = NS["Np"], NS["Dp"]
XN, T1N, U1N = NS["XN"], NS["T1N"], NS["U1N"]
rf_eval = NS["rf_eval"]

# ================= V1: constants regression =================
j = json.load(open("../output/constants_box.json"))
c = j["constants"]
def fr2(pair):
    return Fr(pair[0], pair[1])
v1 = (fr2(c["K"]) == Fr(18, 25) and fr2(c["kappa"]) == Fr(126, 341)
      and fr2(c["C_u"]) == Fr(187, 100) and fr2(c["C_l"]) == Fr(393, 100)
      and fr2(c["KE"]) == KE and fr2(c["C"]) == C
      and fr2(c["VLO"]) == VLO and fr2(c["VHI"]) == VHI
      and c["d0_table"] == {"1": 28, "1/2": 28, "1/5": 28, "1/10": 40,
                            "1/20": 79, "1/50": 197, "1/100": 394}
      and j["all_pass"] and len(j["gates"]) == 34)
check("V1: constants regression (K=18/25, kap=126/341, Cu=187/100, Cl=393/100, d0 table)", v1)

# ================= V2: e-sandwich (exact) =================
S = lambda n: sum(Fr(1, math.factorial(k)) for k in range(n + 1))
S100, S400 = S(100), S(400)
tail400 = Fr(402, 401 * math.factorial(401))          # sum_{k>=401} 1/k! <= 1/401! * 402/401
# proof of tail bound: for j >= 1, (401+j)! = 401! * 402*...*(401+j) >= 401! * 402^j
# so sum_{k>=401} 1/k! <= 1/401! * sum_{j>=0} 402^-j = 402/(401*401!)
e_num_lo, e_num_hi = S400, S400 + tail400              # e in (e_num_lo, e_num_hi)
box_ok = (S100 < S400 and e_num_hi < E_HIr and E_LOr == S100)
check("V2: e in (S400, S400+402/(401*401!)) subset (S100, E_HIr(100)) => v_true in box",
      box_ok, "e_hi(400)-e_lo(400) ~ %.3e; box width ~ %.3e" %
      (float(tail400), float(DV)))

# ================= V3: plumbing regression (from-scratch scalar formulas) =================
def scalar_pieces(dd, vv):
    """Independent from-scratch implementation of the documented piece formulas."""
    x = 2 * vv * dd + (1 + 3 * vv - 6 * vv * vv) / (2 * vv)
    cc = Fr(dd - 1)
    a0 = (dd - 2) * x - Fr(1, 2)
    b0 = cc * x + Fr(1, 2)
    P1 = 2 * cc * x
    P2 = 2 * (dd - 2) * x
    S4 = sum(Fr(1, k * cc ** k) for k in range(1, 5))
    xtail = (1 / cc) ** 5 / (5 * (1 - 1 / cc))
    log1p_hi = (6 * P1 ** 2 - 3 * P1 + 2) / (6 * P1 ** 3)
    logm1_hi = (2 * P2 - 1) / (2 * P2 * (P2 - 1))
    pA = cc * (S4 + xtail + log1p_hi + logm1_hi)
    Phi_hi = lambda m: (30 * cc ** 2 * m ** 4 - 10 * cc ** 3 * m ** 3 + 5 * cc ** 4 * m ** 2
                        + 3 * cc ** 5 * m + 12 * cc ** 6) / (60 * m ** 5)
    Phi_lo = lambda m: (30 * cc ** 2 * m ** 4 - 10 * cc ** 3 * m ** 3 + 5 * cc ** 4 * m ** 2
                        - Fr(15, 2) * cc ** 5 * m) / (60 * m ** 5)
    pB = Phi_hi(b0) - Phi_lo(a0)
    VdtA = cc * (2 * dd - 3) / (2 * a0 * b0)
    VdtB = (dd - 2) * (2 * x + 1) * cc ** 2 / a0 ** 3 + cc ** 2 / (2 * b0 ** 2)
    Emax = (x + 2) * cc * (2 * a0 + cc) / (24 * a0 ** 3)
    Lb = pA + pB + VdtA + VdtB + Emax
    # lower
    u1 = x - 2
    a1 = (dd - 2) * u1 - Fr(1, 2)
    b1 = cc * u1 + Fr(1, 2)
    Q1 = 2 * cc * u1
    Q2 = 2 * (dd - 2) * u1
    log1p_lo = (2 * Q1 - 1) / (2 * Q1 ** 2)
    pA_l = cc * (S4 + log1p_lo + 1 / Q2)
    pB_l = Phi_lo(b1) - Phi_hi(a1)
    VdtA_l = cc * (2 * dd - 3) / (2 * a1 * b1)
    VdtB_l = (dd - 2) * (2 * u1 + 1) * cc ** 2 / a1 ** 3 + cc ** 2 / (2 * b1 ** 2)
    Emax_l = x * cc * (2 * a1 + cc) / (24 * a1 ** 3)
    Lw = pA_l + pB_l - VdtA_l - VdtB_l - Emax_l
    return x, Lb, Lw

def scalar_R(dd, vv):
    x, Lb, Lw = scalar_pieces(dd, vv)
    dl = Lb - 1
    Bbar = (dd - 2) * (x + 1) / (x + 2)
    inner = vv + (1 + vv) * (1 + kap / dd) * dl
    Rp = 2 * Bbar * inner - (x - 1)
    Blo = (dd - 2) * (x - 3) / (x - 2)
    inner_l = vv + (1 + vv) * (Lw - 1)
    Rm = 2 * Blo * inner_l - (x - 1)
    return Lb, Lw, Rp, Rm

vg = [VLO, VLO + DV / 3, VHI]
dg = [28, 29, 50, 100, 500, 1000]
bad = 0
for dd in dg:
    for vv in vg:
        Lb, Lw, Rp, Rm = scalar_R(dd, vv)
        if rf_eval(Lbar, dd, vv) != Lb: bad += 1; print("Lbar mismatch", dd)
        if rf_eval(Llow, dd, vv) != Lw: bad += 1; print("Llow mismatch", dd)
        if rf_eval(Rplus, dd, vv) != Rp: bad += 1; print("R+ mismatch", dd)
        if rf_eval(Rminus, dd, vv) != Rm: bad += 1; print("R- mismatch", dd)
check("V3: plumbing regression (18 grid points, exact Fraction equality)", bad == 0,
      "Lbar/Llow/R+/R- identical between RF machinery and from-scratch scalar formulas")

# ================= V4: semantic sandwich at true e (mpmath) =================
mp.mp.dps = 90
def mp_pieces(dd, vv):
    x = 2 * vv * dd + (1 + 3 * vv - 6 * vv * vv) / (2 * vv)
    cc = dd - 1
    a0 = (dd - 2) * x - mp.mpf(1) / 2
    b0 = cc * x + mp.mpf(1) / 2
    P1 = 2 * cc * x
    P2 = 2 * (dd - 2) * x
    S4 = sum(1 / (k * cc ** k) for k in range(1, 5))
    xtail = (1 / cc) ** 5 / (5 * (1 - 1 / cc))
    log1p_hi = (6 * P1 ** 2 - 3 * P1 + 2) / (6 * P1 ** 3)
    logm1_hi = (2 * P2 - 1) / (2 * P2 * (P2 - 1))
    pA = cc * (S4 + xtail + log1p_hi + logm1_hi)
    Phi_hi = lambda m: (30 * cc ** 2 * m ** 4 - 10 * cc ** 3 * m ** 3 + 5 * cc ** 4 * m ** 2
                        + 3 * cc ** 5 * m + 12 * cc ** 6) / (60 * m ** 5)
    Phi_lo = lambda m: (30 * cc ** 2 * m ** 4 - 10 * cc ** 3 * m ** 3 + 5 * cc ** 4 * m ** 2
                        - mp.mpf(15) / 2 * cc ** 5 * m) / (60 * m ** 5)
    pB = Phi_hi(b0) - Phi_lo(a0)
    VdtA = cc * (2 * dd - 3) / (2 * a0 * b0)
    VdtB = (dd - 2) * (2 * x + 1) * cc ** 2 / a0 ** 3 + cc ** 2 / (2 * b0 ** 2)
    Emax = (x + 2) * cc * (2 * a0 + cc) / (24 * a0 ** 3)
    Lb = pA + pB + VdtA + VdtB + Emax
    u1 = x - 2
    a1 = (dd - 2) * u1 - mp.mpf(1) / 2
    b1 = cc * u1 + mp.mpf(1) / 2
    Q1 = 2 * cc * u1
    Q2 = 2 * (dd - 2) * u1
    log1p_lo = (2 * Q1 - 1) / (2 * Q1 ** 2)
    pA_l = cc * (S4 + log1p_lo + 1 / Q2)
    pB_l = Phi_lo(b1) - Phi_hi(a1)
    VdtA_l = cc * (2 * dd - 3) / (2 * a1 * b1)
    VdtB_l = (dd - 2) * (2 * u1 + 1) * cc ** 2 / a1 ** 3 + cc ** 2 / (2 * b1 ** 2)
    Emax_l = x * cc * (2 * a1 + cc) / (24 * a1 ** 3)
    Lw = pA_l + pB_l - VdtA_l - VdtB_l - Emax_l
    return x, Lb, Lw

def logR(dd, t):
    N = t * (dd - 1)
    n = (dd - 1) * (t - 1)
    return mp.log(mp.binomial(N, t)) - mp.log(mp.binomial(n, t))

v_true = mp.e - 1
kapm = mp.mpf(kap.numerator) / kap.denominator
v4_bad = 0; v4_n = 0
for dd in list(range(28, 301, 8)) + [1000]:
    x, Lb, Lw = mp_pieces(dd, v_true)
    dl = Lb - 1
    # inner links at v = e-1 (semantic core)
    lhs_u = mp.e ** (1 + dl) - 1
    rhs_u = v_true + (1 + v_true) * (1 + kapm / dd) * dl
    if lhs_u > rhs_u * (1 + mp.mpf(10) ** -70): v4_bad += 1; print("upper inner link FAIL", dd)
    lhs_l = mp.e ** Lw - 1
    rhs_l = v_true + (1 + v_true) * (Lw - 1)
    if lhs_l < rhs_l * (1 - mp.mpf(10) ** -70): v4_bad += 1; print("lower inner link FAIL", dd)
    v4_n += 2
    for eps in [mp.mpf('0.001'), mp.mpf(1) / 2, mp.mpf(1)]:
        tp = int(mp.ceil(x + eps))
        tm = int(mp.floor(x - eps))
        if logR(dd, tp) > Lb * (1 + mp.mpf(10) ** -70):
            v4_bad += 1; print("logR(t+) > Lbar FAIL", dd, eps)
        if logR(dd, tm) < Lw * (1 - mp.mpf(10) ** -70):
            v4_bad += 1; print("logR(t-) < Llow FAIL", dd, eps)
        v4_n += 2
check("V4: semantic sandwich at true e (%d mpmath checks)" % v4_n, v4_bad == 0,
      "logR(t+_eps)<=Lbar, logR(t-_eps)>=Llow, both inner links, d in [28,300]step8+[1000]")

# ================= V5: instance check (exact integers) =================
def f_d(dd, t):
    N = t * (dd - 1)
    n = (dd - 1) * (t - 1)
    B = Fr(dd - 2) * Fr(t - 1, t)
    R = Fr(math.comb(N, t), math.comb(n, t))
    eps = Fr(2 * dd + t - 3, math.comb(n, t - 1))
    return 2 * B * (R - 1) - (t - 1) - eps

eL, eH = e_num_lo, e_num_hi            # e in (eL, eH)
beta_of = lambda ee: (-6 * ee * ee + 15 * ee - 8) / (2 * (ee - 1))
v5_bad = 0; v5_n = 0; margins = []
for eps in [Fr(1), Fr(1, 2), Fr(1, 5), Fr(1, 10), Fr(1, 20), Fr(1, 50), Fr(1, 100)]:
    d0 = max(28, int(C / eps) + 1)
    for dd in [d0, d0 + 1, 2 * d0]:
        # x = 2(e-1)d + beta(e), e in (eL, eH), beta decreasing
        x_lo = 2 * (eL - 1) * dd + beta_of(eH)
        x_hi = 2 * (eH - 1) * dd + beta_of(eL)
        tp_lo, tp_hi = math.ceil(x_lo + eps), math.ceil(x_hi + eps)
        tm_lo, tm_hi = math.floor(x_lo - eps), math.floor(x_hi - eps)
        if tp_lo != tp_hi or tm_lo != tm_hi:
            print("integer undetermined", dd, eps, tp_lo, tp_hi, tm_lo, tm_hi)
            v5_bad += 1
            continue
        tp, tm = tp_lo, tm_lo
        fp = f_d(dd, tp)
        fm = f_d(dd, tm)
        margins.append((float(fp), float(fm)))
        if not (fp < 0 and fm > 0):
            v5_bad += 1; print("instance FAIL", dd, eps, tp, tm, float(fp), float(fm))
        v5_n += 1
check("V5: instance check (%d exact f_d evaluations)" % v5_n, v5_bad == 0,
      "f_d(ceil(x+eps))<0 and f_d(floor(x-eps))>0 at d in {d0,d0+1,2d0} for 7 eps values; "
      "min upper margin %.3e, min lower margin %.3e" %
      (min(m[0] for m in margins), min(m[1] for m in margins)))

# ================= V6: eps-term spot check =================
v6_bad = 0
for dd in [28, 40, 100]:
    x_hi = 2 * (eH - 1) * dd + beta_of(eL)
    t = int(x_hi) + 2                    # worst t in upper window (t <= x+2)
    n = (dd - 1) * (t - 1)
    epst = Fr(2 * dd + t - 3, math.comb(n, t - 1))
    if epst > KE / dd ** 9:
        v6_bad += 1; print("eps-term FAIL", dd, t)
check("V6: eps-term <= KE/d^9 (d=28,40,100, worst t)", v6_bad == 0)

# ================= V7: gate polynomial spot check =================
import sympy as sp
d, v = sp.symbols('d v')
def pev(P, dd, vv):
    """exact Fraction value of Poly(d,v) at (dd, vv)"""
    s = Fr(0)
    for m, coef in P.terms():
        s += Fr(int(coef.p), int(coef.q)) * dd ** int(m[0]) * vv ** int(m[1])
    return s

gate_polys = [
    ("G1", NL - DL, False), ("G1b", SR_KDL := sp.Rational(K.numerator, K.denominator) * DL - d * (NL - DL), False),
    ("G3", sp.Rational(C_u.numerator, C_u.denominator) * Dp - d * Np, False),
    ("G4", sp.Rational(C_l.numerator, C_l.denominator) * Dm + d * Nm, False),
    ("G7", 2 * NLl - DLl, False),
    ("G8a", NS["P_"](XN - 2 * v * (3 * d + 1)), False),
    ("G8b", NS["P_"](U1N - 2 * v * (3 * d + 1)), False),
    ("G8d", NS["P_"](4 * d * v * (1 + v) - 566 * (1 + v - 6 * v**2)), False),
    ("G8e", NS["P_"](6 * v**2 - 3 * v - 1), True),
]
v7_bad = 0; v7_n = 0
for name, P, strict in gate_polys:
    P = NS["P_"](P)
    for dd in [28, 29, 100, 10000, 10**6]:
        for vv in [VLO, VLO + DV / 2, VHI]:
            val = pev(P, dd, vv)
            ok = val > 0 if strict else val >= 0
            v7_n += 1
            if not ok:
                v7_bad += 1; print("gate spot FAIL", name, dd, float(val))
check("V7: gate poly spot check (%d exact evaluations)" % v7_n, v7_bad == 0,
      "all gate polys >= 0 (G8e > 0) by direct evaluation, d up to 10^6")

# ================= V8: d0 table recompute =================
v8_ok = True
for eps in [Fr(1), Fr(1, 2), Fr(1, 5), Fr(1, 10), Fr(1, 20), Fr(1, 50), Fr(1, 100)]:
    d0 = max(28, int(C / eps) + 1)
    v8_ok = v8_ok and (d0 == {"1": 28, "1/2": 28, "1/5": 28, "1/10": 40,
                              "1/20": 79, "1/50": 197, "1/100": 394}[str(eps)])
check("V8: d0 table recompute from C", v8_ok)

npass = sum(1 for r in RES if r["pass"])
print("\nverify: %d/%d PASS (%.0fs)" % (npass, len(RES), time.time() - T0), flush=True)
json.dump({"theorem": "EU-verify", "checks": RES, "all_pass": npass == len(RES)},
          open("../output/verify_results.json", "w"), indent=1)
print("wrote ../output/verify_results.json", flush=True)
sys.exit(0 if npass == len(RES) else 1)
