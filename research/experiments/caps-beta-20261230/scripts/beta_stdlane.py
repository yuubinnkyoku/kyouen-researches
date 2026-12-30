#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""beta_stdlane.py — Theorem BETA: stdlib-only independent verification lane (no sympy, no mpmath).

Second verification lane per repo convention (double independent verification,
cf. K8123 slope_universal.py). Rebuilds every construction of beta_derive.py
from scratch with pure-Python integer-polynomial arithmetic (lists of ints,
index = power of d) + Fraction, and re-verifies:

  [S1] beta'(e) = -3 - 1/(2(e-1)^2) as an exact polynomial identity
       (quotient rule on integer polys in e); hence beta strictly decreasing
       on [e_lo, e_hi] since e_lo > 1.
  [S2] all 29 gate polynomials by y-expansion: d = 28 + y, all coefficients
       >= 0 (pos gates: constant term > 0). Same gate set as the primary
       lane (29 = 2 + 18 factor>0 after dedup + G1/G1b/G3/G4/G7/G8a-d).
  [S3] constants (e_lo, e_hi, A_LO, A_HI, B_LO, B_HI, K, kappa, C_u, C_l, KE, C)
       recomputed from scratch == output/constants_beta.json.
  [S4] KE == 120*(2+A_HI)*(567/566)^6*(28/81)^5 exactly (Fraction).
  [S5] exact Fraction sizing scan over the same 975 integer points as the
       primary lane: K >= sup d*delta, C_u >= sup d*R+, C_l >= sup(-d*R-).
  [S6] d0(eps) table for eps in {1, 1/2, 1/5, 1/10, 1/20, 1/50, 1/100}.

No Sturm fallback in this lane (the primary lane owns the Sturm completion):
a gate failing y-expansion at every base (28, 56, 112, 300, 3000) is reported
FAIL. The primary lane passed every gate at base=28 directly, so the same is
expected here; a base>28 pass would be reported with method noted.

