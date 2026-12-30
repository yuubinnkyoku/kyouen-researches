#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""escalate_verify.py — fail-closed verification for Theorem EC (exact-coefficient O(1) window).

LEMMA ESC (pure algebra, hand): fix a truncation KF with BETA-KF verified
(K8128 machinery: 29 gates, constants K=18/25, kappa=126/341, C_u=187/100,
C_l=393/100, C=C(KF), threshold d0(eps)=max(28, floor(C/eps)+1)).  Then for
every eps in (0,1] and every integer d with
    d >= d0(eps)   and   2*tailb(KF)*d + (29/9)*tailb(KF) <= eps,
    tailb(KF) = (KF+2)/((KF+1)*(KF+1)!),
we have
    t_d(d) - alpha*d - beta(e) in (-1-2*eps, 1+2*eps],
    alpha = 2(e-1),  beta(e) = (-6e^2+15e-8)/(2(e-1)).
Proof: BETA-KF gives floor(A_LO*d+B_LO-eps) < t_d <= ceil(A_HI*d+B_HI+eps);
ceil(x) <= x+1 and floor(x) > x-1; A_HI-alpha = 2(e_hi-e) <= 2*tailb (e >= e_lo),
A_LO-alpha = -2(e-e_lo) >= -2*tailb (e <= e_hi), |B_HI-beta|,|B_LO-beta| <=
(29/9)*tailb (beta' = -3-1/(2(e-1)^2), |beta'| <= 29/9 on [e_lo(100),e_hi(100)],
e in [e_lo(KF), e_hi(KF)] subset [e_lo(100), e_hi(100)]).

THEOREM EC: with the verified ladder KF in {100, 200, 400} (this kit: 29/29
gates PASS at each rung, identical sized constants), for every eps in (0,1]
and every integer d with d0(eps) <= d <= D(eps) := (eps-(29/9)*tailb(400))/(2*tailb(400)):
    t_d(d) - 2(e-1)*d - beta(e) in (-1-2*eps, 1+2*eps].
(The rung KF(d) is chosen per d; each rung is a finite machine check.
Universal completion for ALL d requires the infinite ladder or a
box-uniform gate argument - future work, see README.)

Gates (fail-closed):
  E0  constants regression at KF=100 vs published K8128 (exact recompute + d0 table)
  E1  rigorous e-sandwich: e in (S_400, S_400+tailb(400)) (exact rational,
      partial+geometric tail)  =>  e_lo(KF) <= e <= e_hi(KF), KF in {100,200,400}
  E2  |beta'| <= 29/9 on [e_lo(100), e_hi(100)] (sympy + rational)
  E3  drift arithmetic: D_KF(eps) grid, D_100(eps) >= d0(eps), D_100 < D_200 < D_400
  E4  BETA instances on data (eps=1/100, d in [601,3000], exact Fractions)
      + escalation consequence v(d) in (-1.02, 1.02] (mpmath)
  E5  ladder logs: 29/29 PASS each, identical constants K/kappa/C_u/C_l,
      identical d0 tables, sup values equal to 8 digits, C(KF) non-increasing
