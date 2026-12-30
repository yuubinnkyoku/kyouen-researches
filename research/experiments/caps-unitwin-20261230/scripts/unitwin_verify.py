#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""unitwin_verify.py — independent verification of Theorem EW (unit window).

X0: (optional; if the EU kit is present) re-run caps-boxuniform derive
    in-process, assert 34/34 gates and constant equality — chain of custody.
X1: constants regression (recomputed from formulas vs hardcoded vs EU json).
X2: exact integer scan d in [28,300]: I_d(t) at t in {F-1..F+2}, F = floor(x)
    from the exact e-bracket; check claims (1),(2),(3),(4) and the A/B margins;
    collect exceptions (t_d != ceil(x)).
X3: sparse exact points d in {500,1000,1547,2000,3000} (1547 = the K8129
    exception): same checks; report the sign of E(1547) exactly.
X4: mpmath scan d in [28,20000] (dps 40, log-gamma): same claims at scale;
    E statistics, frac(x) decile histogram, exceptions with frac*d vs C_l/C_u.
X5: summary.

Exact checks are big-integer/fraction; X4 is high-precision numeric
(semantic sanity at scale, not part of the proof).
"""
import io, json, math, os, sys, time, contextlib, tempfile
sys.set_int_max_str_digits(2000000)
from fractions import Fraction as Fr
import mpmath as mp

T0 = time.time()
RES = []
def check(name, ok, info=""):
    RES.append({"check": name, "pass": bool(ok), "info": str(info)})
    print(("PASS " if ok else "FAIL ") + name + ("  " + str(info) if info else ""), flush=True)
    return ok

here = os.path.dirname(os.path.abspath(__file__))

# ================= constants =================
KF = 100
E_LOr = sum(Fr(1, math.factorial(k)) for k in range(KF + 1))
E_HIr = E_LOr + Fr(KF + 2, (KF + 1) * math.factorial(KF + 1))
VLO, VHI = E_LOr - 1, E_HIr - 1
KE = Fr(120) * (2 + 2 * VHI) * Fr(567, 566) ** 6 * Fr(28, 27) ** 5 / Fr(3) ** 5
K, kap, C_u, C_l = Fr(18, 25), Fr(126, 341), Fr(187, 100), Fr(393, 100)
fring_l = lambda d: (C_l + KE / d ** 8) / d
fring_u = lambda d: (C_u + KE / d ** 8) / d

# ================= X0: chain of custody to EU (optional) =================
eu_derive = os.path.join(here, "..", "..", "caps-boxuniform-20261230", "scripts", "boxuniform_derive.py")
if os.path.exists(eu_derive):
    try:
        NS = {}
        cwd = os.getcwd()
        tmpd = tempfile.mkdtemp()
        os.chdir(tmpd)
        with contextlib.redirect_stdout(io.StringIO()):
            exec(open(eu_derive).read(), NS)
        os.chdir(cwd)
        ok0 = (all(g["pass"] for g in NS["GATES"]) and len(NS["GATES"]) == 34
               and NS["K"] == K and NS["kap"] == kap and NS["C_u"] == C_u
               and NS["C_l"] == C_l and NS["KEr"] == KE)
        check("X0: EU derive re-run in-process: 34/34 gates, constants identical", ok0)
    except Exception as ex:
        os.chdir(cwd)
        check("X0: EU derive re-run in-process: 34/34 gates, constants identical",
              False, "exception: %r" % ex)
else:
    print("X0: EU kit not found locally (skipped, non-fatal)", flush=True)

# ================= X1: constants regression =================
jpath = os.path.join(here, "..", "output", "unitwin_constants.json")
jj = json.load(open(jpath))
c = jj["constants"]
fr = lambda p: Fr(p[0], p[1])
ok1 = (fr(c["K"]) == K and fr(c["kappa"]) == kap and fr(c["C_u"]) == C_u
       and fr(c["C_l"]) == C_l and fr(c["KE"]) == KE
       and fr(c["VLO"]) == VLO and fr(c["VHI"]) == VHI and jj["all_pass"])
euj = os.path.join(here, "..", "..", "caps-boxuniform-20261230", "output", "constants_box.json")
if os.path.exists(euj):
    ec = json.load(open(euj))["constants"]
    ok1 = ok1 and fr(ec["K"]) == K and fr(ec["C_u"]) == C_u and fr(ec["C_l"]) == C_l
check("X1: constants regression (EW json + EU json + formulas agree)", ok1)

# ================= exact machinery =================
S400 = sum(Fr(1, math.factorial(k)) for k in range(401))
eL = S400
eH = S400 + Fr(402, 401 * math.factorial(401))
beta_of = lambda ee: (-6 * ee * ee + 15 * ee - 8) / (2 * (ee - 1))

def I_d(dd, t):
    N = t * (dd - 1)
    n = (dd - 1) * (t - 1)
    return (2 * (math.comb(N, t) - math.comb(n, t))
            - (t - 1) * math.comb(n, t - 1) - 2 * dd - t + 3)

def scan_exact(dd, stats):
    """exact scan at one d; returns None if fine else failure string"""
    x_lo = 2 * (eL - 1) * dd + beta_of(eH)
    x_hi = 2 * (eH - 1) * dd + beta_of(eL)
    F = int(x_lo)
    if int(x_hi) != F:
        return "floor undetermined at d=%d" % dd
    vals = {t: I_d(dd, t) for t in (F - 1, F, F + 1, F + 2)}
    if vals[F - 1] <= 0:
        return "claim A violated at d=%d: I_d(F-1)=%d" % (dd, vals[F - 1])
    if vals[F + 2] >= 0:
        return "claim B violated at d=%d: I_d(F+2)=%d" % (dd, vals[F + 2])
    if vals[F] < 0:
        td = F
    elif vals[F + 1] < 0:
        td = F + 1
    else:
        td = F + 2
    # claim (2): E in [-(C_l+KE/d^8)/d, 1+(C_u+KE/d^8)/d]
    E_lo = td - x_hi
    E_hi = td - x_lo
    if E_lo < -fring_l(dd) or E_hi > 1 + fring_u(dd):
        return "claim (2) violated at d=%d: E in (%s, %s)" % (dd, float(E_lo), float(E_hi))
    # claim (4)
    if td == F and x_hi - F > fring_l(dd):
        return "claim (4a) violated at d=%d: frac<= %s > %s" % (dd, float(x_hi - F), float(fring_l(dd)))
    if td == F + 2 and 1 - (x_lo - F) > fring_u(dd):
        return "claim (4b) violated at d=%d: 1-frac >= %s > %s" % (dd, float(1 - (x_lo - F)), float(fring_u(dd)))
    # claim (3)
    if x_lo - F > fring_l(dd) and x_hi - F < 1 - fring_u(dd) and td != F + 1:
        return "claim (3) violated at d=%d" % dd
    stats["n"] += 1
    if td != F + 1:
        stats["exc"].append({"d": dd, "td_minus_F": td - F,
                             "frac_lo": float(x_lo - F), "frac_hi": float(x_hi - F),
                             "frac_hi_times_d": float((x_hi - F) * dd),
                             "one_minus_frac_lo_times_d": float((1 - (x_lo - F)) * dd)})
    E_mid = float(td - (x_lo + x_hi) / 2)
    stats["E_min"] = min(stats["E_min"], E_mid)
    stats["E_max"] = max(stats["E_max"], E_mid)
    return None

# ================= X2: exact scan [28,300] =================
stats2 = {"n": 0, "exc": [], "E_min": 9e9, "E_max": -9e9}
bad2 = []
t_ = time.time()
for dd in range(28, 301):
    r = scan_exact(dd, stats2)
    if r:
        bad2.append(r)
check("X2: exact scan d in [28,300] (%d points): claims (1)-(4) all hold" % stats2["n"],
      not bad2,
      "exceptions: %s; E in [%.6f, %.6f] (%.0fs)" %
      (stats2["exc"], stats2["E_min"], stats2["E_max"], time.time() - t_))

# ================= X3: sparse exact points =================
stats3 = {"n": 0, "exc": [], "E_min": 9e9, "E_max": -9e9}
bad3 = []
t_ = time.time()
for dd in [500, 1000, 1547, 2000, 3000]:
    r = scan_exact(dd, stats3)
    if r:
        bad3.append(r)
exc1547 = [e for e in stats3["exc"] if e["d"] == 1547]
info1547 = ""
if exc1547:
    e0 = exc1547[0]
    info1547 = "d=1547: t_d - floor(x) = %d (E < 0 confirmed: %s)" % (
        e0["td_minus_F"], "yes" if e0["td_minus_F"] == 0 else "no")
check("X3: sparse exact points {500,1000,1547,2000,3000}", not bad3,
      "exceptions: %s; %s (%.0fs)" % (stats3["exc"], info1547, time.time() - t_))

# ================= X4: mpmath scan [28,20000] =================
mp.mp.dps = 40
def f_d_mp(dd, t):
    N = t * (dd - 1)
    n = (dd - 1) * (t - 1)
    lC = lambda a, b: mp.loggamma(a + 1) - mp.loggamma(b + 1) - mp.loggamma(a - b + 1)
    R = mp.e ** (lC(N, t) - lC(n, t))
    B = mp.mpf(dd - 2) * (t - 1) / t
    epst = (2 * dd + t - 3) / mp.e ** lC(n, t - 1)
    return 2 * B * (R - 1) - (t - 1) - epst

t_ = time.time()
n4 = 0
bad4 = []
exc4 = []
E_min, E_max = mp.mpf(9), mp.mpf(-9)
deciles = [0] * 10
DMAX = 20000
for dd in range(28, DMAX + 1):
    x = 2 * (mp.e - 1) * dd + (-6 * mp.e ** 2 + 15 * mp.e - 8) / (2 * (mp.e - 1))
    F = int(mp.floor(x))
    fx = x - F
    deciles[min(9, int(fx * 10))] += 1
    vals = {t: f_d_mp(dd, t) for t in (F - 1, F, F + 1, F + 2)}
    if vals[F - 1] <= 0 or vals[F + 2] >= 0:
        bad4.append("margin claim violated at d=%d" % dd)
        continue
    if vals[F] < 0:
        td = F
    elif vals[F + 1] < 0:
        td = F + 1
    else:
        td = F + 2
    E = td - x
    E_min = min(E_min, E)
    E_max = max(E_max, E)
    if E < -(C_l + 1.0 / dd) / dd - mp.mpf("1e-6") or E > 1 + (C_u + 1.0 / dd) / dd + mp.mpf("1e-6"):
        bad4.append("claim (2) violated at d=%d: E=%s" % (dd, mp.nstr(E, 10)))
        continue
    if td == F and fx * dd > float(C_l) + 1e-6:
        bad4.append("claim (4a) violated at d=%d" % dd)
    if td == F + 2 and (1 - fx) * dd > float(C_u) + 1e-6:
        bad4.append("claim (4b) violated at d=%d" % dd)
    if td != F + 1:
        exc4.append({"d": dd, "off": td - F, "frac": float(fx),
                     "frac_times_d": float(fx * dd), "one_minus_frac_times_d": float((1 - fx) * dd)})
    n4 += 1
check("X4: mpmath scan d in [28,%d] (%d points)" % (DMAX, n4), not bad4,
      "E in [%s, %s]; exceptions %d: %s; frac deciles %s (%.0fs)" %
      (mp.nstr(E_min, 8), mp.nstr(E_max, 8), len(exc4),
       exc4[:12], deciles, time.time() - t_))

# ================= X5: summary =================
summary = {
    "theorem": "EW-verify",
    "exact_scan_28_300": {"points": stats2["n"], "exceptions": stats2["exc"],
                          "E_min": stats2["E_min"], "E_max": stats2["E_max"]},
    "sparse_exact": {"exceptions": stats3["exc"]},
    "mpmath_scan_28_20000": {"points": n4, "exceptions": exc4,
                              "E_min": float(E_min), "E_max": float(E_max),
                              "frac_deciles": deciles},
    "checks": RES,
    "all_pass": all(r["pass"] for r in RES),
}
json.dump(summary, open(os.path.join(here, "..", "output", "unitwin_verify.json"), "w"), indent=1)
npass = sum(1 for r in RES if r["pass"])
print("\nverify: %d/%d PASS (%.0fs)" % (npass, len(RES), time.time() - T0), flush=True)
print("wrote ../output/unitwin_verify.json", flush=True)
sys.exit(0 if npass == len(RES) else 1)
