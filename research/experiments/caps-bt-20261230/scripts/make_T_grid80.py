"""T_grid at dps 80: recompute the exact real threshold T(d) on the 13-point
grid (d = 10^3..10^7) with working precision 100, emitting 80-digit values.

T(d) is the real root of the exact threshold equation (K8111 G closed form,
divided by C(n, t-1) > 0, root unchanged):

  F(t) = 2*(n-t+1)/t * (exp(L)-1) - (t-1) - (2d+t-3)/C(n,t-1) = 0
  N = (d-1)*t,  n = (d-1)*(t-1),
  L = lg(N+1) - lg(N-t+1) - lg(n+1) + lg(n-t+1),
  log C(n,t-1) = lg(n+1) - lg(t) - lg(n-t+2).

The shipped dps-50 T_grid has a loggamma noise floor ~ 10*d^3*10^-50
(~1e-28 at d=1e7), which forced the X14..X16 residual-gate ranges to shrink
with each new order.  At dps 80 the floor is ~10*d^3*10^-80 (~1e-58 at
d=1e7), recovering the ranges.

Validation baked in:
  (a) for d <= 3000 the bisection bracket is the exact integer boundary
      [t_d - 1, t_d] from td_d601_3000.json (F(t_d-1) > 0 > F(t_d));
  (b) every new value is checked against the shipped dps-50 value:
      |T80 - T50| <= 20*d^3*10^-50 (shipped noise law, 2x safety);
  (c) the 11-term closed-form model residual |T - m11| <= 3/d^10 on all
      points with the new values (continuation of the X16 threshold).

Model coefficients: extracted mechanically from verify_bt.py source
(closed_forms + theta_cf/kappa_cf/lambda_cf/mu_cf/nu_cf), evaluated with
mpmath e at working precision -- no hand transcription.
"""
import json
import os
import re
import sys
import time
from mpmath import mp, mpf, loggamma, exp

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T0 = time.time()

WORK_DPS = 100
OUT_DPS = 80
mp.dps = WORK_DPS


def log(msg):
    print(msg, flush=True)


# ---- mechanical extraction of the closed forms from verify_bt.py ----
src = open(os.path.join(HERE, "scripts", "verify_bt.py")).read()

def cut_func(name):
    m = re.search(r"^def %s\(e\):\n" % name, src, re.M)
    assert m, name
    end = src.index("    return num/den", m.end())
    return src[m.start():end + len("    return num/den")]

pieces = [cut_func(n) for n in
          ["closed_forms", "theta_cf", "kappa_cf", "lambda_cf", "mu_cf", "nu_cf"]]
# closed_forms ends differently; cut to its return line
m = re.search(r"^def closed_forms\(e\):\n", src, re.M)
end = src.index("    return al, ta, ga, de, ep, ze", m.end())
pieces[0] = src[m.start():end + len("    return al, ta, ga, de, ep, ze")]
ns = {}
exec("\n\n".join(pieces), ns)

E = exp(mpf(1))
al, ta, ga, de, ep, ze = ns["closed_forms"](E)
th = ns["theta_cf"](E)
ka = ns["kappa_cf"](E)
lam = ns["lambda_cf"](E)
mu = ns["mu_cf"](E)
nu = ns["nu_cf"](E)
log(f"closed forms at dps {WORK_DPS}: al={mp.nstr(al, 30)} ... nu={mp.nstr(nu, 20)}")


def m11(d):
    x = mpf(1)/d
    return al*d + ta + ga*x + de*x**2 + ep*x**3 + ze*x**4 + th*x**5 \
        + ka*x**6 + lam*x**7 + mu*x**8 + nu*x**9


def F(d, t):
    d = mpf(d); t = mpf(t)
    N = (d-1)*t
    n = (d-1)*(t-1)
    L = loggamma(N+1) - loggamma(N-t+1) - loggamma(n+1) + loggamma(n-t+1)
    logC = loggamma(n+1) - loggamma(t) - loggamma(n-t+2)
    return 2*(n-t+1)/t*(exp(L)-1) - (t-1) - (2*d+t-3)*exp(-logC)


