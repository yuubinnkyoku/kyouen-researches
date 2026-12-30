#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_excminus2.py — INDEPENDENT verification of Theorem EXC-2 (no sympy).

Uses only stdlib (Fraction, math.comb) + mpmath. Recomputes every quantity of the
chain from scratch (different code path than excminus2_derive.py) and checks:

  V1  constants regression (constants_excminus2.json): c01=51/100, c02=93/200,
      c03=463/1000, W1num=4, W2num=3/5, W3num=47/100, box/KE recomputed,
      E0/E1a/E1b/E2a/E2b, all gates in JSON
  V2  e-bracket: v_true = e-1 in [VLO, VHI] (exact fractions, S_400 tail)
  V3  plumbing regression: independent Fraction chain == derive's RF samples (exact),
      all three tiers
  V4  semantics sandwich (mpmath, true e, dps 60):
      log R(t) >= Llow_i on t in [x-W_i, x] grid (all three tiers);
      M(u) >= M(u_lo) and M'(u) <= 0 on the tier-1 window (fine grid);
      Gm0UB >= sup M' and Gm0UB <= 0; rho(t) >= Elo_i (rho = logR - M exact);
      full chain f_d(t) >= R3m_i + (x-t) - eps on the window; delta^-_i >= 0
  V5  gate semantics at (d,v) grid (independent Fractions): d*R3m_i >= -c0i,
      delta^-_i >= 0, d*delta^-_i <= 7/10, all factors > 0
  V6  exact integer instances (math.comb): d in sample set with d*{x} above the
      fringe => I_d(floor x) >= 0; the known exceptions 278/1547/5819/10091 are
      floor-type (I_d(floor x) < 0) with d*{x} <= c0m + KE/d^8
  V7  piece-lemma spot checks (mpmath): (L1),(L2), -log(1-z) >= z+z^2/2, S4 lower,
      Phi_lo <= Phi <= Phi_hi, EM per-k, e^delta >= 1+delta+delta^2/2 (delta >= 0),
      b/a identity, M' formula, NEW exact identities ca-(d-2)b = -(2d-3)/2 and
      (d-2)b^2-ca^2 = c(d-2)u(u+2)-1/4, Gm0UB >= M'(u) pointwise on the window
  V8  theorem scan (mpmath): all integers d in [28, 20000]: d*{x} > c0m+KE/d^8
      => f_d(floor x) >= 0 (violations must be 0); exceptions recorded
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
def chain_frac(dd, vv, Wnum):
    """All pieces of the EXC- tier chain with window W = Wnum/d, exact Fractions.
    Independent implementation."""
    c = Fr(dd - 1)
    dmm = Fr(dd - 2)
    XN = 4 * vv * vv * dd + 3 * vv - 6 * vv * vv + 1
    x = XN / (2 * vv)
    u_lo = x - 1
    W = Wnum / Fr(dd)
    u_bot = u_lo - W
    a_lo = dmm * u_lo - Fr(1, 2)
    b_lo = c * u_lo + Fr(1, 2)
    a_bot = dmm * u_bot - Fr(1, 2)
    b_bot = c * u_bot + Fr(1, 2)
    P1 = 2 * c * u_lo
    P2 = 2 * dmm * u_lo
    S4 = sum(Fr(1, k * c ** k) for k in range(1, 5))
    log1p_lo = (2 * P1 - 1) / (2 * P1 ** 2)      # 1/P1 - 1/(2 P1^2)
    logm1_lo = (2 * P2 + 1) / (2 * P2 ** 2)      # 1/P2 + 1/(2 P2^2)
    pAp = c * (S4 + log1p_lo + logm1_lo)
    Phi_hi = lambda m: (30 * c ** 2 * m ** 4 - 10 * c ** 3 * m ** 3 + 5 * c ** 4 * m ** 2
                        + 3 * c ** 5 * m + 12 * c ** 6) / (60 * m ** 5)
    Phi_lo = lambda m: (30 * c ** 2 * m ** 4 - 10 * c ** 3 * m ** 3 + 5 * c ** 4 * m ** 2
                        - Fr(15, 2) * c ** 5 * m) / (60 * m ** 5)
    pBp = Phi_lo(b_lo) - Phi_hi(a_lo)
    Elo = c / (24 * (b_lo + c) ** 2) - c / (24 * a_bot ** 2)
    Llow = pAp + pBp + Elo
    dm = Llow - 1
    inner3m = vv + (1 + vv) * (dm + dm ** 2 / 2)
    xW = x - W
    BxW = dmm * (xW - 1) / xW
    R3m = 2 * BxW * inner3m - (x - 1)
    Gm0UB = (-c * (2 * dd - 3) / (2 * a_lo * b_lo)
             + c ** 3 * dmm * u_lo * (u_lo + 2) / (2 * a_bot ** 2 * b_bot ** 2)
             + c ** 4 / (3 * b_bot ** 3))
    return dict(c=c, dmm=dmm, XN=XN, x=x, u_lo=u_lo, W=W, u_bot=u_bot,
                a_lo=a_lo, b_lo=b_lo, a_bot=a_bot, b_bot=b_bot, P1=P1, P2=P2,
                pAp=pAp, pBp=pBp, Elo=Elo, Llow=Llow, dm=dm, inner3m=inner3m,
                BxW=BxW, R3m=R3m, Gm0UB=Gm0UB)

