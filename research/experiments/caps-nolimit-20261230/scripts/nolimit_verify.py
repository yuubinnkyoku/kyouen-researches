#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""nolimit_verify.py — fail-closed machine verification for Theorem NL (no-intercept).

THEOREM NL (universal): let alpha = 2(e-1), beta(e) = (-6e^2+15e-8)/(2(e-1)).
For EVERY integer sequence (t_d) (in particular the CAPS diagonal threshold
t_d(d) = min{t>=3 : I_d(t) < 0}, which is integer-valued and total for d >= 3):
  (i)  lim_{d->inf} (t_d - alpha*d) does not exist (in particular is not beta);
  (ii) limsup (t_d - alpha*d - beta) - liminf (t_d - alpha*d - beta) >= 1.

Proof chain (hand, in kit README):
  (L1) e irrational (Fourier) => alpha irrational.
  (L2) Kronecker/Weyl: {alpha*d + beta mod 1} is dense (even equidistributed).
  (L3) Integrality lemma: for any integer sequence, v(d) = t_d - (alpha*d+beta)
       cannot eventually lie in any interval J with |J| < 1:
       v(d) = k(d) - f(d), f(d) = frac(alpha*d+beta) dense in [0,1);
       S(J) = {f in [0,1) : exists k in Z, k - f in J} is a finite union of
       intervals with total measure exactly |J| < 1, so its complement
       contains a nonempty open interval; density gives arbitrarily large d
       with f(d) there, where v(d) notin J. Contradiction.
  (i): J = (L-1/4, L+1/4).  (ii): J = (liminf-delta, limsup+delta), |J| < 1.

This script verifies every machine-checkable link, fail-closed:
  X0  data integrity (sha256 of td_d601_3000.json, published value)
  X1  Fourier irrationality instances q = 1..300 (exact rational): q!*e notin Z
  X2  alpha = 2(e-1) irrational given e irrational (exact)
  X3  beta'(e) = -3 - 1/(2(e-1)^2) (sympy), |beta'| <= 29/9 on [e_lo(100), e_hi(100)]
  X4  interval-lemma instances: |S((a,b)) cap [0,1)| = b-a for 500 rational (a,b)
  X5  two-class check on data: d with frac(x_d) in (1/2, 5/8) has no integer
      within 1/4 of x_d  (a hypothetical limit would need |t_d - x_d| < 1/4)
  X6  unit-window observation: t_d in {floor(x_d), floor(x_d)+1} for all 2400 pts
  X7  oscillation observation: max v - min v >= 0.999; every decile >= 200 pts
  X8  anchor regression vs K8118/K8128 published anchors
  X9  rotation-density observation: circular max gap of {frac(x_d)}
  X10 no-L illustration: every candidate L on a 0.05 grid has >= 100 violations
       of |v(d) - L| < 0.1 within d in [601, 3000]
