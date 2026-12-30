#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""unitwin_derive.py — Theorem EW (universal unit window with O(1/d) fringe).

THEOREM EW (corollary of Theorem EU, K8134; no new analytic machinery):
  Let e be the true Euler number, v = e-1, beta(v) = (1+3v-6v^2)/(2v),
  x(d) = 2(e-1)d + beta(e), E(d) = t_d(d) - x(d), where
  t_d(d) = min{t >= 3 : I_d(t) < 0}  (CAPS diagonal threshold, K8118 axis).
  With the EU constants C_u = 187/100, C_l = 393/100,
  KE = 120(2+2VHI)(567/566)^6(28/27)^5/3^5:

  For ALL integers d >= 28:
    (1) t_d(d) in {floor(x), floor(x)+1, floor(x)+2}
    (2) -(C_l + KE/d^8)/d <= E(d) <= 1 + (C_u + KE/d^8)/d
    (3) if (C_l+KE/d^8)/d < frac(x) < 1 - (C_u+KE/d^8)/d then t_d = ceil(x)
        (i.e. E = 1-frac(x) in (0,1))
    (4) t_d = floor(x)   => frac(x) <= (C_l + KE/d^8)/d
        t_d = floor(x)+2 => frac(x) >= 1 - (C_u + KE/d^8)/d

  Corollaries (with K8129 Theorem NL + Weyl equidistribution):
    limsup E <= 1, liminf E >= 0                      [from (2), fringe -> 0]
    osc E = 1 exactly; limsup E = 1, liminf E = 0     [NL: osc >= 1]
    E takes values densely in (0,1)                   [Weyl + (3)]

Proof sketch (full chain in README section 3): EU's chains hold for EVERY
integer t in the windows, not just the two points EU applies them to:
  (U) t in [x, x+2):  f_d(t) <= R+(d) - (t-x) - eps(t),   R+ <= C_u/d
  (L) t in (x-2, x]:  f_d(t) >= R-(d) + (x-t) - eps(t),   -R- <= C_l/d
Applying (L) at t = floor(x)-1 (margin ~0.86) and (U) at t = floor(x)+2
(margin ~0.93) gives (1); the contrapositives of (L) at floor(x) and (U) at
floor(x)+1 give (4); (2) and (3) follow. This halves EU's width-2 window
(E in (-1-eps, 1+eps]) to the unit window [0,1] with an O(1/d) fringe,
valid from d = 28 with no d0(eps) delay.

Gates (all exact rationals; no floats in any gate):
  W1  claim-A margin: 1 - C_l/28 - KE/28^9 > 0       (f_d(floor(x)-1) > 0)
  W2  claim-B margin: 1 - C_u/28 - KE/28^9 > 0       (f_d(floor(x)+2) < 0)
  W3a eps-bound seed: 2(1+VHI)*28^10 <= KE*27^84     (eps <= KE/d^9 at 28)
  W3b eps-bound step: 27^3*(28/29)^10 > 1            (induction d -> d+1)
      For every t in [floor(x)-1, floor(x)+2]:
        eps(t) = (2d+t-3)/C(n,t-1) <= 2(1+VHI)*d / 27^(3d):
        numerator: 2d+t-3 <= 2d + x - 1 < 2d + 2*VHI*d  (beta < 0 on box, G8e)
        denominator: C(n,t-1) >= (n/(t-1))^(t-1) = (d-1)^(t-1) >= 27^(3d)
        (t-1 >= 3d by G8b: x-2 >= 3d+1; binomial bound C(n,k) >= (n/k)^k).
      Self-contained: does not reuse BETA's KE derivation.
  W4  exact spot check: eps(worst t in window) <= KE/d^9 for d in [28,60]
  W5  constants cross-check vs caps-boxuniform-20261230 constants_box.json