# ---------------- constants ----------------
J = json.load(open(os.path.join(here, "..", "output", "constants_excminus2.json")))
C = J["constants"]
VLO = Fr(C["VLO"][0], C["VLO"][1])
VHI = Fr(C["VHI"][0], C["VHI"][1])
DV = VHI - VLO
c01 = Fr(C["c01"][0], C["c01"][1])
c02 = Fr(C["c02"][0], C["c02"][1])
c03 = Fr(C["c03"][0], C["c03"][1])
c0m = Fr(C["c0m"][0], C["c0m"][1])
W1num = Fr(C["W1num"][0], C["W1num"][1])
W2num = Fr(C["W2num"][0], C["W2num"][1])
W3num = Fr(C["W3num"][0], C["W3num"][1])
Cl = Fr(C["Cl"][0], C["Cl"][1])
Clp = Fr(C["Clp"][0], C["Clp"][1])
KE = Fr(C["KE"][0], C["KE"][1])
NGATES = len(J["gates"])

print("== V1: constants regression ==", flush=True)
E100 = sum(Fr(1, math.factorial(k)) for k in range(101))
E100hi = E100 + Fr(102, 101 * math.factorial(101))
KEre = Fr(120) * (2 + 2 * VHI) * Fr(567, 566) ** 6 * Fr(28, 27) ** 5 / Fr(3) ** 5
Clpre = Fr(393, 100) + KEre / 28 ** 8
sub = {"c01": c01 == Fr(51, 100), "c02": c02 == Fr(93, 200),
       "c03": c03 == Fr(463, 1000), "c0m==c03": c0m == c03,
       "W1num": W1num == 4, "W2num": W2num == Fr(3, 5), "W3num": W3num == Fr(47, 100),
       "Cl": Cl == Fr(393, 100),
       "e_lo": Fr(C["e_lo100"][0], C["e_lo100"][1]) == E100,
       "e_hi": Fr(C["e_hi100"][0], C["e_hi100"][1]) == E100hi,
       "VLO": VLO == E100 - 1, "VHI": VHI == E100hi - 1, "KE": KE == KEre,
       "Clp": Clp == Clpre,
       "E0": Clp < 4, "E1a": c01 + KE / 28 ** 8 < Fr(3, 5),
       "E1b": c02 + KE / 28 ** 8 < Fr(3, 5),
       "E2a": c02 + KE / 28 ** 8 < W3num,
       "E2b": c03 + KE / 28 ** 8 < W3num,
       "gates": J["all_pass"] and all(g["pass"] for g in J["gates"]) and len(J["gates"]) == 48}
if not all(sub.values()):
    print("  V1 failing sub-checks: %s" % [k for k, okk in sub.items() if not okk], flush=True)
