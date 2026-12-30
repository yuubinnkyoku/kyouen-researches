#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""excplus_verify.py — INDEPENDENT verification of Theorem EXC+ (no sympy).

Uses only stdlib (Fraction, math.comb) + mpmath. Recomputes every quantity of the
chain from scratch (different code path than excplus_derive.py) and checks:

  V1  constants regression (constants_excplus.json)
  V2  e-bracket: v_true = e-1 in [VLO, VHI] (exact fractions, S_400 tail)
  V3  plumbing regression: independent Fraction chain == derive's RF samples (exact)
  V4  semantics sandwich (mpmath, true e, dps 60):
      log R(t) <= Lbar3 on t in [x, x+2/d] grid; full chain f_d(t) <= R3+ - (t-x) - eps;
      RBsup >= sup M' on the window (fine grid, exact M' formula);
      Em3 >= rho(t) on the window (rho = logR - M exact)
  V5  gate semantics at (d,v) grid (independent Fractions): d*R3+ <= -17/50,
      delta3 < 1, d*delta3 <= 7/10, all factors > 0
  V6  exact integer instances: I_d(ceil(x)) < 0 for d in sample set (math.comb),
      incl. the known E<0 exceptions d=278,1547 (also I_d(floor(x)) < 0 there)
  V7  piece-lemma spot checks (mpmath): (L1)-(L7), b/a identity, M' formula