"""
import json, math, os, sys, time
sys.set_int_max_str_digits(2000000)
from fractions import Fraction as Fr

T0 = time.time()
GATES = []
def gate(name, ok, info=""):
    GATES.append({"gate": name, "pass": bool(ok), "info": str(info)})
    print(("PASS " if ok else "FAIL ") + name + ("  " + str(info) if info else ""), flush=True)
    return ok

# ================= constants (identical to EU / BETA) =================
KF = 100
E_LOr = sum(Fr(1, math.factorial(k)) for k in range(KF + 1))          # S_100
E_HIr = E_LOr + Fr(KF + 2, (KF + 1) * math.factorial(KF + 1))
VLO, VHI = E_LOr - 1, E_HIr - 1
KE = Fr(120) * (2 + 2 * VHI) * Fr(567, 566) ** 6 * Fr(28, 27) ** 5 / Fr(3) ** 5
K = Fr(18, 25)
kap = Fr(126, 341)
C_u = Fr(187, 100)
C_l = Fr(393, 100)
print("VLO=%.30f  VHI-VLO~%.3e  KE=%.12f" % (float(VLO), float(VHI - VLO), float(KE)), flush=True)
gate("W0a:kappa==14K/(28-K) (EU G2k)", kap == 14 * K / (28 - K))
gate("W0b:KE in (3,4) (EU constant)", Fr(3) < KE < Fr(4))

# ================= W1/W2: claim margins at d = 28 =================
# (A) f_d(floor(x)-1) >= R- + (1+frac(x)) - eps >= 1 - C_l/d - eps > 0
m1 = 1 - C_l / 28 - KE / 28 ** 9
gate("W1: 1 - C_l/28 - KE/28^9 > 0 (claim A margin)", m1 > 0,
     "1 - C_l/d - KE/d^9 increasing in d; margin at 28 = %.9f" % float(m1))
# (B) f_d(floor(x)+2) <= R+ - (2-frac(x)) - eps <= C_u/d - (2-frac(x)) - eps < 0
#     since 2-frac(x) > 1 and 1 - C_u/28 - KE/28^9 > 0
m2 = 1 - C_u / 28 - KE / 28 ** 9
gate("W2: 1 - C_u/28 - KE/28^9 > 0 (claim B margin)", m2 > 0,
     "2-frac(x) > 1 > C_u/d + KE/d^9 for all d >= 28; margin at 28 = %.9f" % float(m2))

# ================= W3: universal eps bound on the full window =================
# eps(t) = (2d+t-3)/C(n,t-1), n = (d-1)(t-1).
# For t in [floor(x)-1, floor(x)+2]:
#   floor(x)-1 >= x-2 >= 3d+1  (G8b)  =>  t-1 >= 3d,  n/(t-1) = d-1 >= 27
#   C(n,t-1) >= (n/(t-1))^(t-1) >= 27^(3d)
#   2d+t-3 <= 2d+x-1 < 2d+2*VHI*d = 2(1+VHI)d  (beta(v)<0 on box, G8e)
#   => eps(t) <= 2(1+VHI)d/27^(3d); need <= KE/d^9, i.e.
#      2(1+VHI)*d^10 <= KE*27^(3d)  -- seed at 28, then the RHS/LHS ratio
#      multiplies by 27^3*(d/(d+1))^10 >= 27^3*(28/29)^10 > 1 each step.
lhs_seed = 2 * (1 + VHI) * Fr(28) ** 10
rhs_seed = KE * Fr(27) ** 84
ok3a = lhs_seed <= rhs_seed
margin3a = rhs_seed / lhs_seed
gate("W3a: 2(1+VHI)*28^10 <= KE*27^84 (eps seed at d=28)", ok3a,
     "ratio ~ 10^%.0f" % math.log10(float(margin3a)))
step = Fr(27 ** 3) * Fr(28, 29) ** 10
gate("W3b: 27^3*(28/29)^10 > 1 (eps induction step)", step > 1,
     "ratio = %.6f; (d/(d+1))^10 increasing in d, so d=28 is the worst step" % float(step))
gate("W3: eps(t) <= 2(1+VHI)d/27^(3d) <= KE/d^9, all d>=28, t in window",
     ok3a and step > 1,
     "self-contained eps bound: C(n,k)>=(n/k)^k + G8b (t-1>=3d) + G8e (beta<0)")

# ================= W4: exact spot check of eps at the worst t =================
S400 = sum(Fr(1, math.factorial(k)) for k in range(401))
eL = S400
eH = S400 + Fr(402, 401 * math.factorial(401))
beta_of = lambda ee: (-6 * ee * ee + 15 * ee - 8) / (2 * (ee - 1))
min_log_margin = None
ok4 = True
for dd in range(28, 61):
    x_lo = 2 * (eL - 1) * dd + beta_of(eH)
    F = int(x_lo)                    # floor(x); bracket ~1e-1000*dd wide
    t = F - 1                        # smallest t in the union window
    n = (dd - 1) * (t - 1)
    epst = Fr(2 * dd + t - 3, math.comb(n, t - 1))
    bound = KE / dd ** 9
    if not (epst <= bound):
        ok4 = False
        gate("W4: eps spot d=%d" % dd, False, "eps exceeds KE/d^9")
        break
    lm = math.log10(bound.numerator) - math.log10(bound.denominator) \
        + math.log10(epst.denominator) - math.log10(epst.numerator)
    min_log_margin = lm if min_log_margin is None else min(min_log_margin, lm)
if ok4:
    gate("W4: eps(worst t) <= KE/d^9 exact for d in [28,60]", True,
         "min log10 margin over range = %.1f" % min_log_margin)

# ================= W5: cross-check vs EU constants_box.json =================
here = os.path.dirname(os.path.abspath(__file__))
json_path = os.path.join(here, "..", "..", "caps-boxuniform-20261230", "output", "constants_box.json")
if os.path.exists(json_path):
    j = json.load(open(json_path))
    c = j["constants"]
    fr = lambda p: Fr(p[0], p[1])
    ok5 = (fr(c["K"]) == K and fr(c["kappa"]) == kap and fr(c["C_u"]) == C_u
           and fr(c["C_l"]) == C_l and fr(c["KE"]) == KE
           and fr(c["VLO"]) == VLO and fr(c["VHI"]) == VHI and j["all_pass"])
    gate("W5: constants identical to caps-boxuniform constants_box.json", ok5)
else:
    print("W5: constants_box.json not found (skipped, non-fatal)", flush=True)

npass = sum(1 for g in GATES if g["pass"])
print("gates: %d/%d PASS  (%.0fs)" % (npass, len(GATES), time.time() - T0), flush=True)
out = {"theorem": "EW", "constants": {
    "K": [K.numerator, K.denominator], "kappa": [kap.numerator, kap.denominator],
    "C_u": [C_u.numerator, C_u.denominator], "C_l": [C_l.numerator, C_l.denominator],
    "KE": [KE.numerator, KE.denominator],
    "VLO": [VLO.numerator, VLO.denominator], "VHI": [VHI.numerator, VHI.denominator],
}, "gates": GATES, "all_pass": npass == len(GATES)}
json.dump(out, open(os.path.join(here, "..", "output", "unitwin_constants.json"), "w"), indent=1)
print("wrote ../output/unitwin_constants.json", flush=True)