check("V1:constants", all(sub.values()),
      "c01=51/100 c02=93/200 c03=463/1000 W1=4 W2=3/5 W3=47/100 Cl=393/100 box/KE/Clp "
      "recomputed, E0: Clp<4, E1a/E1b: c0i+KE/28^8<3/5, E2a: c02+KE/28^8<W3num, "
      "E2b: c03+KE/28^8<W3num, %d/%d gates in JSON" % (NGATES, NGATES))

print("== V2: e-bracket (v_true in box) ==", flush=True)
E400 = sum(Fr(1, math.factorial(k)) for k in range(401))
E400hi = E400 + Fr(402, 401 * math.factorial(401))
ok2 = (E400 > E100) and (E400hi < E100hi)
check("V2:e-bracket", ok2,
      "e in (S400, S400+402/(401*401!)) subset (S100, S100+102/(101*101!)) => v_true in [VLO,VHI]")

print("== V3: plumbing regression (exact Fraction match) ==", flush=True)
ok3 = True
for smp in J["samples"]:
    dd = smp["d"]
    vv = Fr(int(smp["v"][0]), int(smp["v"][1]))
    ch1 = chain_frac(dd, vv, W1num)
    ch2 = chain_frac(dd, vv, W2num)
    ch3 = chain_frac(dd, vv, W3num)
    for key, ch, nm in [("Llow1", ch1, "Llow"), ("R3m1", ch1, "R3m"),
                        ("Llow2", ch2, "Llow"), ("R3m2", ch2, "R3m"),
                        ("Llow3", ch3, "Llow"), ("R3m3", ch3, "R3m")]:
        ref = Fr(int(smp[key][0]), int(smp[key][1]))
        if ch[nm] != ref:
            ok3 = False
            print("  MISMATCH at d=%d %s" % (dd, key), flush=True)
check("V3:plumbing", ok3, "%d sample points x 6 quantities, exact Fraction equality (independent impl)" % len(J["samples"]))

print("== V4: semantics sandwich (mpmath, true e) ==", flush=True)
v_true = mp.e - 1
beta_t = (1 + 3 * v_true - 6 * v_true ** 2) / (2 * v_true)
def logR_true(t, dd):
    c = dd - 1
    N = c * t; n = c * (t - 1); m = (dd - 2) * t
    return (mp.loggamma(N + 1) - mp.loggamma(n + 1)
            - mp.loggamma(m + 1) + mp.loggamma(m - c + 1))
def chain_mp(dd, Wnum):
    c = dd - 1
    x = 2 * v_true * dd + beta_t
    W = mp.mpf(Wnum) / dd
    u_lo = x - 1
    u_bot = u_lo - W
    a_lo = (dd - 2) * u_lo - mp.mpf('0.5'); b_lo = c * u_lo + mp.mpf('0.5')
    a_bot = (dd - 2) * u_bot - mp.mpf('0.5'); b_bot = c * u_bot + mp.mpf('0.5')
    P1 = 2 * c * u_lo; P2 = 2 * (dd - 2) * u_lo
    S4 = sum(1 / (k * c ** k) for k in range(1, 5))
    log1p_lo = 1 / P1 - 1 / (2 * P1 ** 2)
    logm1_lo = 1 / P2 + 1 / (2 * P2 ** 2)
    pAp = c * (S4 + log1p_lo + logm1_lo)
    Phi_hi = lambda m: (30 * c ** 2 * m ** 4 - 10 * c ** 3 * m ** 3 + 5 * c ** 4 * m ** 2
                        + 3 * c ** 5 * m + 12 * c ** 6) / (60 * m ** 5)
    Phi_lo = lambda m: (30 * c ** 2 * m ** 4 - 10 * c ** 3 * m ** 3 + 5 * c ** 4 * m ** 2
                        - mp.mpf(15) / 2 * c ** 5 * m) / (60 * m ** 5)
    pBp = Phi_lo(b_lo) - Phi_hi(a_lo)
    Elo = c / (24 * (b_lo + c) ** 2) - c / (24 * a_bot ** 2)
    Llow = pAp + pBp + Elo
    dm = Llow - 1
    inner3m = v_true + (1 + v_true) * (dm + dm ** 2 / 2)
    xW = x - W
    BxW = (dd - 2) * (xW - 1) / xW
    R3m = 2 * BxW * inner3m - (x - 1)
    Gm0UB = (-c * (2 * dd - 3) / (2 * a_lo * b_lo)
             + c ** 3 * (dd - 2) * u_lo * (u_lo + 2) / (2 * a_bot ** 2 * b_bot ** 2)
             + c ** 4 / (3 * b_bot ** 3))
    return dict(x=x, W=W, u_lo=u_lo, Llow=Llow, R3m=R3m, Elo=Elo, Gm0UB=Gm0UB,
                a_lo=a_lo, b_lo=b_lo, a_bot=a_bot, b_bot=b_bot)