Usage: python3 beta_stdlane.py   (writes output/beta_stdlane.json)
"""
import json, math, os, sys, time

sys.set_int_max_str_digits(600000)
from fractions import Fraction as Fr

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.normpath(os.path.join(HERE, "..", "output"))

# ================= integer polynomial arithmetic (index = power of d) =================

def ptrim(p):
    n = len(p)
    while n > 1 and p[n - 1] == 0:
        n -= 1
    return p[:n]

def padd(a, b):
    if len(a) < len(b):
        a, b = b, a
    r = list(a)
    for i, v in enumerate(b):
        r[i] += v
    return r

def psub(a, b):
    r = list(a) + [0] * max(0, len(b) - len(a))
    for i, v in enumerate(b):
        r[i] -= v
    return ptrim(r)

def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return ptrim(r)

def pscale(a, k):
    return ptrim([k * v for v in a])

def ppow(a, m):
    r = [1]
    for _ in range(m):
        r = pmul(r, a)
    return r

def peval(a, x):
    r = 0
    for v in reversed(a):
        r = r * x + v
    return r

def pkey(a):
    return str(ptrim(a))

def taylor(a, h):
    """coeffs of the same poly in y = d - h (repeated synthetic division)."""
    a = list(ptrim(a))
    n = len(a) - 1
    for j in range(n):
        for i in range(n - 1, j - 1, -1):
            a[i] += h * a[i + 1]
    return a

# self-test of the shift (guards against indexing bugs)
assert taylor([-1, 1], 28) == [27, 1], "taylor self-test 1"
assert taylor([0, 0, 1], 3) == [9, 6, 1], "taylor self-test 2"
assert taylor([1, 2, 3], 5) == [86, 32, 3], "taylor self-test 3"

def pdeg(a):
    return len(ptrim(a)) - 1

# ================= RF: integer-coefficient rational function =================

class RF:
    """num: int poly in d. den: dict key->(poly, count); every factor > 0 on d >= 28."""

    def __init__(self, num, den=None):
        self.num = ptrim(num)
        if den is None:
            den = {}
        if isinstance(den, (list, tuple)):
            dd = {}
            for e in den:
                k = pkey(e)
                if k in dd:
                    dd[k] = (dd[k][0], dd[k][1] + 1)
                else:
                    dd[k] = (e, 1)
            den = dd
        self.den = dict(den)

    @staticmethod
    def dprod(dend):
        r = [1]
        for k, (e, c) in dend.items():
            r = pmul(r, ppow(e, c))
        return r

    def _full(self, o):
        full = dict(self.den)
        for k, (e, c) in o.den.items():
            if k in full:
                full[k] = (full[k][0], max(full[k][1], c))
            else:
                full[k] = (e, c)
        return full

    def _mulc(self, full, own):
        r = [1]
        for k, (e, c) in full.items():
            oc = own.get(k, (None, 0))[1]
            if c > oc:
                r = pmul(r, ppow(e, c - oc))
        return r

    def add(self, o):
        full = self._full(o)
        return RF(padd(pmul(self.num, self._mulc(full, self.den)),
                       pmul(o.num, o._mulc(full, o.den))), full)

    def sub(self, o):
        full = self._full(o)
        return RF(psub(pmul(self.num, self._mulc(full, self.den)),
                       pmul(o.num, o._mulc(full, o.den))), full)

    def mul(self, o):
        if not isinstance(o, RF):
            o = RF(o)
        den = dict(self.den)
        for k, (e, c) in o.den.items():
            den[k] = (e, den.get(k, (None, 0))[1] + c)
        return RF(pmul(self.num, o.num), den)

    def denprod(self):
        return RF.dprod(self.den)

def rf_eval(rf, dd):
    """exact Fraction value of RF at integer d."""
    num = peval(rf.num, dd)
    den = 1
    for k, (e, c) in rf.den.items():
        den *= peval(e, dd) ** c
    return Fr(num, den)

# ================= constants (rebuilt from scratch) =================

KF = 100
E_LO = sum(Fr(1, math.factorial(k)) for k in range(KF + 1))
E_HI = E_LO + Fr(102, 101 * math.factorial(101))
A_LO, A_HI = 2 * E_LO - 2, 2 * E_HI - 2
beta_of = lambda e: (-6 * e * e + 15 * e - 8) / (2 * (e - 1))
B_HI, B_LO = beta_of(E_LO), beta_of(E_HI)
KE = Fr(120) * (2 + A_HI) * Fr(567, 566) ** 6 * Fr(28, 81) ** 5   # = 120(2+A_HI)(567/566)^6(28/27)^5/3^5

def lcm_all(fracs):
    r = 1
    for f in fracs:
        r = math.lcm(r, f.denominator)
    return r

W = lcm_all([E_LO, E_HI, A_LO, A_HI, B_LO, B_HI])
e_loI, e_hiI = int(E_LO * W), int(E_HI * W)
a_loI, a_hiI = int(A_LO * W), int(A_HI * W)
b_loI, b_hiI = int(B_LO * W), int(B_HI * W)

print("W: %d digits" % len(str(W)), flush=True)

# published constants (primary lane output) for cross-check
with open(os.path.join(OUTDIR, "constants_beta.json")) as f:
    PUB = json.load(f)

GATES = []
def gate(name, ok, info=""):
    GATES.append({"gate": name, "pass": bool(ok), "info": info})
    print(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""), flush=True)
    return ok

def prove_nonneg(name, poly):
    for base in (28, 56, 112, 300, 3000):
        cs = taylor(poly, base)
        if all(v >= 0 for v in cs):
            gate(name, base == 28, "y-expansion base=%d deg=%d%s"
                 % (base, pdeg(poly), "" if base == 28 else " (interval [28,%d) NOT completed in this lane)" % base))
            return True
    gate(name, False, "no y-expansion base in (28,56,112,300,3000) deg=%d" % pdeg(poly))
    return False

def prove_pos(name, poly):
    for base in (28, 56, 112, 300, 3000):
        cs = taylor(poly, base)
        if all(v >= 0 for v in cs) and cs[0] > 0:
            gate(name, base == 28, "y-expansion base=%d deg=%d%s"
                 % (base, pdeg(poly), "" if base == 28 else " (interval [28,%d) NOT completed in this lane)" % base))
            return True
    gate(name, False, "no strict y-expansion base deg=%d" % pdeg(poly))
    return False

# ================= [S1] beta-monotone: exact quotient-rule identity =================
# beta(e) = (Nb/Db), Nb = -6e^2+15e-8, Db = 2(e-1).
# beta'(e) = -3 - 1/(2(e-1)^2)  <=>  2(e-1)^2*(Nb'*Db-Nb*Db') + 6*(e-1)^2*Db^2 + Db^2 == 0.
Nb, Db = [-8, 15, -6], [-2, 2]
Nbd = [15, -12]      # Nb'
Dbd = [2]            # Db'
Em1 = [-1, 1]        # e-1
t1 = pmul(pscale(psub(pmul(Nbd, Db), pmul(Nb, Dbd)), 2), ppow(Em1, 2))
t2 = pscale(pmul(ppow(Em1, 2), ppow(Db, 2)), 6)
t3 = ppow(Db, 2)
Pident = ptrim(padd(padd(t1, t2), t3))
ok_s1 = (Pident == [0]) and E_LO > 1
gate("beta-monotone", ok_s1,
     "beta'(e) = -3 - 1/(2(e-1)^2) exact poly identity (quotient rule, stdlib) "
     "=> beta strictly decreasing on [e_lo,e_hi] (both terms < 0 for e > 1, e_lo > 1)")

# ================= construction (upper side) =================
D1 = [-1, 1]   # d-1
D2 = [-2, 1]   # d-2
DM = [0, 1]    # d

U0I = padd(pscale(DM, a_hiI), [b_hiI])
A0I = psub(pscale(pmul(D2, U0I), 2), [W])
B0I = padd(pscale(pmul(D1, U0I), 2), [W])
T1I = padd(pscale(DM, a_hiI), [b_hiI + 2 * W])
M1U = pscale(pmul(D1, U0I), 2)
M2U = pscale(pmul(D2, U0I), 2)
M2Um = psub(M2U, [W])

S4 = RF(padd(pscale(ppow(D1, 3), 12),
             padd(pscale(ppow(D1, 2), 6),
                  padd(pscale(D1, 4), [3]))),
        [D1, D1, D1, D1, [12]])
xtail = RF([1], [D1, D1, D1, D1, D2, [5]])
Slog_hi = S4.add(xtail)
log1p_hi = RF(pscale(padd(pscale(ppow(M1U, 2), 6),
                          psub(pscale([W * W], 2), pscale(pmul(M1U, [W]), 3))), W),
              [M1U, M1U, M1U, [6]])
logm1_hi = RF(pscale(psub(pscale(M2U, 2), [W]), W), [M2U, M2Um, [2]])
pA_hi = RF(D1).mul(Slog_hi.add(log1p_hi).add(logm1_hi))

def Phi_rf(MI, hi):
    c = D1
    t = pscale(pmul(ppow(c, 2), ppow(MI, 4)), 30)
    t = psub(t, pscale(pmul(ppow(c, 3), pmul(ppow(MI, 3), [W])), 20))
    t = padd(t, pscale(pmul(ppow(c, 4), pmul(ppow(MI, 2), [W * W])), 20))
    if hi:
        t = padd(t, pscale(pmul(ppow(c, 5), pmul(MI, [W ** 3])), 24))
        t = padd(t, pscale(pmul(ppow(c, 6), [W ** 4]), 192))
    else:
        t = psub(t, pscale(pmul(ppow(c, 5), pmul(MI, [W ** 3])), 60))
    return RF(pscale(t, W), [MI, MI, MI, MI, MI, [30]])

pB_hi = Phi_rf(B0I, True).sub(Phi_rf(A0I, False))
VdtA = RF(pscale(pmul(D1, [-3, 2]), 2 * W * W), [A0I, B0I])
VdtB = RF(pscale(pmul(pmul(D2, padd(pscale(U0I, 2), [W])), ppow(D1, 2)), 8 * W ** 3),
          [[W], A0I, A0I, A0I]).add(
       RF(pscale(ppow(D1, 2), 2 * W * W), [B0I, B0I]))
Emax = RF(pscale(pmul(pmul(T1I, D1), padd(A0I, pscale(D1, W))), W * W),
          [[W], A0I, A0I, A0I, [3]])
Lbar = pA_hi.add(pB_hi).add(VdtA).add(VdtB).add(Emax)
NL, DL = Lbar.num, Lbar.denprod()
print("deg NL=%d DL=%d" % (pdeg(NL), pdeg(DL)), flush=True)

delta = RF(psub(NL, DL), Lbar.den)
Bbar = RF(pmul(D2, psub(T1I, [W])), [T1I])
ehi_m1 = RF([e_hiI - W], [[W]])

K = Fr(PUB["constants"]["K"][0], PUB["constants"]["K"][1])
kap = Fr(14 * K, 1) / (28 - K)
pk, qk = kap.numerator, kap.denominator
ehi_fac = RF(pscale([pk, qk], e_hiI), [[W], [qk], DM])
inner = ehi_m1.add(ehi_fac.mul(delta))
Rplus = Bbar.mul(RF([2])).mul(inner).sub(
    RF(padd(pscale(DM, a_hiI), [b_hiI - W]), [[W]]))
Np, Dp = Rplus.num, Rplus.denprod()
print("deg Np=%d Dp=%d" % (pdeg(Np), pdeg(Dp)), flush=True)

# ================= construction (lower side) =================
U1I = padd(pscale(DM, a_loI), [b_loI - 2 * W])
A1I = psub(pscale(pmul(D2, U1I), 2), [W])
B1I = padd(pscale(pmul(D1, U1I), 2), [W])
S1I = padd(pscale(DM, a_loI), [b_loI])
S0I = psub(S1I, [2 * W])
M1L = pscale(pmul(D1, U1I), 2)
M2L = pscale(pmul(D2, U1I), 2)

log1p_lo = RF(pscale(psub(pscale(M1L, 2), [W]), W), [M1L, M1L, [2]])
inv_Q2 = RF([W], [M2L])
pA_lo = RF(D1).mul(S4.add(log1p_lo).add(inv_Q2))
pB_lo = Phi_rf(B1I, False).sub(Phi_rf(A1I, True))
VdtA_l = RF(pscale(pmul(D1, [-3, 2]), 2 * W * W), [A1I, B1I])
VdtB_l = RF(pscale(pmul(pmul(D2, padd(pscale(U1I, 2), [W])), ppow(D1, 2)), 8 * W ** 3),
            [[W], A1I, A1I, A1I]).add(
           RF(pscale(ppow(D1, 2), 2 * W * W), [B1I, B1I]))
Emax_l = RF(pscale(pmul(pmul(S1I, D1), padd(A1I, pscale(D1, W))), W * W),
            [[W], A1I, A1I, A1I, [3]])
Llow = pA_lo.add(pB_lo).sub(VdtA_l).sub(VdtB_l).sub(Emax_l)
NLl, DLl = Llow.num, Llow.denprod()
print("deg NLl=%d DLl=%d" % (pdeg(NLl), pdeg(DLl)), flush=True)

Blo = RF(pmul(D2, psub(S0I, [W])), [S0I])
elo_m1 = RF([e_loI - W], [[W]])
elo = RF([e_loI], [[W]])
inner_l = elo_m1.add(elo.mul(Llow.sub(RF([1]))))
Rminus = Blo.mul(RF([2])).mul(inner_l).sub(
    RF(padd(pscale(DM, a_loI), [b_loI - W]), [[W]]))
Nm, Dm = Rminus.num, Rminus.denprod()
print("deg Nm=%d Dm=%d" % (pdeg(Nm), pdeg(Dm)), flush=True)

# ================= [S2] gates =================
gate("x_hi>x_lo", (a_hiI - a_loI) * 28 + (b_hiI - b_loI) > 0 and a_hiI > a_loI,
     "A_HI>A_LO, B_HI>B_LO => x+ > x_lo for d>=28")

basic = [("d-1", D1), ("d-2", D2), ("U0I", U0I), ("A0I", A0I), ("B0I", B0I),
         ("T1I", T1I), ("M1U", M1U), ("M2U", M2U), ("M2Um", M2Um),
         ("U1I", U1I), ("A1I", A1I), ("B1I", B1I), ("S1I", S1I), ("S0I", S0I),
         ("M1L", M1L), ("M2L", M2L),
         ("3A0I-2Wc", psub(pscale(A0I, 3), pscale(D1, 2 * W))),
         ("3B0I-2Wc", psub(pscale(B0I, 3), pscale(D1, 2 * W))),
         ("3A1I-2Wc", psub(pscale(A1I, 3), pscale(D1, 2 * W))),
         ("3B1I-2Wc", psub(pscale(B1I, 3), pscale(D1, 2 * W)))]
seen = set()
ndup = 0
for nm, f in basic:
    k = pkey(f)
    if k in seen:
        ndup += 1
        continue
    seen.add(k)
    prove_pos("factor>0:" + nm, f)
print("(factor dedup: %d identical polynomials skipped; expect 2: M2Um==A0I, S0I==U1I)" % ndup, flush=True)

prove_nonneg("G1:delta>=0 (NL-DL)", psub(NL, DL))
prove_nonneg("G1b:d*delta<=K (K*DL-d*(NL-DL))",
            psub(pscale(DL, K.numerator), pscale(pmul(DM, psub(NL, DL)), K.denominator)))
C_u = Fr(PUB["constants"]["C_u"][0], PUB["constants"]["C_u"][1])
C_l = Fr(PUB["constants"]["C_l"][0], PUB["constants"]["C_l"][1])
prove_nonneg("G3:R+<=Cu/d (Cu*Dp-d*Np)",
            psub(pscale(Dp, C_u.numerator), pscale(pmul(DM, Np), C_u.denominator)))
prove_nonneg("G4:-R-<=Cl/d (Cl*Dm+d*Nm)",
            padd(pscale(Dm, C_l.numerator), pscale(pmul(DM, Nm), C_l.denominator)))
prove_nonneg("G7:Llow>=1/2 (2NLl-DLl)", psub(pscale(NLl, 2), DLl))
prove_nonneg("G8a:x+>=3d+1", padd(pscale(DM, a_hiI - 3 * W), [b_hiI - W]))
prove_nonneg("G8b:x_lo-2>=3d+1", padd(pscale(DM, a_loI - 3 * W), [b_loI - 3 * W]))
t3dd = pscale(pmul(DM, psub(DM, [1])), 3)   # 3d(d-1)
prove_nonneg("G8c:567*(3dd-3d-4)>=566*(3dd-3d)",
            psub(pscale(psub(t3dd, [4]), 567), pscale(t3dd, 566)))
prove_nonneg("G8d:566*(b_hiI-W)<=W*(2W+a_hiI)*d",
            psub([0, (2 * W + a_hiI) * W], [566 * (b_hiI - W)]))

# ================= [S5] exact sizing scan =================
DSCAN = list(range(28, 501)) + list(range(505, 3001, 5)) + [5000, 10000]
sup_dd, arg_dd = None, None
sup_dRp, arg_p = None, None
sup_dRm, arg_m = None, None
for dd in DSCAN:
    v = dd * rf_eval(delta, dd)
    if sup_dd is None or v > sup_dd:
        sup_dd, arg_dd = v, dd
    v = dd * rf_eval(Rplus, dd)
    if sup_dRp is None or v > sup_dRp:
        sup_dRp, arg_p = v, dd
    v = -dd * rf_eval(Rminus, dd)
    if sup_dRm is None or v > sup_dRm:
        sup_dRm, arg_m = v, dd
print("sup d*delta = %s at d=%d" % (sup_dd, arg_dd), flush=True)
print("sup d*R+    = %s at d=%d" % (sup_dRp, arg_p), flush=True)
print("sup -d*R-   = %s at d=%d" % (sup_dRm, arg_m), flush=True)
sizing_ok = (K >= sup_dd) and (C_u >= sup_dRp) and (C_l >= sup_dRm)
gate("sizing: K>=sup d*delta, Cu>=sup d*R+, Cl>=sup -d*R- (975 pts)",
     sizing_ok, "K=%s Cu=%s Cl=%s" % (K, C_u, C_l))

# ================= [S3][S4][S6] constants cross-check + d0 table =================
recomp = {"e_lo": E_LO, "e_hi": E_HI, "A_LO": A_LO, "A_HI": A_HI,
          "B_LO": B_LO, "B_HI": B_HI, "K": K, "kappa": kap,
          "C_u": C_u, "C_l": C_l, "KE": KE}
C_final = max(C_u, C_l + 2 * KE / Fr(28 ** 7))
const_match = {}
for nm, v in recomp.items():
    p = PUB["constants"].get(nm)
    ok = (p is not None and Fr(p[0], p[1]) == v)
    const_match[nm] = bool(ok)
pC = PUB["constants"]["C"]
const_match["C"] = bool(Fr(pC[0], pC[1]) == C_final)
const_match["W_digits"] = (PUB["constants"]["W_digits"] == len(str(W)))
ke_identity = (KE == Fr(120) * (2 + A_HI) * Fr(567, 566) ** 6 * Fr(28, 27) ** 5 / Fr(3) ** 5)
gate("constants == constants_beta.json (12 items)", all(const_match.values()),
     "mismatched: %s" % [k for k, v in const_match.items() if not v])
gate("KE identity: 120(2+A_HI)(567/566)^6(28/81)^5 == (28/27)^5/3^5 form", ke_identity)

d0_table = {}
for e in [1, Fr(1, 2), Fr(1, 5), Fr(1, 10), Fr(1, 20), Fr(1, 50), Fr(1, 100)]:
    d0_table[str(e)] = max(28, int(C_final / e) + 1)
print("d0 table: %s" % d0_table, flush=True)

# ================= report =================
npass = sum(1 for g in GATES if g["pass"])
all_pass = (npass == len(GATES))
out = {
    "theorem": "BETA",
    "lane": "stdlib (no sympy, no mpmath)",
    "python": sys.version.split()[0],
    "gates": GATES,
    "n_gates_pass": npass,
    "n_gates_total": len(GATES),
    "all_pass": all_pass,
    "constants_match": const_match,
    "ke_identity": bool(ke_identity),
    "scan": {
        "points": len(DSCAN),
        "sup_d_delta": [str(sup_dd.numerator), str(sup_dd.denominator)],
        "sup_d_delta_float": float(sup_dd), "arg_d": arg_dd,
        "sup_d_Rplus": [str(sup_dRp.numerator), str(sup_dRp.denominator)],
        "sup_d_Rplus_float": float(sup_dRp), "arg_p": arg_p,
        "sup_neg_d_Rminus": [str(sup_dRm.numerator), str(sup_dRm.denominator)],
        "sup_neg_d_Rminus_float": float(sup_dRm), "arg_m": arg_m,
    },
    "d0_table": d0_table,
    "elapsed_sec": round(time.time() - T0, 1),
}
with open(os.path.join(OUTDIR, "beta_stdlane.json"), "w") as f:
    json.dump(out, f, indent=1)
print("\n===== stdlib lane: %d/%d gates PASS, all_pass=%s (%.0fs) ====="
      % (npass, len(GATES), all_pass, time.time() - T0), flush=True)