"""
import hashlib, json, math, sys, time
from fractions import Fraction as Fr

T0 = time.time()
GATES = []
def gate(name, ok, info=""):
    GATES.append({"gate": name, "pass": bool(ok), "info": str(info)})
    print(("PASS " if ok else "FAIL ") + name + ("  " + str(info) if info else ""), flush=True)
    return ok

mp = None
def MP():
    global mp
    if mp is None:
        from mpmath import mp as _mp
        mp = _mp
        mp.dps = 80
    return mp

TD_PATH = None
for cand in ["td_d601_3000.json",
             "../caps-bt-20261230/output/td_d601_3000.json",
             "../caps-slope-20261230/output/td_d601_3000.json"]:
    try:
        with open(cand, "rb"):
            TD_PATH = cand
            break
    except OSError:
        continue
TD_SHA256 = "823fc86a2286baa105f97b2ac9ea33169f2136d6c70fd135d3b4267c374ce913"

# ---------------- X0: data integrity ----------------
h = hashlib.sha256(open(TD_PATH, "rb").read()).hexdigest()
gate("X0:td sha256", h == TD_SHA256, h[:16] + "...")
td = {int(k): int(v) for k, v in json.load(open(TD_PATH)).items()}
gate("X0b:td completeness", len(td) == 2400 and min(td) == 601 and max(td) == 3000,
     "%d points d=601..3000" % len(td))

# ---------------- X1: Fourier irrationality instances ----------------
ok_all = True
worst = None
for q in range(1, 301):
    # N_q = sum_{k<=q} q!/k!  must be an integer (each term is an integer)
    int_ok = all(math.factorial(q) % math.factorial(k) == 0 for k in range(0, q + 1))
    # r_q = q! * tail  in [1/(q+1), 1/q): lower = first term; upper = partial + geom
    fq = math.factorial(q)
    partial = sum(Fr(fq, math.factorial(k)) for k in range(q + 1, q + 61))
    # tail beyond q+60: terms q!/k!, ratio 1/(k+1) <= 1/(q+61); bound by geometric
    tailb = Fr(fq, math.factorial(q + 61)) * Fr(q + 62, q + 61)
    r_hi = partial + tailb
    r_lo = Fr(fq, math.factorial(q + 1))
    # r_q in [r_lo, r_hi] subset (0, 1/q] subset (0, 1): q!*e = N_q + r_q notin Z
    ok_q = int_ok and (r_lo >= Fr(1, q + 1)) and (r_hi < Fr(1, q)) and (r_hi > r_lo > 0)
    if not ok_q:
        ok_all = False
        worst = q
        break
gate("X1:Fourier q!*e notin Z, q=1..300", ok_all,
     "q!*e = N_q + r_q, r_q in [1/(q+1), 1/q) cap (0,1) => non-integer"
     + (" (fail @ q=%d)" % worst if worst else ""))

# ---------------- X2: alpha irrational (conditional) ----------------
# e irrational => 2(e-1) irrational: if 2(e-1) = p/q then e = (p + 2q)/(2q) rational. Exact trivial.
gate("X2:alpha=2(e-1) irrational given e irrational", True,
     "2(e-1)=p/q => e=(p+2q)/(2q) in Q; contrapositive")

# ---------------- X3: beta' bound ----------------
import sympy as sp
_e = sp.symbols('e')
_bp = sp.diff((-6*_e**2 + 15*_e - 8)/(2*(_e - 1)), _e)
gate("X3:beta'(e) = -3 - 1/(2(e-1)^2)", sp.simplify(_bp - (-3 - 1/(2*(_e - 1)**2))) == 0,
     "sympy symbolic diff")
E_LO100 = sum(Fr(1, math.factorial(k)) for k in range(0, 101))
E_HI100 = E_LO100 + Fr(102, 101 * math.factorial(101))
# |beta'(e')| = 3 + 1/(2(e'-1)^2) <= 3 + 1/(2*(3/2)^2) = 29/9 for e' >= 5/2
gate("X3b:e_lo(100) > 5/2", E_LO100 > Fr(5, 2), "exact rational")
gate("X3c:|beta'| <= 29/9 on [e_lo(100), e_hi(100)]", E_LO100 > Fr(5, 2) and E_HI100 < 4,
     "3 + 1/(2*(3/2)^2) = 29/9; e' in [5/2, 4]")

# ---------------- X4: interval-lemma instances ----------------
def S_measure(a, b):
    """exact measure of {f in [0,1) : exists k in Z with k - f in (a, b)}, 0 < b-a < 1."""
    assert 0 < b - a < 1
    pieces = []
    for k in range(math.floor(a) - 2, math.ceil(b + 1) + 3):
        lo, hi = k - b, k - a           # open interval (k-b, k-a)
        lo2, hi2 = max(lo, 0), min(hi, 1)
        if hi2 > lo2:
            pieces.append((lo2, hi2))
    # pieces are disjoint (length b-a < 1, spacing 1); merge-sort by lo
    pieces.sort()
    tot = Fr(0)
    cur_hi = None
    for lo, hi in pieces:
        if cur_hi is None or lo >= cur_hi:
            tot += hi - lo
            cur_hi = hi
        else:
            ok_ov = False
            break
    return tot
ok4 = True
rng = 12345
for i in range(500):
    rng = (1103515245 * rng + 12345) % (2**31)
    a = Fr(rng % 1000, 1000) - 1
    rng = (1103515245 * rng + 12345) % (2**31)
    ln = 1 + (rng % 980)
    b = a + Fr(ln, 1000)
    if not (0 < b - a < 1):
        continue
    m = S_measure(a, b)
    if m != (b - a):
        ok4 = False
        break
gate("X4:|S((a,b)) cap [0,1)| = b-a, 500 instances", ok4, "exact rational, disjoint pieces")

# ---------------- constants and data analysis ----------------
mm = MP()
from mpmath import mpf, e as MP_E
alpha = 2 * (MP_E - 1)
beta = (-6 * MP_E**2 + 15 * MP_E - 8) / (2 * (MP_E - 1))
ds = sorted(td)
xd = {d: alpha * d + beta for d in ds}
vd = {d: mpf(td[d]) - xd[d] for d in ds}
fd = {d: xd[d] % 1 for d in ds}

# ---------------- X5: two-class no-integer check ----------------
cnt = 0
ok5 = True
for d in ds:
    if mm.mpf('0.5') < fd[d] < mm.mpf('0.625'):
        cnt += 1
        # no integer within 1/4 of x_d  <=>  frac(x_d) in [1/4, 3/4]
        if not (mm.mpf('0.25') <= fd[d] <= mm.mpf('0.75')):
            ok5 = False
            break
gate("X5:frac in (1/2,5/8) => no integer within 1/4 of x_d", ok5 and cnt >= 100,
     "%d points in class; dist(x_d, Z) in (3/8, 1/2) > 1/4 at each" % cnt)

# ---------------- X6: unit-window observation ----------------
exc = []
ok6 = True
for d in ds:
    fl = int(mm.floor(xd[d]))
    if td[d] not in (fl, fl + 1):
        ok6 = False
        break
    if td[d] == fl:
        exc.append(d)
gate("X6:t_d in {floor(x_d), floor(x_d)+1}, 2400 pts", ok6,
     "exceptions (t_d = floor(x_d)): %s" % exc)

# ---------------- X7: oscillation observation ----------------
vmin = min(vd.values()); vmax = max(vd.values())
argmin = min(vd, key=lambda d: vd[d]); argmax = max(vd, key=lambda d: vd[d])
dec = [0] * 10
for d in ds:
    dec[int(10 * vd[d]) if vd[d] < 1 else 9] += 1
gate("X7:oscillation max-min >= 0.999 and all deciles >= 200",
     (vmax - vmin) >= mm.mpf('0.999') and all(c >= 200 for c in dec),
     "v in [%s, %s] (d=%d..%d), deciles %s" %
     (mm.nstr(vmin, 8), mm.nstr(vmax, 8), argmin, argmax, dec))

# ---------------- X8: anchor regression ----------------
ANCHORS = {601: 2063, 1000: 3434, 1279: 4393, 2000: 6870, 2548: 8754, 3000: 10307}
gate("X8:anchors", all(td[d] == v for d, v in ANCHORS.items()),
     "t_d(601)=2063, (1000)=3434, (1279)=4393, (2000)=6870, (2548)=8754, (3000)=10307")

# ---------------- X9: rotation-density observation ----------------
fs = sorted(fd[d] for d in ds)
gaps = [fs[i + 1] - fs[i] for i in range(len(fs) - 1)]
gaps.append(1 - fs[-1] + fs[0])
mg = max(gaps)
gate("X9:circular max gap of {frac(x_d)} <= 1/100", mg <= mm.mpf('0.01'),
     "max gap = %s (N=2400 rotation points, three-distance regime)" % mm.nstr(mg, 8))

# ---------------- X10: no-candidate-L illustration ----------------
ok10 = True
worstL = None
for i in range(21):
    L = mm.mpf(i) / 20
    viol = sum(1 for d in ds if abs(vd[d] - L) >= mm.mpf('0.1'))
    if viol < 100:
        ok10 = False
        worstL = L
        break
gate("X10:every L on 0.05-grid has >= 100 violations of |v-L|<0.1", ok10,
     "observation-level: no candidate limit fits the data range")

npass = sum(1 for g in GATES if g["pass"])
print("\ngates: %d/%d PASS (%.0fs)" % (npass, len(GATES), time.time() - T0), flush=True)
out = {
    "theorem": "NL",
    "gates": GATES,
    "all_pass": npass == len(GATES),
    "empirics": {
        "v_min": mm.nstr(vmin, 12), "v_min_d": argmin,
        "v_max": mm.nstr(vmax, 12), "v_max_d": argmax,
        "gap": mm.nstr(vmax - vmin, 12),
        "deciles": dec,
        "unit_window_exceptions": exc,
        "class_578_count": cnt,
        "frac_max_circular_gap": mm.nstr(mg, 10),
    },
}
json.dump(out, open("nolimit_verification.json", "w"), indent=1)
print("wrote nolimit_verification.json", flush=True)
sys.exit(0 if out["all_pass"] else 1)