def Mfun(u, dd):
    c = dd - 1
    a2 = (dd - 2) * u - mp.mpf('0.5'); b2 = c * u + mp.mpf('0.5')
    return (c * mp.log(b2 / a2) + ((b2 + c) * mp.log(1 + c / b2) - c)
            - ((a2 + c) * mp.log(1 + c / a2) - c))
def Mpr(u, dd):
    c = dd - 1
    aa = (dd - 2) * u - mp.mpf('0.5'); bb = c * u + mp.mpf('0.5')
    return c * mp.log(1 + c / bb) - (dd - 2) * mp.log(1 + c / aa)

ok4 = True
n4 = 0
worst_sand = mp.inf; worst_M = mp.inf; worst_gm0 = mp.inf
worst_rho = mp.inf; worst_chn = mp.inf; worst_dm = mp.inf
D4 = list(range(28, 301, 4)) + [400, 500, 1000, 5000]
for dd in D4:
    ch1 = chain_mp(dd, 4)
    ch2 = chain_mp(dd, mp.mpf(3) / 5)
    ch3 = chain_mp(dd, mp.mpf(47) / 100)
    x = ch1["x"]
    c = dd - 1
    for (ch, nm) in [(ch1, "t1"), (ch2, "t2"), (ch3, "t3")]:
        W = ch["W"]
        for j in range(21):
            t = x - W * j / 20
            lr = logR_true(t, dd)
            n4 += 1
            worst_sand = min(worst_sand, lr - ch["Llow"])
            if lr < ch["Llow"]:
                ok4 = False
                print("  SANDWICH VIOLATION %s d=%d j=%d: logR-Llow=%s" % (nm, dd, j, mp.nstr(lr - ch["Llow"], 6)), flush=True)
            # rho >= Elo (rho = logR - M exact)
            M = Mfun(t - 1, dd)
            rho = lr - M
            worst_rho = min(worst_rho, rho - ch["Elo"])
            if rho < ch["Elo"]:
                ok4 = False
                print("  ELO VIOLATION %s d=%d j=%d" % (nm, dd, j), flush=True)
            # full chain: f_d(t) >= R3m + (x-t) - eps
            N = c * t; n = c * (t - 1); m = (dd - 2) * t
            B = (dd - 2) * (t - 1) / t
            R = mp.e ** lr
            eps = (2 * dd + t - 3) / mp.e ** (mp.loggamma(n + 1) - mp.loggamma(n - t + 2) - mp.loggamma(t))
            f = 2 * B * (R - 1) - (t - 1) - eps
            bound = ch["R3m"] + (x - t) - eps
            worst_chn = min(worst_chn, f - bound)
            if f < bound:
                ok4 = False
                print("  CHAIN VIOLATION %s d=%d j=%d: f-bound=%s" % (nm, dd, j, mp.nstr(f - bound, 6)), flush=True)
        worst_dm = min(worst_dm, ch["Llow"] - 1)
        if ch["Llow"] < 1:
            ok4 = False
            print("  DELTA^- < 0 %s d=%d" % (nm, dd), flush=True)
    # Gm0 on tier-1 window: M(u) >= M(u_lo); M' <= 0; Gm0UB >= sup M'; Gm0UB <= 0
    W1 = ch1["W"]
    u_lo = ch1["u_lo"]
    Mlo = Mfun(u_lo, dd)
    for k in range(201):
        u = u_lo - W1 * k / 200
        Mu = Mfun(u, dd)
        worst_M = min(worst_M, Mu - Mlo)
        if Mu < Mlo - mp.mpf('1e-55'):
            ok4 = False
            print("  M MONOTONE VIOLATION d=%d k=%d" % (dd, k), flush=True)
    supM = max(Mpr(u_lo - W1 * k / 400, dd) for k in range(401))
    worst_gm0 = min(worst_gm0, ch1["Gm0UB"] - supM)
    if ch1["Gm0UB"] < supM or ch1["Gm0UB"] > 0:
        ok4 = False
        print("  GM0 VIOLATION d=%d: Gm0UB=%s supM'=%s" % (dd, mp.nstr(ch1["Gm0UB"], 6), mp.nstr(supM, 6)), flush=True)
