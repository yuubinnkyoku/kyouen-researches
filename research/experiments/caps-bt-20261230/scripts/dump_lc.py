#!/usr/bin/env python3
# dump_lc.py — emit the L-series constants Lc[0..11] and the model-coefficient
# closed forms (al..om) as machine-readable JSON.
#
# Re-executes scripts/derive_order12.py (base chain, WITHOUT --lcheck) in
# process, so the piece construction, gc cascade, mu/nu/om rebuild and ALL its
# embedded assertions (gc[0..8] regression, B12 = -1, published-value gates,
# num == published 23-int list, den == K*(e-1)^21) run unchanged as gates.
# On top of that this script adds:
#   output/lc_constants.json     Lc[0..11], 60 significant digits each
#   output/coeff_constants.json  al..om: 110-digit values + exact closed forms
#                                as integer coefficient lists (num/den in e,
#                                leading coeff first, den leading coeff > 0)
#
# Extra gates (fail-closed, all NEW here):
#   Lc[1] == (al+1)/(2al), Lc[2] == (5al^2-3ta+2)/(6al^2),
#   Lc[3] == (17al^3-6al*ga+6ta^2-8ta+3)/(12al^3)
#     (README L-expansion closed forms lam/mu/nu; numeric at 115 digits, 1e-80)
#   Lc[6..9] vs published partials 8.427914 / 15.1007478 / 27.3811454 /
#     50.1289446 (README results 7..10 mismatch constants)
#   Lc[10], Lc[11] vs published 60/40-digit values
#   closed-form coefficient lists re-evaluated at 130 digits reproduce the
#     110-digit values (independent encoding cross-check, 1e-95)
#
# Usage: python dump_lc.py   (run from scripts/; needs sympy; ~12 min)
import sys, os, json, time
import sympy as sp

T0 = time.time()
def log(msg): print(msg, flush=True)

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(HERE, "scripts", "derive_order12.py")

# ---- re-execute the order-12 base chain (all its gates run) ----
_argv_saved = sys.argv
sys.argv = [SRC]                      # no --lcheck
_g = {"__name__": "__derive_order12__", "__file__": SRC}
exec(compile(open(SRC).read(), SRC, "exec"), _g)
sys.argv = _argv_saved
log(f"[dump_lc] base chain re-executed, all embedded gates PASS "
    f"({time.time()-T0:.0f}s)")

Lc = _g["Lc"]
al, ta, ga = _g["al"], _g["ta"], _g["ga"]
AL, TA, GA, DE, EP = _g["AL"], _g["TA"], _g["GA"], _g["DE"], _g["EP"]
ZE, TH, KA, LM = _g["ZE"], _g["TH"], _g["KA"], _g["LM"]
MU, NU, OM = _g["MU"], _g["NU"], _g["OM"]
E = sp.E

# ---- Lc[1..3] closed-form gates (README lam/mu/nu of the L expansion) ----
PREC = 115
def hi(expr):
    return sp.Float(str(sp.N(expr, PREC)), PREC)
fsubs = {al: hi(AL), ta: hi(TA), ga: hi(GA), _g["de"]: hi(DE),
         _g["ep"]: hi(EP), _g["ze"]: hi(ZE), _g["th"]: hi(TH),
         _g["ka"]: hi(KA), _g["lm"]: hi(LM), _g["mu"]: hi(MU),
         _g["nu"]: hi(NU)}
CF = {1: (al + 1)/(2*al),
      2: (5*al**2 - 3*ta + 2)/(6*al**2),
      3: (17*al**3 - 6*al*ga + 6*ta**2 - 8*ta + 3)/(12*al**3)}
for k, cf in CF.items():
    diff = abs(sp.N((Lc[k] - cf).subs(fsubs), 60))
    assert diff < sp.Float("1e-80"), f"Lc[{k}] closed-form gate FAIL {diff}"
log("[dump_lc] Lc[1..3] == README L-expansion closed forms OK")