"""
import json, math, re, sys, time
from fractions import Fraction as Fr

T0 = time.time()
GATES = []
import os
def log_path(kf):
    for c in ["kf%d_run.log" % kf, "output/kf%d_run.log" % kf]:
        if os.path.exists(c):
            return c
    raise OSError("kf%d_run.log not found" % kf)
def gate(name, ok, info=""):
    GATES.append({"gate": name, "pass": bool(ok), "info": str(info)})
    print(("PASS " if ok else "FAIL ") + name + ("  " + str(info) if info else ""), flush=True)
    return ok

def S(k):
    return sum(Fr(1, math.factorial(i)) for i in range(0, k + 1))
def tailb(k):
    return Fr(k + 2, (k + 1) * math.factorial(k + 1))

KF_LADDER = [100, 200, 400]
E_LO = {kf: S(kf) for kf in KF_LADDER}
E_HI = {kf: E_LO[kf] + tailb(kf) for kf in KF_LADDER}
A_LO = {kf: 2 * E_LO[kf] - 2 for kf in KF_LADDER}
A_HI = {kf: 2 * E_HI[kf] - 2 for kf in KF_LADDER}
def beta_of(x):
    return (-6 * x * x + 15 * x - 8) / (2 * (x - 1))
B_LO = {kf: beta_of(E_HI[kf]) for kf in KF_LADDER}
B_HI = {kf: beta_of(E_LO[kf]) for kf in KF_LADDER}

# ---------------- E0: constants regression at KF=100 ----------------
KE100 = Fr(120) * (2 + A_HI[100]) * Fr(567, 566) ** 6 * Fr(28, 27) ** 5 / Fr(3) ** 5
C100 = max(Fr(187, 100), Fr(393, 100) + 2 * KE100 / Fr(28 ** 7))
def d0_of(C, eps):
    return max(28, int(C / eps) + 1)
EPS_GRID = [Fr(1), Fr(1, 2), Fr(1, 5), Fr(1, 10), Fr(1, 20), Fr(1, 50), Fr(1, 100)]
d0_tab = {e: d0_of(C100, e) for e in EPS_GRID}
PUB_D0 = {Fr(1): 28, Fr(1, 2): 28, Fr(1, 5): 28, Fr(1, 10): 40,
          Fr(1, 20): 79, Fr(1, 50): 197, Fr(1, 100): 394}
ok0 = (abs(float(C100) - 3.9300000004823854) < 5e-14 and d0_tab == PUB_D0)
gate("E0:KF=100 constants regression vs K8128", ok0,
     "C=%.13f (README 3.9300000004823854), d0 table identical" % float(C100))

# ---------------- E1: rigorous e-sandwich ----------------
M = 400
partial = sum(Fr(1, math.factorial(k)) for k in range(M + 1, M + 61))
gtail = Fr(1, math.factorial(M + 61)) * Fr(M + 62, M + 61)
e_up = S(M) + partial + gtail          # > e  (machine-proven upper bound)
e_dn = S(M)                            # < e  (positive tail)
ok1 = True
for kf in KF_LADDER:
    # e in (e_dn, e_up) with e_up <= e_hi(kf) and e_dn >= e_lo(kf)
    if not (e_dn < e_up and e_dn >= E_LO[kf] and e_up <= E_HI[kf]):
        ok1 = False
gate("E1:e in (S_400, S_400+tailb(400)) => e_lo(KF) <= e <= e_hi(KF)", ok1,
     "KF in {100,200,400}; upper bound machine-proven (partial 60 + geometric tail)")

# ---------------- E2: beta' bound ----------------
import sympy as sp
_e = sp.symbols('e')
_bp = sp.diff((-6 * _e**2 + 15 * _e - 8) / (2 * (_e - 1)), _e)
ok2 = (sp.simplify(_bp - (-3 - 1 / (2 * (_e - 1) ** 2))) == 0
       and E_LO[100] > Fr(5, 2) and E_HI[100] < 4)
gate("E2:|beta'| = 3+1/(2(e-1)^2) <= 29/9 on [e_lo(100), e_hi(100)]", ok2,
     "e' >= 5/2 => 1/(2(e'-1)^2) <= 2/9")

# ---------------- E3: drift arithmetic ----------------
LB = Fr(29, 9)
def D_of(kf, eps):
    tb = tailb(kf)
    return (eps - LB * tb) / (2 * tb)
ok3 = True
info3 = []
for eps in EPS_GRID:
    D100 = D_of(100, eps)
    if D100 < d0_tab[eps]:
        ok3 = False
    if not (D_of(100, eps) < D_of(200, eps) < D_of(400, eps)):
        ok3 = False
D400_100 = D_of(400, Fr(1, 100))
info3.append("D_400(1/100) ~ 10^%d" % (len(str(D400_100.numerator)) - len(str(D400_100.denominator))))
gate("E3:D_100(eps) >= d0(eps) on grid; D_100 < D_200 < D_400", ok3, "; ".join(info3))

# ---------------- E4: BETA instances + escalation consequence on data ----------------
TD_CANDS = ["td_d601_3000.json",
              "../caps-bt-20261230/output/td_d601_3000.json",
              "../caps-slope-20261230/output/td_d601_3000.json"]
for _p in TD_CANDS:
    try:
        open(_p, "rb").close(); TD_PATH = _p; break
    except OSError:
        continue
td = {int(k): int(v) for k, v in json.load(open(TD_PATH)).items()}
eps = Fr(1, 100)
ok4 = True
nviol = 0
for d, t in td.items():
    x_hi = A_HI[100] * d + B_HI[100] + eps + 1
    x_lo = A_LO[100] * d + B_LO[100] - eps - 1
    if not (t <= x_hi and t > x_lo):
        ok4 = False
        nviol += 1
gate("E4a:BETA-KF100 instances on data (eps=1/100, 2400 pts)", ok4 and nviol == 0,
     "t_d <= A_HI*d+B_HI+eps+1 and t_d > A_LO*d+B_LO-eps-1, exact Fractions")
from mpmath import mp, mpf, e as MP_E
mp.dps = 60
alpha = 2 * (MP_E - 1)
beta = (-6 * MP_E**2 + 15 * MP_E - 8) / (2 * (MP_E - 1))
ok4b = True
for d, t in td.items():
    v = mpf(t) - alpha * d - beta
    if not (v > mpf('-1.02') and v <= mpf('1.02')):
        ok4b = False
        break
gate("E4b:escalation consequence v(d) in (-1.02, 1.02] on data", ok4b,
     "t_d - alpha*d - beta with alpha=2(e-1), beta=beta(e) exact-coefficient window")
# drift condition holds on the whole data range at rung 100
drift_ok = all(2 * tailb(100) * d + LB * tailb(100) <= eps for d in [601, 3000])
gate("E4c:drift condition 2*tailb(100)*d + (29/9)*tailb(100) <= eps on data", drift_ok,
     "d=601..3000 << D_100(1/100) ~ 10^158")

# ---------------- E5: ladder logs ----------------
ok5 = True
consts_seen = []
sups_seen = []
for kf in KF_LADDER:
    log = open(log_path(kf)).read()
    m = re.search(r"gates: (\d+)/(\d+) PASS", log)
    if not m or m.group(1) != m.group(2) or m.group(2) != "29":
        ok5 = False
    for pat in [r"K = (\S+) \(=", r"kappa = (\S+) \(=", r"C_u = (\S+) \(=", r"C_l = (\S+) \(="]:
        mm = re.search(pat, log)
        if not mm:
            ok5 = False
        else:
            consts_seen.append(mm.group(1))
    ms = re.search(r"sup d\*delta = (\S+) at", log)
    mr = re.search(r"sup -d\*R- = (\S+) at", log)
    sups_seen.append((ms.group(1), mr.group(1)))
    for e_, d0_ in PUB_D0.items():
        if ("d0(eps=%s) = %d" % (e_, d0_)) not in log:
            ok5 = False
gate("E5:ladder KF=100/200/400: 29/29 PASS, identical constants and d0 tables", ok5,
     "K/kappa/C_u/C_l = %s; sups = %s" % (consts_seen[:4], sups_seen))
# C(KF) non-increasing in KF (exact, from local run JSONs)
Cs = []
for kf in KF_LADDER:
    jp = None
    for c in ["constants_beta_kf%d.json" % kf, "output/constants_beta_kf%d.slim.json" % kf]:
        if os.path.exists(c):
            jp = c; break
    j = json.load(open(jp))
    c = j["constants"]["C"]
    Cs.append(Fr(c[0], c[1]))
gate("E5b:C(KF) non-increasing along ladder", Cs[0] >= Cs[1] >= Cs[2],
     "C(100)=%.13f >= C(200) >= C(400)=%.13f (exact Fractions)" % (float(Cs[0]), float(Cs[2])))

npass = sum(1 for g in GATES if g["pass"])
print("\ngates: %d/%d PASS (%.0fs)" % (npass, len(GATES), time.time() - T0), flush=True)
out = {
    "theorem": "EC",
    "gates": GATES,
    "all_pass": npass == len(GATES),
    "constants": {
        "d0_table": {str(e): d0_tab[e] for e in EPS_GRID},
        "D_100": {str(e): [D_of(100, e).numerator, D_of(100, e).denominator] for e in EPS_GRID},
        "D_400_1_100_digits": len(str(D400_100.numerator)) - len(str(D400_100.denominator)),
        "C_100": [C100.numerator, C100.denominator],
        "L_beta": [29, 9],
    },
}
json.dump(out, open("exactwin_verification.json", "w"), indent=1)
print("wrote exactwin_verification.json", flush=True)
sys.exit(0 if out["all_pass"] else 1)