"""
import json, math, os, sys, time
here = os.path.dirname(os.path.abspath(__file__))
sys.set_int_max_str_digits(600000)
from fractions import Fraction as Fr
import mpmath as mp

T0 = time.time()
mp.mp.dps = 60
RESULTS = []
def check(name, ok, info=""):
    RESULTS.append({"check": name, "pass": bool(ok), "info": str(info)})
    print(("PASS " if ok else "FAIL ") + name + ("  " + str(info) if info else ""), flush=True)
    return ok

# ---------------- independent chain (pure Fraction) ----------------
def chain_frac(dd, vv):
    """All pieces of the Region-B chain, exact Fractions. Independent implementation."""
    c = Fr(dd - 1)
    dmm = Fr(dd - 2)
    XN = 4 * vv * vv * dd + 3 * vv - 6 * vv * vv + 1
    x = XN / (2 * vv)
    u_lo = x - 1
    W = Fr(2, dd)
    u_top = u_lo + W
    a_lo = dmm * u_lo - Fr(1, 2)
    b_lo = c * u_lo + Fr(1, 2)
    a_top = dmm * u_top - Fr(1, 2)
    b_top = c * u_top + Fr(1, 2)
    P1 = 2 * c * u_lo
    P2 = 2 * dmm * u_lo
    S4 = sum(Fr(1, k * c ** k) for k in range(1, 5))
    xtail = (1 / c) ** 5 / (5 * (1 - 1 / c))
    log1p_hi = (6 * P1 ** 2 - 3 * P1 + 2) / (6 * P1 ** 3)
    logm1_hi = (2 * P2 - 1) / (2 * P2 * (P2 - 1))
    pA = c * (S4 + xtail + log1p_hi + logm1_hi)
    Phi_hi = lambda m: (30 * c ** 2 * m ** 4 - 10 * c ** 3 * m ** 3 + 5 * c ** 4 * m ** 2
                        + 3 * c ** 5 * m + 12 * c ** 6) / (60 * m ** 5)
    Phi_lo = lambda m: (30 * c ** 2 * m ** 4 - 10 * c ** 3 * m ** 3 + 5 * c ** 4 * m ** 2
                        - Fr(15, 2) * c ** 5 * m) / (60 * m ** 5)
    pB = Phi_hi(b_lo) - Phi_lo(a_lo)
    RBsup = (c ** 2 / b_lo - c ** 3 / (2 * b_top ** 2) + c ** 4 / (3 * b_lo ** 3)
             - c * dmm / a_top + dmm * c ** 2 / (2 * a_lo ** 2)
             - dmm * c ** 3 / (3 * a_top ** 3) + dmm * c ** 4 / (4 * a_lo ** 4))
    Em3 = c / (24 * b_lo ** 2)
    Lbar3 = pA + pB + W * RBsup + Em3
    delta3 = Lbar3 - 1
    inner3 = vv + (1 + vv) * (delta3 + delta3 ** 2 / (2 * (1 - delta3)))
    xW = x + W
    BxW = dmm * (xW - 1) / xW
    R3p = 2 * BxW * inner3 - (x - 1)
    return dict(c=c, dmm=dmm, XN=XN, x=x, u_lo=u_lo, W=W, a_lo=a_lo, b_lo=b_lo,
                a_top=a_top, b_top=b_top, P1=P1, P2=P2, pA=pA, pB=pB, RBsup=RBsup,
                Em3=Em3, Lbar3=Lbar3, delta3=delta3, inner3=inner3, BxW=BxW, R3p=R3p)

# ---------------- constants ----------------
J = json.load(open(os.path.join(here, "..", "output", "constants_excplus.json")))
C = J["constants"]
VLO = Fr(C["VLO"][0], C["VLO"][1])
VHI = Fr(C["VHI"][0], C["VHI"][1])
DV = VHI - VLO
c0 = Fr(C["c0"][0], C["c0"][1])
K3 = Fr(C["K3"][0], C["K3"][1])
Cu = Fr(C["Cu"][0], C["Cu"][1])
KE = Fr(C["KE"][0], C["KE"][1])

print("== V1: constants regression ==", flush=True)
ok1 = (c0 == Fr(17, 50) and K3 == Fr(7, 10) and Cu == Fr(187, 100))
# recompute box and KE from scratch
E100 = sum(Fr(1, math.factorial(k)) for k in range(101))
E100hi = E100 + Fr(102, 101 * math.factorial(101))
ok1 &= (Fr(C["e_lo100"][0], C["e_lo100"][1]) == E100 - 1)
ok1 &= (Fr(C["e_hi100"][0], C["e_hi100"][1]) == E100hi - 1)
ok1 &= (VLO == E100 - 1 and VHI == E100hi - 1)
KEre = Fr(120) * (2 + 2 * VHI) * Fr(567, 566) ** 6 * Fr(28, 27) ** 5 / Fr(3) ** 5
ok1 &= (KE == KEre)
sub = {"c0": c0 == Fr(17, 50), "K3": K3 == Fr(7, 10), "Cu": Cu == Fr(187, 100),
       "e_lo": Fr(C["e_lo100"][0], C["e_lo100"][1]) == E100,
       "e_hi": Fr(C["e_hi100"][0], C["e_hi100"][1]) == E100hi,
       "VLO": VLO == E100 - 1, "VHI": VHI == E100hi - 1, "KE": KE == KEre,
       "E1": Cu + KE / 28 ** 8 < 2,
       "gates": J["all_pass"] and all(g["pass"] for g in J["gates"]) and len(J["gates"]) == 24}
if not all(sub.values()):
    print("  V1 failing sub-checks: %s" % [k for k, okk in sub.items() if not okk], flush=True)
ok1 = all(sub.values())
check("V1:constants", ok1, "c0=17/50 K3=7/10 box/KE recomputed, E1: Cu+KE/28^8<2, 24/24 gates in JSON")

print("== V2: e-bracket (v_true in box) ==", flush=True)
E400 = sum(Fr(1, math.factorial(k)) for k in range(401))
E400hi = E400 + Fr(402, 401 * math.factorial(401))
# e in (E400, E400hi); need E400hi <= E100hi and E400 >= E100 (obvious partial sums)
ok2 = (E400 > E100) and (E400hi < E100hi)
check("V2:e-bracket", ok2, "e in (S400, S400+402/(401*401!)) subset (S100, S100+102/(101*101!)) => v_true in [VLO,VHI]")

print("== V3: plumbing regression (exact Fraction match) ==", flush=True)
ok3 = True
for smp in J["samples"]:
    dd = smp["d"]
    vv = Fr(int(smp["v"][0]), int(smp["v"][1]))
    ch = chain_frac(dd, vv)
    lb = Fr(int(smp["Lbar3"][0]), int(smp["Lbar3"][1]))
    rp = Fr(int(smp["R3plus"][0]), int(smp["R3plus"][1]))
    m1 = (ch["Lbar3"] == lb)
    m2 = (ch["R3p"] == rp)
    ok3 &= m1 and m2
    if not (m1 and m2):
        print("  MISMATCH at d=%d: Lbar3 %s vs %s ; R3+ %s vs %s" %
              (dd, m1, m2, ch["Lbar3"] == lb, ch["R3p"] == rp), flush=True)
check("V3:plumbing", ok3, "%d sample points, exact Fraction equality (independent impl)" % len(J["samples"]))

print("== V4: semantics sandwich (mpmath, true e) ==", flush=True)
v_true = mp.e - 1
beta_t = (1 + 3 * v_true - 6 * v_true ** 2) / (2 * v_true)
def logR_true(t, dd):
    c = dd - 1
    N = c * t; n = c * (t - 1); m = (dd - 2) * t
    return (mp.loggamma(N + 1) - mp.loggamma(n + 1)
            - mp.loggamma(m + 1) + mp.loggamma(m - c + 1))
def chain_mp(dd):
    c = dd - 1
    x = 2 * v_true * dd + beta_t
    W = mp.mpf(2) / dd
    u_lo = x - 1
    a_lo = (dd - 2) * u_lo - mp.mpf('0.5'); b_lo = c * u_lo + mp.mpf('0.5')
    u_top = u_lo + W
    a_top = (dd - 2) * u_top - mp.mpf('0.5'); b_top = c * u_top + mp.mpf('0.5')
    P1 = 2 * c * u_lo; P2 = 2 * (dd - 2) * u_lo
    S4 = sum(1 / (k * c ** k) for k in range(1, 5))
    xtail = (1 / c) ** 5 / (5 * (1 - 1 / c))
    log1p_hi = (6 * P1 ** 2 - 3 * P1 + 2) / (6 * P1 ** 3)
    logm1_hi = (2 * P2 - 1) / (2 * P2 * (P2 - 1))
    pA = c * (S4 + xtail + log1p_hi + logm1_hi)
    Phi_hi = lambda m: (30 * c ** 2 * m ** 4 - 10 * c ** 3 * m ** 3 + 5 * c ** 4 * m ** 2
                        + 3 * c ** 5 * m + 12 * c ** 6) / (60 * m ** 5)
    Phi_lo = lambda m: (30 * c ** 2 * m ** 4 - 10 * c ** 3 * m ** 3 + 5 * c ** 4 * m ** 2
                        - mp.mpf(15) / 2 * c ** 5 * m) / (60 * m ** 5)
    pB = Phi_hi(b_lo) - Phi_lo(a_lo)
    RBsup = (c ** 2 / b_lo - c ** 3 / (2 * b_top ** 2) + c ** 4 / (3 * b_lo ** 3)
             - c * (dd - 2) / a_top + (dd - 2) * c ** 2 / (2 * a_lo ** 2)
             - (dd - 2) * c ** 3 / (3 * a_top ** 3) + (dd - 2) * c ** 4 / (4 * a_lo ** 4))
    Em3 = c / (24 * b_lo ** 2)
    Lbar3 = pA + pB + W * RBsup + Em3
    delta3 = Lbar3 - 1
    inner3 = v_true + (1 + v_true) * (delta3 + delta3 ** 2 / (2 * (1 - delta3)))
    xW = x + W
    BxW = (dd - 2) * (xW - 1) / xW
    R3p = 2 * BxW * inner3 - (x - 1)
    return dict(x=x, W=W, Lbar3=Lbar3, R3p=R3p, RBsup=RBsup, Em3=Em3,
                a_lo=a_lo, b_lo=b_lo, u_lo=u_lo)

ok4 = True; n4 = 0; worst_sand = mp.inf; worst_rbs = mp.inf; worst_rho = mp.inf
D4 = list(range(28, 301, 4)) + [400, 500, 1000, 5000]
for dd in D4:
    ch = chain_mp(dd)
    x, W = ch["x"], ch["W"]
    c = dd - 1
    for j in range(21):
        t = x + W * j / 20
        lr = logR_true(t, dd)
        n4 += 1
        if ch["Lbar3"] - lr < worst_sand:
            worst_sand = ch["Lbar3"] - lr
        if ch["Lbar3"] < lr:
            ok4 = False
            print("  SANDWICH VIOLATION d=%d j=%d: Lbar3-logR=%s" % (dd, j, mp.nstr(ch["Lbar3"] - lr, 6)), flush=True)
        # full chain: f_d(t) <= R3+ - (t-x) - eps
        N = c * t; n = c * (t - 1); m = (dd - 2) * t
        B = (dd - 2) * (t - 1) / t
        R = mp.e ** lr
        eps = (2 * dd + t - 3) / mp.e ** (mp.loggamma(n + 1) - mp.loggamma(n - t + 2) - mp.loggamma(t))
        f = 2 * B * (R - 1) - (t - 1) - eps
        bound = ch["R3p"] - (t - x) - eps
        if f > bound:
            ok4 = False
            print("  CHAIN VIOLATION d=%d j=%d: f=%s bound=%s" % (dd, j, mp.nstr(f, 6), mp.nstr(bound, 6)), flush=True)
    # RBsup >= sup M' on window (fine grid, exact M' formula)
    def Mpr(u):
        aa = (dd - 2) * u - mp.mpf('0.5'); bb = c * u + mp.mpf('0.5')
        return c * mp.log(1 + c / bb) - (dd - 2) * mp.log(1 + c / aa)
    supM = max(Mpr(ch["u_lo"] + W * k / 200) for k in range(201))
    worst_rbs = min(worst_rbs, ch["RBsup"] - supM)
    if ch["RBsup"] < supM:
        ok4 = False
        print("  RBSUP VIOLATION d=%d" % dd, flush=True)
    # Em3 >= rho(t) on window: rho = logR - M
    def rho(t):
        u = t - 1
        aa = (dd - 2) * u - mp.mpf('0.5'); bb = c * u + mp.mpf('0.5')
        M = c * mp.log(bb / aa) + ((bb + c) * mp.log(1 + c / bb) - c) - ((aa + c) * mp.log(1 + c / aa) - c)
        return logR_true(t, dd) - M
    suprho = max(rho(x + W * k / 20) for k in range(21))
    worst_rho = min(worst_rho, ch["Em3"] - suprho)
    if ch["Em3"] < suprho:
        ok4 = False
        print("  EM3 VIOLATION d=%d" % dd, flush=True)
check("V4:semantics", ok4,
      "%d sandwich pts, worst margin Lbar3-logR=%s ; RBsup-supM'=%s ; Em3-rho=%s" %
      (n4, mp.nstr(worst_sand, 4), mp.nstr(worst_rbs, 4), mp.nstr(worst_rho, 4)))

print("== V5: gate semantics at (d,v) grid (independent Fractions) ==", flush=True)
ok5 = True
for dd in [28, 29, 50, 100, 281, 1000, 5000]:
    for vv in [VLO, (2 * VLO + VHI) / 3, (VLO + 2 * VHI) / 3, VHI]:
        ch = chain_frac(dd, vv)
        if dd * ch["R3p"] > -c0: ok5 = False; print("  Gmain FAIL d=%d" % dd, flush=True)
        if not (ch["delta3"] < 1): ok5 = False; print("  Gd FAIL d=%d" % dd, flush=True)
        if not (ch["delta3"] >= 0): ok5 = False; print("  Gd0 FAIL d=%d" % dd, flush=True)
        if dd * ch["delta3"] > K3: ok5 = False; print("  Gd1b FAIL d=%d" % dd, flush=True)
        # factor forms (same as derive, recomputed independently):
        c = ch["c"]; dmm = ch["dmm"]
        XN = ch["XN"]; ULN = ch["u_lo"] * 2 * vv  # ULN = (x-1)*2v
        ALN = ch["a_lo"] * 2 * vv; BLN = ch["b_lo"] * 2 * vv
        ATN = ch["a_top"] * 2 * vv * dd; BTN = ch["b_top"] * 2 * vv * dd
        P1N = ch["P1"] * vv; P2N = ch["P2"] * vv
        XWd = dd * XN + 4 * vv; UWd = dd * ULN + 4 * vv
        for nm, fval in [("XN", XN), ("ULN", ULN), ("ALN", ALN), ("BLN", BLN), ("ATN", ATN),
                         ("BTN", BTN), ("P1N", P1N), ("P2N", P2N), ("P2Nm", P2N - vv),
                         ("XWd", XWd), ("UWd", UWd), ("ALN-2vc", ALN - 2 * vv * c),
                         ("BLN-2vc", BLN - 2 * vv * c),
                         ("XN-2v(3d+1)", XN - 2 * vv * (3 * dd + 1))]:
            if fval <= 0:
                ok5 = False; print("  factor %s FAIL d=%d" % (nm, dd), flush=True)
check("V5:gate-semantics", ok5, "28 (d,v) points: d*R3+<=-17/50, 0<=delta3<1, d*delta3<=7/10, 14 factors>0")

print("== V6: exact integer instances (math.comb) ==", flush=True)
def I_d_exact(dd, t):
    c = dd - 1
    N = c * t; n = c * (t - 1); m = (dd - 2) * t
    return (2 * (math.comb(N, t) - math.comb(n, t))
            - (t - 1) * math.comb(n, t - 1) - 2 * dd - t + 3)
ok6 = True
t6 = time.time()
for dd in [28, 40, 100, 278, 500, 1000, 1547, 3000]:
    x = 2 * v_true * dd + beta_t
    fl = mp.floor(x)
    if min(x - fl, fl + 1 - x) < mp.mpf('1e-30'):
        print("  d=%d: x near-integer, checking both candidates" % dd, flush=True)
        cands = [int(fl), int(fl) + 1]
    else:
        cands = [int(mp.ceil(x))]
    for t in cands:
        val = I_d_exact(dd, t)
        if val >= 0:
            ok6 = False
            print("  INSTANCE FAIL d=%d t=%d: I_d=%d >= 0" % (dd, t, val), flush=True)
        else:
            print("  d=%d: I_d(ceil x) < 0 (t=%d, %d digits)" %
                  (dd, t, len(str(abs(val)))), flush=True)
# exception type check at the two known E<0 exceptions <= 3000
for dd in [278, 1547]:
    x = 2 * v_true * dd + beta_t
    t = int(mp.floor(x))
    val = I_d_exact(dd, t)
    print("  d=%d: I_d(floor x) < 0 (%d digits) => t_d = floor(x) (E<0 type) %s" %
          (dd, len(str(abs(val))), "OK" if val < 0 else "??"), flush=True)
    ok6 &= (val < 0)
check("V6:exact-instances", ok6, "I_d(ceil(x))<0 at 8 sample d (exact integers); exceptions 278,1547 are floor-type (%.0fs)" % (time.time() - t6))

print("== V7: piece-lemma spot checks (mpmath) ==", flush=True)
ok7 = True
for z in [mp.mpf(k) / 100 for k in range(1, 200)]:
    if mp.log(1 + z) > z - z ** 2 / 2 + z ** 3 / 3: ok7 = False
    if mp.log(1 + z) < z - z ** 2 / 2 + z ** 3 / 3 - z ** 4 / 4: ok7 = False
for z in [mp.mpf(k) / 100 for k in range(1, 100)]:
    if -mp.log(1 - z) > z * (2 - z) / (2 * (1 - z)): ok7 = False
for cc in [28, 100, 999]:
    S4 = sum(1 / (k * cc ** k) for k in range(1, 5))
    xt = (1 / cc) ** 5 / (5 * (1 - 1 / cc))
    if S4 + xt < -mp.log(1 - 1 / cc): ok7 = False
for (cc, mm) in [(28, 1000), (100, 50000), (999, 10 ** 6)]:
    Phi = (mm + cc) * mp.log(1 + cc / mm) - cc
    Phi_hi = (30 * cc ** 2 * mm ** 4 - 10 * cc ** 3 * mm ** 3 + 5 * cc ** 4 * mm ** 2
              + 3 * cc ** 5 * mm + 12 * cc ** 6) / (60 * mm ** 5)
    Phi_lo = (30 * cc ** 2 * mm ** 4 - 10 * cc ** 3 * mm ** 3 + 5 * cc ** 4 * mm ** 2
              - mp.mpf(15) / 2 * cc ** 5 * mm) / (60 * mm ** 5)
    if not (Phi_lo <= Phi <= Phi_hi): ok7 = False
for dl in [mp.mpf(k) / 50 for k in range(0, 50)]:
    if dl >= 1: continue
    if mp.e ** dl > 1 + dl + dl ** 2 / (2 * (1 - dl)): ok7 = False
# delta3 >= 0 gate semantics (needed for the e^delta lemma) — checked in V5 grid too
# EM per-k bound
for k in [50, 1000, 10 ** 6]:
    Rk = mp.log(k) - mp.quad(lambda u: mp.log(u), [k - mp.mpf('0.5'), k + mp.mpf('0.5')])
    if not (1 / (24 * (k + mp.mpf('0.5')) ** 2) <= Rk <= 1 / (24 * (k - mp.mpf('0.5')) ** 2)):
        ok7 = False
# b/a identity and M' formula at sample points
for dd in [28, 100, 1000]:
    for u in [2.0 * v_true * dd, 2.0 * v_true * dd + 0.5]:
        c = dd - 1
        aa = (dd - 2) * u - mp.mpf('0.5'); bb = c * u + mp.mpf('0.5')
        P1 = 2 * c * u; P2 = 2 * (dd - 2) * u
        lhs = bb / aa
        rhs = (mp.mpf(c) / (c - 1)) * (1 + 1 / P1) / (1 - 1 / P2)
        if abs(lhs - rhs) > mp.mpf('1e-50') * abs(lhs): ok7 = False
        # M' exact vs numerical
        def Mfun(ui):
            a2 = (dd - 2) * ui - mp.mpf('0.5'); b2 = c * ui + mp.mpf('0.5')
            return (c * mp.log(b2 / a2) + ((b2 + c) * mp.log(1 + c / b2) - c)
                    - ((a2 + c) * mp.log(1 + c / a2) - c))
        Mnum = mp.diff(Mfun, u)
        Mex = c * mp.log(1 + c / bb) - (dd - 2) * mp.log(1 + c / aa)
        if abs(Mnum - Mex) > mp.mpf('1e-40') * max(1, abs(Mex)): ok7 = False
check("V7:lemmas", ok7, "(L1)-(L3) log bounds, (L4) S4+xtail, (L5) Phi_lo<=Phi<=Phi_hi, "
      "(L6) EM per-k, (L7) e^delta bound (delta in [0,1), gated), b/a identity, M' formula")

npass = sum(1 for r in RESULTS if r["pass"])
print("\nverification: %d/%d PASS  (%.0fs)" % (npass, len(RESULTS), time.time() - T0), flush=True)
json.dump({"verifications": RESULTS, "all_pass": npass == len(RESULTS)},
          open(os.path.join(here, "..", "output", "verify_excplus.json"), "w"), indent=1)
print("wrote verify_excplus.json", flush=True)