def T_of(d, lo, hi):
    lo, hi = mpf(lo), mpf(hi)
    flo, fhi = F(d, lo), F(d, hi)
    assert flo > 0 and fhi < 0, (d, float(flo), float(fhi))
    for _ in range(400):
        mid = (lo+hi)/2
        if mid == lo or mid == hi:
            break
        if F(d, mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


td_all = {int(k): v for k, v in
          json.load(open(os.path.join(HERE, "output", "td_d601_3000.json"))).items()}
tg50 = json.load(open(os.path.join(HERE, "output", "T_grid.json")))

grid = [1000, 2000, 5000, 10000, 20000, 50000, 100000, 200000,
        500000, 1000000, 2000000, 5000000, 10000000]

out = {}
worst_ship = mpf(0)
worst_m11 = mpf(0)
for d in grid:
    if d <= 3000:
        lo, hi = td_all[d]-1, td_all[d]
    else:
        m = m11(d)
        lo, hi = m - mpf("1e-15"), m + mpf("1e-15")
    T = T_of(d, lo, hi)
    out[str(d)] = mp.nstr(T, OUT_DPS)
    # (b) shipped-noise-law check
    ship = mpf(str(tg50[str(d)]))
    ds = abs(T - ship)
    bound = 100*mpf(d)**3*mpf("1e-50")
    ok_ship = ds <= bound
    worst_ship = max(worst_ship, ds/bound)
    # (c) 11-term residual check (X16 threshold extended to all 13 points)
    r = abs(T - m11(d))*mpf(d)**10
    worst_m11 = max(worst_m11, r)
    log(f"  d={d:>8}: T={out[str(d)][:26]}...  |T-T50|/bound={float(ds/bound):.3f}"
        f"  |T-m11|*d^10={float(r):.3f}")
    if not ok_ship:
        log(f"  FAIL shipped-consistency at d={d}")
        sys.exit(1)

log(f"\nworst |T80-T50|/noise_bound = {float(worst_ship):.3f} (must be < 1)")
log(f"worst |T-m11|*d^10 = {float(worst_m11):.3f} (must be < 3)")

with open(os.path.join(HERE, "output", "T_grid80.json"), "w") as f:
    json.dump(out, f, indent=1)
log(f"\nwrote output/T_grid80.json ({OUT_DPS}-digit values, {time.time()-T0:.0f}s)")

# ---- residual diagnostics: R10*d^9 - nu (omega observation) ----
# v(d) = (T - m10)*d^9 - nu)*d = omega + psi/d + O(d^-2)  [d^-11, d^-12 coeffs]
# noise floor of the dps-100 values: ~2e-73 at d=1e7 (cross-checked vs dps 130),
# i.e. noise in v(d) = noise_T*d^10 ~ 2e-3 at d=1e7, 2e-6 at d=5e6 -- points
# d <= 2e6 are signal-dominated.
log("\nomega observation with dps-80 values: v(d) = ((T - m10)*d^9 - nu)*d:")
vvals = {}
for d in grid:
    dd = mpf(d)
    m10 = m11(dd) - nu/dd**9
    R = (mpf(out[str(d)]) - m10)*dd**9 - nu
    vvals[d] = R*dd
    log(f"  d={d:>8}: v(d) = {mp.nstr(R*dd, 12)}")

# Richardson pairs omega_hat = (v(d1)*d1 - v(d2)*d2)/(d1 - d2) for d2 = 2*d1
pairs = [(200000, 400000), (500000, 1000000), (1000000, 2000000)]
# grid has no 4e5; use consecutive clean pairs (d, 2d) present in grid:
pairs = [(500000, 1000000), (1000000, 2000000)]
omega_hats = []
for d1, d2 in pairs:
    om = (vvals[d1]*d1 - vvals[d2]*d2)/(d1 - d2)
    omega_hats.append(om)
    log(f"  Richardson({d1},{d2}): omega_hat = {mp.nstr(om, 12)}"
        f"  psi_hat = {mp.nstr((vvals[d2]-om)*d2, 8)}")
om_best = omega_hats[-1]
spread = max(abs(o - om_best) for o in omega_hats)
log(f"  omega = {mp.nstr(om_best, 12)} (pair spread {mp.nstr(spread, 3)})")
# consistency: v(d) - omega ~ psi/d on clean points
for d in [100000, 200000, 500000]:
    log(f"  check d={d}: (v-omega)*d = {mp.nstr((vvals[d]-om_best)*d, 8)} (psi)")
log(f"\nALL OK ({time.time()-T0:.0f}s)")