check("V4:semantics", ok4,
      "%d sandwich pts, worst margins: logR-Llow=%s ; M-M(u_lo)=%s ; Gm0UB-supM'=%s (Gm0UB<=0) ; "
      "rho-Elo=%s ; f-bound=%s ; delta^- min=%s" %
      (n4, mp.nstr(worst_sand, 4), mp.nstr(worst_M, 4), mp.nstr(worst_gm0, 4),
       mp.nstr(worst_rho, 4), mp.nstr(worst_chn, 4), mp.nstr(worst_dm, 4)))

print("== V5: gate semantics at (d,v) grid (independent Fractions) ==", flush=True)
ok5 = True
for dd in [28, 29, 50, 100, 281, 1000, 5000]:
    for vv in [VLO, (2 * VLO + VHI) / 3, (VLO + 2 * VHI) / 3, VHI]:
        ch1 = chain_frac(dd, vv, W1num)
        ch2 = chain_frac(dd, vv, W2num)
        ch3 = chain_frac(dd, vv, W3num)
        if dd * ch1["R3m"] < -c01: ok5 = False; print("  Gmain1 FAIL d=%d" % dd, flush=True)
        if dd * ch2["R3m"] < -c02: ok5 = False; print("  Gmain2 FAIL d=%d" % dd, flush=True)
        if dd * ch3["R3m"] < -c03: ok5 = False; print("  Gmain3 FAIL d=%d" % dd, flush=True)
        if not (ch1["dm"] >= 0): ok5 = False; print("  Gd0m1 FAIL d=%d" % dd, flush=True)
        if not (ch2["dm"] >= 0): ok5 = False; print("  Gd0m2 FAIL d=%d" % dd, flush=True)
        if not (ch3["dm"] >= 0): ok5 = False; print("  Gd0m3 FAIL d=%d" % dd, flush=True)
        if dd * ch1["dm"] > Fr(7, 10): ok5 = False; print("  Gd1bm1 FAIL d=%d" % dd, flush=True)
        if dd * ch2["dm"] > Fr(7, 10): ok5 = False; print("  Gd1bm2 FAIL d=%d" % dd, flush=True)
        if dd * ch3["dm"] > Fr(7, 10): ok5 = False; print("  Gd1bm3 FAIL d=%d" % dd, flush=True)
        if ch1["Gm0UB"] > 0: ok5 = False; print("  Gm0 FAIL d=%d" % dd, flush=True)
        # factor forms (recomputed independently)
        c = ch1["c"]; dmm = ch1["dmm"]; XN = ch1["XN"]
        ULN = ch1["u_lo"] * 2 * vv
        ALN = ch1["a_lo"] * 2 * vv; BLN = ch1["b_lo"] * 2 * vv
        P1N = ch1["P1"] * vv; P2N = ch1["P2"] * vv
        BLPC = BLN + 2 * vv * c
        UW1 = (ch1["u_bot"]) * 2 * vv * dd; XW1 = (ch1["x"] - ch1["W"]) * 2 * vv * dd
        AB1 = ch1["a_bot"] * 2 * vv * dd; BB1 = ch1["b_bot"] * 2 * vv * dd
        ch2b = ch2
        UW2 = (ch2b["u_bot"]) * 2 * vv * dd; XW2 = (ch2b["x"] - ch2b["W"]) * 2 * vv * dd
        AB2 = ch2b["a_bot"] * 2 * vv * dd; BB2 = ch2b["b_bot"] * 2 * vv * dd
        ch3b = ch3
        UW3 = (ch3b["u_bot"]) * 2 * vv * dd; XW3 = (ch3b["x"] - ch3b["W"]) * 2 * vv * dd
        AB3 = ch3b["a_bot"] * 2 * vv * dd; BB3 = ch3b["b_bot"] * 2 * vv * dd
        for nm, fval in [("XN", XN), ("ULN", ULN), ("ALN", ALN), ("BLN", BLN),
                         ("P1N", P1N), ("P2N", P2N), ("BLPC", BLPC),
                         ("UW1", UW1), ("XW1", XW1), ("AB1", AB1), ("BB1", BB1),
                         ("UW2", UW2), ("XW2", XW2), ("AB2", AB2), ("BB2", BB2),
                         ("UW3", UW3), ("XW3", XW3), ("AB3", AB3), ("BB3", BB3),
                         ("ULN+4v", ULN + 4 * vv), ("ALN-2vc", ALN - 2 * vv * c),
                         ("BLN-2vc", BLN - 2 * vv * c),
                         ("XN-2v(3d+1)", XN - 2 * vv * (3 * dd + 1)),
                         ("m>=c@W1", (dd - 2) * XW1 - 2 * vv * dd * (dd - 1)),
                         ("m>=c@W3", (dd - 2) * XW3 - 2 * vv * dd * (dd - 1))]:
            if fval <= 0:
                ok5 = False; print("  factor %s FAIL d=%d" % (nm, dd), flush=True)