# ---- Lc values at 62 digits ----
LcN = [sp.N(sp.cancel(Lc[k]).subs(fsubs), 62) for k in range(0, 12)]
assert abs(LcN[0] - 1) < sp.Float("1e-60"), "Lc[0] != 1"

PUB_LC = [
    (6,  "8.427914", "1e-5"),
    (7,  "15.1007478", "1e-6"),
    (8,  "27.3811454", "1e-6"),
    (9,  "50.1289446", "1e-6"),
    (10, "92.5056248951313815217279537831508400728419644518254282747484",
         "1e-55"),
    (11, "171.8380837978622181473467636512333254805", "1e-35"),
]
for k, s, tol in PUB_LC:
    d = abs(LcN[k] - sp.Float(s, 60))
    assert d < sp.Float(tol), f"Lc[{k}] published gate FAIL {d}"
log("[dump_lc] Lc[6..11] published gates OK "
    "(8.427914 / 15.1007478 / 27.3811454 / 50.1289446 / Lc10 / Lc11)")

# ---- closed forms as integer coefficient lists ----
XPREC = 130
def cflist(expr):
    num, den = sp.fraction(sp.cancel(sp.together(expr)))
    np_ = sp.Poly(num, E); dp = sp.Poly(den, E)
    nc = [int(c) for c in np_.all_coeffs()]
    dc = [int(c) for c in dp.all_coeffs()]
    if dc[0] < 0:
        nc = [-c for c in nc]; dc = [-c for c in dc]
    assert len(nc) == np_.degree() + 1 and len(dc) == dp.degree() + 1
    return nc, dc

def pval(nc):
    ev = sp.Integer(0)
    for c in nc:                      # Horner, leading coeff first
        ev = ev*sp.N(E, XPREC) + sp.Float(c, XPREC)
    return ev

coeffs = {}
for name, expr in [("al", AL), ("ta", TA), ("ga", GA), ("de", DE),
                   ("ep", EP), ("ze", ZE), ("th", TH), ("ka", KA),
                   ("lm", LM), ("mu", MU), ("nu", NU), ("om", OM)]:
    nc, dc = cflist(expr)
    val = sp.N(expr, 110)
    ev = pval(nc) / pval(dc)
    assert abs(sp.N(ev, 112) - sp.N(val, 112)) < sp.Float("1e-95"), \
        f"{name} coeff-list cross-check FAIL"
    coeffs[name] = {"value": str(val), "num": nc, "den": dc}
log("[dump_lc] closed forms extracted + 130-digit cross-check OK (12 coeffs)")

# ---- write JSONs ----
lc_out = {
    "note": ("L-series coefficients Lc[k] = [x^k] of the order-12 EM piece sum "
             "(34 pieces, NEED=11), closed forms al..nu substituted; "
             "Lc[0]=1 exact, Lc[1..3] match README closed forms, "
             "Lc[6..11] match published mismatch constants; 60 sig digits"),
    "generated_by": "scripts/dump_lc.py",
    **{f"Lc{k}": str(sp.N(LcN[k], 60)) for k in range(0, 12)},
}
with open(os.path.join(HERE, "output", "lc_constants.json"), "w") as fh:
    json.dump(lc_out, fh, indent=1)
log("[dump_lc] output/lc_constants.json written")

coeff_out = {
    "note": ("T(d) model coefficients al..om as e-closed forms: value = "
             "110 sig digits, num/den = integer coefficient lists in e "
             "(leading first, den leading coeff > 0). om den = "
             "753404372582400*(e-1)^21 expanded"),
    "generated_by": "scripts/dump_lc.py",
    **coeffs,
}
with open(os.path.join(HERE, "output", "coeff_constants.json"), "w") as fh:
    json.dump(coeff_out, fh, indent=1)
log("[dump_lc] output/coeff_constants.json written")
log(f"[dump_lc] ALL OK ({time.time()-T0:.0f}s)")