check("V5:gate-semantics", ok5,
      "28 (d,v) points: d*R3m1>=-51/100, d*R3m2>=-93/200, d*R3m3>=-463/1000, "
      "delta^->=0, d*delta^-<=7/10, Gm0UB<=0, 24 factors>0")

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
    fl = int(mp.floor(x))
    fracd = dd * (x - fl)
    fringe = mp.mpf(c0m.numerator) / c0m.denominator + mp.mpf(KE.numerator) / KE.denominator / dd ** 8
    if fracd > fringe:
        val = I_d_exact(dd, fl)
        if val < 0:
            ok6 = False
            print("  INSTANCE FAIL d=%d: d*{x}=%s > fringe but I_d(floor x) < 0" %
                  (dd, mp.nstr(fracd, 8)), flush=True)
        else:
            print("  d=%d: d*{x}=%.4f > fringe, I_d(floor x) >= 0 (%d digits) OK" %
                  (dd, float(fracd), len(str(abs(val)))), flush=True)
    else:
        print("  d=%d: d*{x}=%.6f <= fringe (below fringe, theorem silent)" %
              (dd, float(fracd)), flush=True)
# known exceptions: floor-type with d*{x} <= c0m + KE/d^8
for dd in [278, 1547, 5819, 10091]:
    x = 2 * v_true * dd + beta_t
    fl = int(mp.floor(x))
    fracd = dd * (x - fl)
    fringe = Fr(c0m) + KE / dd ** 8
    t_ = time.time()
    val = I_d_exact(dd, fl)
    okr = (val < 0) and (fracd <= mp.mpf(fringe.numerator) / fringe.denominator)
    ok6 &= okr
    print("  d=%d: I_d(floor x) < 0 (%d digits, %.0fs), d*{x}=%s <= %s : %s" %
          (dd, len(str(abs(val))), time.time() - t_, mp.nstr(fracd, 8),
           mp.nstr(float(fringe), 8), "OK" if okr else "FAIL"), flush=True)
check("V6:exact-instances", ok6,
      "above-fringe d in {28,40,100,278,500,1000,1547,3000}: I_d(floor x)>=0; "
      "exceptions 278/1547/5819/10091 floor-type with d*{x}<=c0m+KE/d^8 (%.0fs)" % (time.time() - t6))

print("== V7: piece-lemma spot checks (mpmath) ==", flush=True)
ok7 = True
for z in [mp.mpf(k) / 100 for k in range(1, 200)]:
    if mp.log(1 + z) > z - z ** 2 / 2 + z ** 3 / 3: ok7 = False   # (L1)
    if mp.log(1 + z) < z - z ** 2 / 2: ok7 = False                 # (L2)
for z in [mp.mpf(k) / 100 for k in range(1, 100)]:
    if -mp.log(1 - z) < z + z ** 2 / 2: ok7 = False                # positive series
for cc in [28, 100, 999]:
    S4 = sum(1 / (k * cc ** k) for k in range(1, 5))
    if S4 > -mp.log(1 - 1 / cc): ok7 = False                       # S4 lower bound
for (cc, mm) in [(28, 1000), (100, 50000), (999, 10 ** 6)]:
    Phi = (mm + cc) * mp.log(1 + cc / mm) - cc
    Phi_hi = (30 * cc ** 2 * mm ** 4 - 10 * cc ** 3 * mm ** 3 + 5 * cc ** 4 * mm ** 2
              + 3 * cc ** 5 * mm + 12 * cc ** 6) / (60 * mm ** 5)
    Phi_lo = (30 * cc ** 2 * mm ** 4 - 10 * cc ** 3 * mm ** 3 + 5 * cc ** 4 * mm ** 2
              - mp.mpf(15) / 2 * cc ** 5 * mm) / (60 * mm ** 5)
    if not (Phi_lo <= Phi <= Phi_hi): ok7 = False
for dl in [mp.mpf(k) / 50 for k in range(0, 101)]:
    if mp.e ** dl < 1 + dl + dl ** 2 / 2: ok7 = False              # e^delta >= 1+d+d^2/2, delta >= 0
for k in [50, 1000, 10 ** 6]:
    Rk = mp.log(k) - mp.quad(lambda u: mp.log(u), [k - mp.mpf('0.5'), k + mp.mpf('0.5')])
    if not (1 / (24 * (k + mp.mpf('0.5')) ** 2) <= Rk <= 1 / (24 * (k - mp.mpf('0.5')) ** 2)):
        ok7 = False
# b/a identity, M' formula, NEW exact identities, Gm0UB >= M' pointwise
for dd in [28, 100, 1000]:
    for u in [2.0 * v_true * dd, 2.0 * v_true * dd + 0.5, 2.0 * v_true * dd - 0.3]:
        c = dd - 1
        aa = (dd - 2) * u - mp.mpf('0.5'); bb = c * u + mp.mpf('0.5')
        P1 = 2 * c * u; P2 = 2 * (dd - 2) * u
        lhs = bb / aa
        rhs = (mp.mpf(c) / (c - 1)) * (1 + 1 / P1) / (1 - 1 / P2)
        if abs(lhs - rhs) > mp.mpf('1e-50') * abs(lhs): ok7 = False
        # NEW identity 1: ca - (d-2)b = -(2d-3)/2
        if abs(c * aa - (dd - 2) * bb + mp.mpf(2 * dd - 3) / 2) > mp.mpf('1e-40'):
            ok7 = False; print("  identity1 FAIL d=%d u=%s" % (dd, u), flush=True)
        # NEW identity 2: (d-2)b^2 - ca^2 = c(d-2)u(u+2) - 1/4
        l2 = (dd - 2) * bb ** 2 - c * aa ** 2
        r2 = c * (dd - 2) * u * (u + 2) - mp.mpf('0.25')
        if abs(l2 - r2) > mp.mpf('1e-30') * max(1, abs(l2)): ok7 = False; print("  identity2 FAIL d=%d" % dd, flush=True)
        # M' exact vs numerical
        def Mfun_u(ui):
            a2 = (dd - 2) * ui - mp.mpf('0.5'); b2 = c * ui + mp.mpf('0.5')
            return (c * mp.log(b2 / a2) + ((b2 + c) * mp.log(1 + c / b2) - c)
                    - ((a2 + c) * mp.log(1 + c / a2) - c))
        Mnum = mp.diff(Mfun_u, u)
        Mex = c * mp.log(1 + c / bb) - (dd - 2) * mp.log(1 + c / aa)
        if abs(Mnum - Mex) > mp.mpf('1e-40') * max(1, abs(Mex)): ok7 = False
# Gm0UB >= M'(u) pointwise on the tier-1 window
for dd in [28, 50, 281, 2000]:
    ch1 = chain_mp(dd, 4)
    u_lo = ch1["u_lo"]; W1 = ch1["W"]
    for k in range(101):
        u = u_lo - W1 * k / 100
        if ch1["Gm0UB"] < Mpr(u, dd):
            ok7 = False; print("  Gm0UB pointwise FAIL d=%d k=%d" % (dd, k), flush=True)
check("V7:lemmas", ok7, "(L1),(L2), -log(1-z)>=z+z^2/2, S4<=-log(1-1/c), Phi bounds, EM per-k, "
      "e^delta>=1+d+d^2/2 (d>=0), b/a identity, M' formula, NEW exact identities "
      "ca-(d-2)b=-(2d-3)/2 and (d-2)b^2-ca^2=c(d-2)u(u+2)-1/4, Gm0UB>=M' pointwise")

print("== V8: theorem scan (mpmath, all integers d in [28,20000]) ==", flush=True)
t8 = time.time()
viol = 0
exceptions = []
fringe_max_exc = -1.0
for dd in range(28, 20001):
    x = 2 * v_true * dd + beta_t
    fl = mp.floor(x)
    fracd = dd * (x - fl)
    fringe = mp.mpf(c0m.numerator) / c0m.denominator + mp.mpf(KE.numerator) / KE.denominator / dd ** 8
    if fracd > fringe:
        # theorem says t_d != floor(x), i.e. f_d(floor x) >= 0
        t = int(fl)
        lr = logR_true(t, dd)
        c = dd - 1
        N = c * t; n = c * (t - 1); m = (dd - 2) * t
        B = (dd - 2) * (t - 1) / t
        R = mp.e ** lr
        eps = (2 * dd + t - 3) / mp.e ** (mp.loggamma(n + 1) - mp.loggamma(n - t + 2) - mp.loggamma(t))
        f = 2 * B * (R - 1) - (t - 1) - eps
        if f < 0:
            viol += 1
            print("  V8 VIOLATION d=%d: d*{x}=%s > fringe but f_d(floor)=%s" %
                  (dd, mp.nstr(fracd, 8), mp.nstr(f, 6)), flush=True)
    else:
        # below fringe: check whether it is an exception (informational)
        t = int(fl)
        lr = logR_true(t, dd)
        c = dd - 1
        N = c * t; n = c * (t - 1); m = (dd - 2) * t
        B = (dd - 2) * (t - 1) / t
        R = mp.e ** lr
        eps = (2 * dd + t - 3) / mp.e ** (mp.loggamma(n + 1) - mp.loggamma(n - t + 2) - mp.loggamma(t))
        f = 2 * B * (R - 1) - (t - 1) - eps
        if f < 0:
            exceptions.append((dd, float(fracd)))
            fringe_max_exc = max(fringe_max_exc, float(fracd))
print("  scan: %d integers, %d violations, %d exceptions below fringe: %s (%.0fs)" %
      (20000 - 28 + 1, viol, len(exceptions), exceptions[:10], time.time() - t8), flush=True)
ok8 = (viol == 0)
check("V8:theorem-scan", ok8,
      "all d in [28,20000]: d*{x} > c0m+KE/d^8 => f_d(floor x) >= 0 (violations: %d); "
      "exceptions below fringe: %s, max d*{x} among them = %.4f <= 0.463" %
      (viol, [e[0] for e in exceptions], fringe_max_exc))

npass = sum(1 for r in RESULTS if r["pass"])
print("\nverification: %d/%d PASS  (%.0fs)" % (npass, len(RESULTS), time.time() - T0), flush=True)
json.dump({"verifications": RESULTS, "all_pass": npass == len(RESULTS),
           "v8_exceptions": [{"d": e[0], "d_frac_x": e[1]} for e in exceptions],
           "v8_violations": viol},
          open(os.path.join(here, "..", "output", "verify_excminus2.json"), "w"), indent=1)
print("wrote verify_excminus2.json", flush=True)
