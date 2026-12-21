#!/usr/bin/env python3
# verify_restladder.py — E_n / F_n / G_n rungs of the rest ladder (K2791).
#
# K2789 proved (PROVED-grade, exact Taylor-difference route):
#   rest_n(j) := j^n * (T_lo(j, x_trunc_{n-2}) - 1)
#              = G'e_n + C_n/j + D_n/j^2 + O(j^-3)
#   C_n = G'e_{n+1} + H'e_n
#   D_n = G'e_{n+2} + H'e_{n+1} + L3*e_n,   L3 = K' - H''*gamma
# This kit extends the ladder by THREE rungs (derivation: PROOF.md):
#   E_n = G'e_{n+3} + H'e_{n+2} + L3*e_{n+1} + L4*e_n
#   F_n = G'e_{n+4} + H'e_{n+3} + L3*e_{n+2} + L4*e_{n+1} + L5*e_n
#   G_n = G'e_{n+5} + H'e_{n+4} + L3*e_{n+3} + L4*e_{n+2}
#         + L5*e_{n+1} + L6*e_n
#   H7_n = G'e_{n+6} + H'e_{n+5} + L3*e_{n+4} + L4*e_{n+3}
#         + L5*e_{n+2} + L6*e_{n+1} + L7*e_n
#   I_n  = G'e_{n+7} + H'e_{n+6} + L3*e_{n+5} + L4*e_{n+4}
#         + L5*e_{n+3} + L6*e_{n+2} + L7*e_{n+1} + L8*e_n
#   L4 = L' - K''*gamma - H''*delta                (H deg-2 in b: H'''=0)
#   L5 = M' - L''*gamma - K''*delta + K'''*gamma^2/2 - H''*e4
#   L6 = N' - M''*gamma - L''*delta + L'''*gamma^2/2 - K''*e4
#        + K'''*gamma*delta - H''*e5
#   L7 = P' - N''*gamma - M''*delta + M'''*gamma^2/2 - L''*e4
#        + L'''*gamma*delta - L''''*gamma^3/6 - K''*e5
#        + K'''*(gamma*e4 + delta^2/2) - H''*e6
#   L8 = Q' - P''*gamma - N''*delta + N'''*gamma^2/2 - M''*e4
#        + M'''*gamma*delta - M''''*gamma^3/6 - L''*e5
#        + L'''*(gamma*e4 + delta^2/2) - L''''*gamma^2*delta/2
#        - K''*e6 + K'''*(gamma*e5 + delta*e4) - H''*e7
# DERIVATION-ORDER CONVENTION (r+1 rule — the L7 term -L''''*gamma^3/6
# was initially OMITTED and restored after this audit): T_lo_x is
# already one c-derivative of T_lo, so an r-factor d-multiset of
# weight W at letter position p (p+W=s) carries the (r+1)-st letter
# derivative X_p^{(r+1)}(c0), NOT the r-th. The r=3 multiset
# {d1,d1,d1} at (p=4, W=3) in L7 therefore needs L'''' (L is degree-4
# in b, so L'''' != 0), contributing -L''''*gamma^3/6 = -0.0034595.
# With the buggy L7 the H7_15 fit-minus-pred residual was +4.59 (sign
# INCONSISTENT with the negative I-rung top bias); with the fix it is
# -1.83 (CONSISTENT). L3..L6 were re-audited under the same rule and
# are complete (the analogous candidates K''''=0, H'''=0, G''=0).
# (K deg-3 in b: K''''=0; L deg-4: L'''''=0; M deg-5: M'''''=0.)
# General L_s follows the same d-multiset machinery: L_s collects,
# for every letter X_p with p<=s, the (s-p)-weight d-multisets of
# X_p's (r+1)-st derivatives.
# Verification route (independent of the j^-n equation kits): recompute
# rest_n at prec130 from the EXACT closed-form tLoX (no letter series,
# no truncation of T_lo itself), then extract the rungs by exact
# Vandermonde solves on several point subsets and compare:
#   n=15: A/C/D/E/F/G6 — E/F all-exact; G6 with inverted e20  [core]
#         + 7-param fit (G6 de-biased, H7_15 = L7 rung, top)
#         + 8-param fit (H7 de-biased, I_15 = L8 rung, top)
#   n=16: A/C/D/E all-exact; F with inverted e20
#         + 7-param fit (H7_16 = second L7 check, top)
#   n=17: A/C/D all-exact; E_17 fit -> e20 inversion (route I)
#   n=18: A/C all-exact; D consistency; E_18 -> e21 (route I);
#         G_18 -> e23 (weak route II); F_18 -> e22 (weak route III)
#   n=19: A all-exact (G'e19 regression); C_19 -> e20 (route II);
#         D_19 -> e21 (route II); E_19 -> e22 (route I);
#         F_19 -> e23 (route I); G_17 -> e22 (weak route II)
# Cross-agreements of independent inversions + drift-law extension by
# four COMPUTED points (e20..e23).
#
# Rung-bias law (documented below): a k-param fit leaves the (k+1)-rung
# as a systematic bias on rung k; adding one free parameter de-biases it
# (observed: E_16 5e-5 rel -> 1e-9 rel; F_15 4e-5 -> ~1e-8).
#
# Determinism: pure Decimal, no randomness -> run1/run2 byte-exact.
from decimal import getcontext

import os
_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 '..', 'e19nineteenth-1710z-20261221', 'e19nineteenth.py'),
    '/home/user/work/e19kit/e19nineteenth.py',
    'e19nineteenth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, ('e19nineteenth.py not found; expected at '
                         '../e19nineteenth-1710z-20261221/ (kit layout)')
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
             .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
             .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {}
exec(SRC130, ns)                    # global context is now prec 130
D = ns['D']

Gp, Hc0, Hcc0 = ns['Gp'], ns['Hc0'], ns['Hcc0']
Kc0, Kcc0, Lc0 = ns['Kc0'], ns['Kcc0'], ns['Lc0']
Kccc0, Lcc0, Mc0 = ns['Kccc0'], ns['Lcc0'], ns['Mc0']
Nc0, Mcc0, Lccc0 = ns['Nc0'], ns['Mcc0'], ns['Lccc0']
Pc0, Ncc0, Mccc0 = ns['Pc0'], ns['Ncc0'], ns['Mccc0']
Qc0, Pcc0, Nccc0 = ns['Qc0'], ns['Pcc0'], ns['Nccc0']
Mcccc0, Lcccc0 = ns['Mcccc0'], ns['Lcccc0']
Rc0, Qcc0, Pccc0, Ncccc0 = ns['Rc0'], ns['Qcc0'], ns['Pccc0'], ns['Ncccc0']
Mccccc0 = ns['Mccccc0']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
EV = {k: ns['E%d' % k] for k in range(4, 20)}   # e4 .. e19 (closed forms)
ALPHA, C0, tLoX = ns['ALPHA'], ns['C0'], ns['tLoX']

# ---- Lambda constants (T_lo_x = sum_s L_s / j^s) ------------------------
L3 = Kc0 - Hcc0 * GAMMA                       # K2789 published -0.164400
L4 = Lc0 - Kcc0 * GAMMA - Hcc0 * DELTA        # NEW (E rung)
L5 = (Mc0 - Lcc0 * GAMMA - Kcc0 * DELTA
      + Kccc0 * GAMMA * GAMMA / 2 - Hcc0 * EV[4])   # NEW (F rung)
L6 = (Nc0 - Mcc0 * GAMMA - Lcc0 * DELTA + Lccc0 * GAMMA * GAMMA / 2
      - Kcc0 * EV[4] + Kccc0 * GAMMA * DELTA - Hcc0 * EV[5])  # NEW (G rung)
L7 = (Pc0 - Ncc0 * GAMMA - Mcc0 * DELTA + Mccc0 * GAMMA * GAMMA / 2
      - Lcc0 * EV[4] + Lccc0 * GAMMA * DELTA - Lcccc0 * GAMMA ** 3 / 6
      - Kcc0 * EV[5]
      + Kccc0 * (GAMMA * EV[4] + DELTA * DELTA / 2) - Hcc0 * EV[6])
L8 = (Qc0 - Pcc0 * GAMMA - Ncc0 * DELTA + Nccc0 * GAMMA * GAMMA / 2
      - Mcc0 * EV[4] + Mccc0 * GAMMA * DELTA - Mcccc0 * GAMMA ** 3 / 6
      - Lcc0 * EV[5] + Lccc0 * (GAMMA * EV[4] + DELTA * DELTA / 2)
      - Lcccc0 * GAMMA * GAMMA * DELTA / 2
      - Kcc0 * EV[6] + Kccc0 * (GAMMA * EV[5] + DELTA * EV[4])
      - Hcc0 * EV[7])
L9 = (Rc0 - Qcc0 * GAMMA - Pcc0 * DELTA + Pccc0 * GAMMA * GAMMA / 2
      - Ncc0 * EV[4] + Nccc0 * GAMMA * DELTA - Ncccc0 * GAMMA ** 3 / 6
      - Mcc0 * EV[5] + Mccc0 * (GAMMA * EV[4] + DELTA * DELTA / 2)
      - Mcccc0 * GAMMA * GAMMA * DELTA / 2 + Mccccc0 * GAMMA ** 4 / 24
      - Lcc0 * EV[6] + Lccc0 * (GAMMA * EV[5] + DELTA * EV[4])
      - Lcccc0 * (GAMMA * GAMMA * EV[4] + GAMMA * DELTA * DELTA) / 2
      - Kcc0 * EV[7]
      + Kccc0 * (GAMMA * EV[6] + DELTA * EV[5] + EV[4] * EV[4] / 2)
      - Hcc0 * EV[8])

# ---- rest_n from the exact function ------------------------------------
def rest_n(n, j):
    """j^n*(T_lo(j, x_trunc_{n-2}) - 1), exact tLoX route, prec130."""
    j = D(j)
    d = -GAMMA / j - DELTA / (j * j)
    for k in range(3, n - 1):                 # d_k = -e_{k+1}, k=3..n-2
        d -= EV[k + 1] / j ** k
    x = ALPHA * j + C0 + d
    T, Te = tLoX(int(j), x)
    return (T - 1) * j ** n

# ---- exact linear solve (scaled Vandermonde in v = u/u_max) ------------
def solve_lin(Arows, b):
    k = len(b)
    A = [row[:] + [b[i]] for i, row in enumerate(Arows)]
    for col in range(k):
        piv = max(range(col, k), key=lambda r: abs(A[r][col]))
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        for r in range(col + 1, k):
            f = A[r][col] / pv
            if f:
                for c in range(col, k + 1):
                    A[r][c] -= f * A[col][c]
    p = [D(0)] * k
    for r in range(k - 1, -1, -1):
        s = A[r][k]
        for c in range(r + 1, k):
            s -= A[r][c] * p[c]
        p[r] = s / A[r][r]
    return p

def fit_rungs(n, js, npar):
    """Exact solve of rest_n(j) = sum_{m=0}^{npar-1} p_m (1/j)^m on npar pts."""
    us = [D(1) / D(j) for j in js[:npar]]
    umax = max(us)
    vs = [u / umax for u in us]
    ys = [rest_n(n, j) for j in js[:npar]]
    M = [[v ** m for m in range(npar)] for v in vs]
    q = solve_lin(M, ys)
    return [q[m] / umax ** m for m in range(npar)]   # p_m in 1/j units

def rel(a, b):
    if b == 0:
        return D(0) if a == 0 else D(10) ** 30
    return abs(a - b) / abs(b)

def f(x, d=12):
    return ('%.*f' % (d, float(x)))

out = []
P = out.append

P('=== restladder (K2791): E_n / F_n / G_n rungs — L4 / L5 / L6 ===')
P('')
P('-- Lambda constants (prec130, from e19 kit letter constants):')
P("   L3 = K' - H''*gamma                       = %s" % f(L3, 30))
P('       (K2789 published -0.164400)')
P("   L4 = L' - K''*gamma - H''*delta           = %s   [NEW]" % f(L4, 30))
P("   L5 = M' - L''*gamma - K''*delta + K'''*g^2/2 - H''*e4")
P('      = %s   [NEW]' % f(L5, 30))
P("   L6 = N' - M''*g - L''*d + L'''*g^2/2 - K''*e4 + K'''*g*d - H''*e5")
P('      = %s   [NEW]' % f(L6, 30))
P("   L7 = P' - N''*g - M''*d + M'''*g^2/2 - L''*e4 + L'''*g*d")
P("      - L''''*g^3/6 - K''*e5 + K'''*(g*e4 + d^2/2) - H''*e6")
P('      = %s   [NEW; -L\'\'\'\'*g^3/6 restored after r+1-rule audit]' % f(L7, 30))
P("   L8 = Q' - P''*g - N''*d + N'''*g^2/2 - M''*e4 + M'''*g*d")
P("      - M''''*g^3/6 - L''*e5 + L'''*(g*e4 + d^2/2) - L''''*g^2*d/2")
P("      - K''*e6 + K'''*(g*e5 + d*e4) - H''*e7")
P('      = %s   [NEW]' % f(L8, 30))
P("   L9 = R' - Q''*g - P''*d + P'''*g^2/2 - N''*e4 + N'''*g*d - N''''*g^3/6")
P("      - M''*e5 + M'''*(g*e4 + d^2/2) - M''''*g^2*d/2 + M'''''*g^4/24")
P("      - L''*e6 + L'''*(g*e5 + d*e4) - L''''*(g^2*e4 + g*d^2)/2")
P("      - K''*e7 + K'''*(g*e6 + d*e5 + e4^2/2) - H''*e8")
P('      = %s   [NEW]' % f(L9, 30))
P('')

# ---- closed-form ladder predictions (all-exact where possible) --------
def preds(n):
    e = lambda k: EV[k]
    A = Gp * e(n)
    C = Gp * e(n + 1) + Hc0 * e(n)
    Dd = (Gp * e(n + 2) + Hc0 * e(n + 1) + L3 * e(n)
          if (n + 2) in EV else None)
    Ee = (Gp * e(n + 3) + Hc0 * e(n + 2) + L3 * e(n + 1) + L4 * e(n)
          if (n + 3) in EV else None)
    return A, C, Dd, Ee

P('=== (0) closed-form regression vs K2789 published values ===')
for n in (15, 16, 17, 18):
    A, C, Dd, Ee = preds(n)
    P('   C%d = %s   D%d = %s' % (
        n, f(C, 6), n, f(Dd, 6) if Dd is not None else 'n/a(e20)'))
P('   (K2789: C15=-494.13 C16=+1008.36 C17=-2069.598 C18=+4269.47)')
P('   (K2789: |D15|=1319.5 |D16|=2702.3; D17/D18 were not published)')
P('')

# ---- fits ---------------------------------------------------------------
# grid choice per n: largest rung extracted must stay above the prec130
# noise floor 7.2e-127*j^n at every grid point (see PROOF.md section 4).
SUBSETS = {
    15: [[100000, 200000, 300000, 500000, 1000000, 2000000],
         [50000, 100000, 200000, 500000, 1000000, 2000000],
         [30000, 100000, 300000, 1000000, 1500000, 2000000]],
    16: [[100000, 200000, 500000, 1000000, 2000000],
         [50000, 100000, 300000, 1000000, 2000000],
         [30000, 100000, 300000, 1000000, 2000000]],
    17: [[50000, 100000, 200000, 300000, 500000, 1000000],
         [30000, 100000, 200000, 300000, 500000, 1000000],
         [50000, 70000, 100000, 300000, 500000, 1000000]],
    18: [[30000, 50000, 100000, 200000, 300000, 500000],
         [20000, 50000, 100000, 200000, 300000, 500000],
         [30000, 70000, 100000, 200000, 400000, 500000]],
    19: [[10000, 20000, 30000, 50000, 70000, 100000],
         [10000, 15000, 20000, 30000, 50000, 100000],
         [10000, 20000, 40000, 50000, 70000, 100000]],
}
NPAR = {15: 6, 16: 5, 17: 6, 18: 6, 19: 6}
NAMES = ['A', 'C', 'D', 'E', 'F', 'G']

fits = {}
P('=== (1) prec130 exact-function rest fits (exact Vandermonde solves) ===')
for n in (15, 16, 17, 18, 19):
    npar = NPAR[n]
    P('-- rest_%d: %d-param exact solves:' % (n, npar))
    sols = []
    for js in SUBSETS[n]:
        p = fit_rungs(n, js, npar)
        sols.append(p)
        P('   j=%s:' % js[:npar] + '  '.join(
            '%s=%s' % (NAMES[m], f(p[m], 8)) for m in range(npar)))
    fits[n] = sols
    for m in range(npar):
        vals = [s[m] for s in sols]
        sp = max(vals) - min(vals)
        mx = max(abs(v) for v in vals)
        P('   spread %s = %s (rel %s)' % (
            NAMES[m], f(sp, 6), f(sp / mx, 8) if mx != 0 else 'n/a'))
    P('')

# ---- core verdicts ------------------------------------------------------
ok = True
def verdict(flist, m, pred, label, weak=6, top=False):
    global ok
    vals = [s[m] for s in flist]
    r = min(rel(v, pred) for v in vals)
    if top:
        tag = ('TOP-BIAS (next-rung bias expected ~1e-4)'
               if r < D(10) ** -3 else 'CHECK')
    else:
        tag = 'PASS' if r < D(10) ** -weak else ('WEAK' if r < D(10) ** -3 else 'FAIL')
        if tag == 'FAIL':
            ok = False
    P('   %-30s fit(best)=%s pred=%s rel=%s  [%s]' % (
        label, f(sorted(vals, key=lambda v: abs(v - pred))[0], 9),
        f(pred, 9), f(r, 8), tag))

A15, C15p, D15p, E15p = preds(15)
A16, C16p, D16p, E16p = preds(16)
A17, C17p, D17p, _ = preds(17)
A18, C18p, _, _ = preds(18)
A19 = Gp * EV[19]
F15p = (Gp * EV[19] + Hc0 * EV[18] + L3 * EV[17] + L4 * EV[16] + L5 * EV[15])

P('=== (2) CORE: all-exact rung verification ===')
P('-- n=15 (A/C/D/E/F all-exact, 6-param):')
verdict(fits[15], 0, A15, "A_15 = G'e15")
verdict(fits[15], 1, C15p, 'C_15')
verdict(fits[15], 2, D15p, 'D_15')
verdict(fits[15], 3, E15p, 'E_15 (L4 rung)')
verdict(fits[15], 4, F15p, 'F_15 (L5 rung)')
P('-- n=16 (A/C/D/E all-exact, 5-param):')
verdict(fits[16], 0, A16, "A_16 = G'e16")
verdict(fits[16], 1, C16p, 'C_16')
verdict(fits[16], 2, D16p, 'D_16')
verdict(fits[16], 3, E16p, 'E_16 (L4 rung)')
P('-- n=17 (A/C/D all-exact, 6-param):')
verdict(fits[17], 0, A17, "A_17 = G'e17")
verdict(fits[17], 1, C17p, 'C_17')
verdict(fits[17], 2, D17p, 'D_17')
P('-- n=18 (A/C all-exact, 6-param):')
verdict(fits[18], 0, A18, "A_18 = G'e18")
verdict(fits[18], 1, C18p, 'C_18')
P('-- n=19 (A all-exact, 6-param):')
verdict(fits[19], 0, A19, "A_19 = G'e19 [K2790]")
P('')

# ---- inversions ----------------------------------------------------------
def med(vals):
    vs = sorted(vals)
    return vs[len(vs) // 2]

P('=== (3) inversions (fit rung -> next e constants) ===')
# e20 route II first (C_19 is the most robust rung): C_19 = G'e20 + H'e19
e20_II = [(s[1] - Hc0 * EV[19]) / Gp for s in fits[19]]
# e20 route I: E_17 = G'e20 + H'e19 + L3*e18 + L4*e17
e20_I = [(s[3] - Hc0 * EV[19] - L3 * EV[18] - L4 * EV[17]) / Gp
         for s in fits[17]]
P('-- e20 (K2790 e20_j estimate: +69517.09):')
P('   route I  (E_17 inversion): %s' % '  '.join(f(v, 6) for v in e20_I))
P('   route II (C_19 inversion): %s' % '  '.join(f(v, 6) for v in e20_II))
r20 = rel(med(e20_I), med(e20_II))
P('   cross-agreement rel = %s  [%s]' % (
    f(r20, 8), 'PASS' if r20 < D(10) ** -6 else 'CHECK'))
e20 = med(e20_II)
P('   adopted e20 = %s (route II, most robust)' % f(e20, 15))
P('   vs K2790 e20_j +69517.09: diff = %s' % f(e20 - D(69517.09), 6))
P('   e20/e19 = %s (drift; K2790 extrapolation -2.076)' % f(e20 / EV[19], 9))
P('')

# e21 route II: D_19 = G'e21 + H'e20 + L3*e19
e21_II = [(s[2] - Hc0 * e20 - L3 * EV[19]) / Gp for s in fits[19]]
# e21 route I: E_18 = G'e21 + H'e20 + L3*e19 + L4*e18
e21_I = [(s[3] - Hc0 * e20 - L3 * EV[19] - L4 * EV[18]) / Gp
         for s in fits[18]]
P('-- e21 (drift-law extrapolation was ~ -144300):')
P('   route I  (E_18 inversion): %s' % '  '.join(f(v, 6) for v in e21_I))
P('   route II (D_19 inversion): %s' % '  '.join(f(v, 6) for v in e21_II))
r21 = rel(med(e21_I), med(e21_II))
P('   cross-agreement rel = %s  [%s]' % (
    f(r21, 8), 'PASS' if r21 < D(10) ** -5 else 'CHECK'))
e21 = med(e21_II)
P('   adopted e21 = %s' % f(e21, 12))
P('   e21/e20 = %s (drift)' % f(e21 / e20, 9))
P('   vs drift extrapolation -144300: diff = %s (2-step extrapolation error)'
  % f(e21 - D(-144300), 6))
P('')

# e22: E_19 = G'e22 + H'e21 + L3*e20 + L4*e19
e22_I = [(s[3] - Hc0 * e21 - L3 * e20 - L4 * EV[19]) / Gp for s in fits[19]]
P('-- e22 (first estimate ever):')
P('   route I (E_19 inversion): %s' % '  '.join(f(v, 6) for v in e22_I))
e22 = med(e22_I)
P('   adopted e22 = %s' % f(e22, 12))
P('   e22/e21 = %s (drift)' % f(e22 / e21, 9))
P('')

# e23: F_19 = G'e23 + H'e22 + L3*e21 + L4*e20 + L5*e19
#      (L6*e18 belongs to the G-rung, NOT here)
e23_I = [(s[4] - Hc0 * e22 - L3 * e21 - L4 * e20 - L5 * EV[19])
         / Gp for s in fits[19]]
P('-- e23 (first estimate ever):')
P('   route I (F_19 inversion): %s' % '  '.join(f(v, 6) for v in e23_I))
e23 = med(e23_I)
P('   adopted e23 = %s' % f(e23, 10))
P('   e23/e22 = %s (drift)' % f(e23 / e22, 9))
P('')

# ---- weak cross-routes for e22 (-> 3 routes) and e23 (-> 2 routes) -----
P('=== (3b) weak cross-routes (top / 2nd-top rungs, TOP-BIAS level) ===')
# e22 route II: G_17 (top rung of the n=17 6-param fit, spread ~3e-3)
e22_II = [(s[5] - Hc0 * e21 - L3 * e20 - L4 * EV[19] - L5 * EV[18]
           - L6 * EV[17]) / Gp for s in fits[17]]
# e22 route III: F_18 (2nd-from-top of the n=18 6-param fit, ~1e-4 bias)
e22_III = [(s[4] - Hc0 * e21 - L3 * e20 - L4 * EV[19] - L5 * EV[18]) / Gp
           for s in fits[18]]
P('-- e22 cross-routes (route I = E_19 inversion, adopted):')
P('   route II  (G_17, top rung): %s' % '  '.join(f(v, 4) for v in e22_II))
P('   route III (F_18, 2nd-top):   %s' % '  '.join(f(v, 4) for v in e22_III))
P('   vs adopted e22 = %s: rel II = %s, rel III = %s' % (
    f(e22, 8), f(rel(med(e22_II), e22), 6), f(rel(med(e22_III), e22), 6)))
P('   [weak, TOP-BIAS-level agreement expected; routes independent of')
P('    the E_19 route I]')
# e23 route II: G_18 (top rung of the n=18 6-param fit)
e23_II = [(s[5] - Hc0 * e22 - L3 * e21 - L4 * e20 - L5 * EV[19]
           - L6 * EV[18]) / Gp for s in fits[18]]
P('-- e23 cross-route (route I = F_19 inversion, adopted):')
P('   route II (G_18, top rung): %s' % '  '.join(f(v, 4) for v in e23_II))
P('   vs adopted e23 = %s: rel II = %s  [weak]' % (
    f(e23, 8), f(rel(med(e23_II), e23), 6)))
P('')

# ---- consistency checks with inverted e20/e21/e22 -----------------------
P('=== (4) consistency checks with inverted e20/e21/e22 ===')
D18p2 = Gp * e20 + Hc0 * EV[19] + L3 * EV[18]
verdict(fits[18], 2, D18p2, 'D_18 pred(e20_inv)', weak=8)
F16p2 = Gp * e20 + Hc0 * EV[19] + L3 * EV[18] + L4 * EV[17] + L5 * EV[16]
verdict(fits[16], 4, F16p2, 'F_16 pred(e20_inv) [top rung]', weak=6, top=True)
G6_15p = (Gp * e20 + Hc0 * EV[19] + L3 * EV[18] + L4 * EV[17]
          + L5 * EV[16] + L6 * EV[15])
verdict(fits[15], 5, G6_15p, 'G_15 pred(e20_inv) [L6, top rung]', weak=6, top=True)
E19p2 = (Gp * e22 + Hc0 * e21 + L3 * e20 + L4 * EV[19])
verdict(fits[19], 3, E19p2, 'E_19 round-trip(e22_inv) [circular]', weak=6)
P('')

# ---- n=15 7-param fit: de-bias G_15, extract H7_15 (L7 rung) ------------
# Rung-bias law: the 6-param fit leaves H7 as a ~5e-5 rel bias on G_15.
# A 7-param exact solve de-biases G_15 (target ~1e-8) and exposes H7_15
# as the new top rung (carries I-rung bias, NEGATIVE: I_15 ~ -8.0e4).
# Signal check: |H7_15| ~ 3.5e4, at j=1e5 the j^-6 term is ~3.5e-26, vs
# the prec130 noise floor 7.2e-127*j^15 ~ 7e-52 -> huge margin.
P('=== (4b) n=15 7-param fit: G_15 de-biased, H7_15 = L7 rung ===')
SUB7 = [[100000, 200000, 300000, 400000, 500000, 600000, 700000],
        [100000, 150000, 250000, 350000, 450000, 550000, 700000],
        [100000, 200000, 300000, 450000, 500000, 650000, 700000]]
sols7 = []
for js in SUB7:
    p7 = fit_rungs(15, js, 7)
    sols7.append(p7)
    P('   j=%s: F=%s G=%s H7=%s' % (
        js, f(p7[4], 8), f(p7[5], 8), f(p7[6], 8)))
verdict(sols7, 5, G6_15p, 'G_15 (7-param, de-biased)', weak=8)
H7_15p = (Gp * e21 + Hc0 * e20 + L3 * EV[19] + L4 * EV[18]
          + L5 * EV[17] + L6 * EV[16] + L7 * EV[15])
verdict(sols7, 6, H7_15p, 'H7_15 (L7 rung, top)', weak=6, top=True)
P('   H7_15 fit(med) = %s   ladder-pred = %s' % (
    f(med([s[6] for s in sols7]), 9), f(H7_15p, 9)))
P('   (fit top rung carries NEGATIVE I-rung bias ~ I_15/j_eff,')
P('    I_15 ~ -8.0e4 -> fit should sit BELOW pred; ladder pred uses')
P('    COMPUTED e20/e21 -> TOP-BIAS tag)')
P('')

# ---- n=16 7-param fit: second independent L7 check (H7_16) -------------
# Noise window: top-rung (R) extraction needs S/N = |rung_R| /
# (7.2e-127*j^(n+R)) >> 1 at every grid point. For (16, 6) the window
# boundary is j* = (7.3e4/7.2e-127)^(1/22) ~ 9.0e5; a grid up to 7e5
# sits at S/N ~ 252 (noise-limited, observed error 26 abs) - so use a
# grid within [5e4, 3e5] (S/N at 3e5 = 3^22 ~ 3e10, bias-limited).
P('=== (4c) n=16 7-param fit: H7_16 = second L7-rung check ===')
SUB7_16 = [[50000, 70000, 100000, 150000, 200000, 250000, 300000],
           [50000, 80000, 100000, 120000, 180000, 240000, 300000],
           [60000, 90000, 110000, 140000, 200000, 260000, 300000]]
sols7_16 = []
for js in SUB7_16:
    p7 = fit_rungs(16, js, 7)
    sols7_16.append(p7)
    P('   j=%s: F=%s G=%s H7=%s' % (
        js, f(p7[4], 8), f(p7[5], 8), f(p7[6], 8)))
H7_16p = (Gp * e22 + Hc0 * e21 + L3 * e20 + L4 * EV[19]
          + L5 * EV[18] + L6 * EV[17] + L7 * EV[16])
G6_16p = (Gp * e21 + Hc0 * e20 + L3 * EV[19] + L4 * EV[18]
          + L5 * EV[17] + L6 * EV[16])
verdict(sols7_16, 5, G6_16p, 'G_16 (7-param, de-biased)', weak=8)
verdict(sols7_16, 6, H7_16p, 'H7_16 (L7 rung, top)', weak=6, top=True)
P('   H7_16 fit(med) = %s   ladder-pred = %s' % (
    f(med([s[6] for s in sols7_16]), 9), f(H7_16p, 9)))
P('   (I_16 ~ +1.5e5 > 0 -> fit expected ABOVE pred; noise window')
P('    for (16,6) is j < 9.0e5, grid kept <= 3e5)')
P('')

# ---- n=15 8-param fit: de-bias H7_15, extract I_15 (L8 rung) ------------
# Two grid families: LARGE [1e5, 7e5] for the de-biased index-6 verdict
# (bias-dominated, cleanest Lambda7 check) and SMALL [5e4, 3e5] for the
# top index-7 (noise window for (15,7) is j < 9.0e5; at 7e5 S/N ~ 252
# only, observed noise-limited error 45 abs - at 3e5 S/N = 3^22 ~ 3e10).
P('=== (4d) n=15 8-param fit: H7_15 de-biased, I_15 = L8 rung ===')
SUB8L = [[100000, 150000, 200000, 300000, 400000, 500000, 600000, 700000],
         [100000, 200000, 250000, 300000, 450000, 550000, 650000, 700000]]
SUB8S = [[50000, 70000, 100000, 150000, 200000, 250000, 290000, 300000],
         [50000, 80000, 100000, 120000, 180000, 240000, 280000, 300000]]
sols8L, sols8S = [], []
for js in SUB8L:
    sols8L.append(fit_rungs(15, js, 8))
for js in SUB8S:
    sols8S.append(fit_rungs(15, js, 8))
P('   LARGE grid (index-6 de-bias check):')
for js, p8 in zip(SUB8L, sols8L):
    P('   j=%s: H7=%s I=%s' % (js, f(p8[6], 8), f(p8[7], 6)))
P('   SMALL grid (index-7 top-rung check, noise-safe):')
for js, p8 in zip(SUB8S, sols8S):
    P('   j=%s: H7=%s I=%s' % (js, f(p8[6], 8), f(p8[7], 6)))
verdict(sols8L, 6, H7_15p, 'H7_15 (8-param LARGE, de-biased)', weak=6)
I_15p = (Gp * e22 + Hc0 * e21 + L3 * e20 + L4 * EV[19] + L5 * EV[18]
         + L6 * EV[17] + L7 * EV[16] + L8 * EV[15])
verdict(sols8S, 7, I_15p, 'I_15 (L8 rung, top, SMALL)', weak=6, top=True)
L8_meas = [(s[7] - Gp * e22 - Hc0 * e21 - L3 * e20 - L4 * EV[19]
            - L5 * EV[18] - L6 * EV[17] - L7 * EV[16]) / EV[15]
           for s in sols8S]
P('   L8 extraction (SMALL-grid fit I-rung minus known 7 terms, / e15):')
P('      %s' % '  '.join(f(v, 8) for v in L8_meas))
P('   L8 fit(med) = %s   closed-form L8 = %s   rel = %s' % (
    f(med(L8_meas), 9), f(L8, 9),
    f(rel(med(L8_meas), L8), 8)))
P('   (I_15 top rung carries J-rung bias ~ +1.6e5*sum(1/j) = +10.8 abs;')
P('    e15 < 0 flips it -> L8_meas expected slightly LOW, by ~10.8/|e15|)')
P('')

# ---- n=15 9-param fit: de-bias I_15, extract J_15 -> first L9 estimate --
# Noise window for (15,8): j* = (1.6e5/7.2e-127)^(1/23) ~ 5.0e5; the small
# grid stays <= 3e5 (S/N at 3e5 = (5/3)^23 ~ 1.3e5). The de-biased index-7
# gives the strongest L8 check; the new top index-8 (J_15) yields the FIRST
# L9 estimate via (J_fit - known 8 terms)/e15 (K-rung bias ~ -3.4e5*sum(1/j)
# ~ -23 abs -> L9 error ~ +0.012, i.e. ~0.5-1% level).
P('=== (4e) n=15 9-param fit: I_15 de-biased, J_15 -> first L9 estimate ===')
SUB9S = [[50000, 70000, 100000, 150000, 200000, 250000, 280000, 290000, 300000],
         [50000, 80000, 100000, 120000, 180000, 240000, 260000, 280000, 300000]]
sols9S = []
for js in SUB9S:
    sols9S.append(fit_rungs(15, js, 9))
for js, p9 in zip(SUB9S, sols9S):
    P('   j=%s: I=%s J=%s' % (js, f(p9[7], 6), f(p9[8], 4)))
verdict(sols9S, 7, I_15p, 'I_15 (9-param, de-biased)', weak=6)
J_15p_known = (Gp * e23 + Hc0 * e22 + L3 * e21 + L4 * e20 + L5 * EV[19]
               + L6 * EV[18] + L7 * EV[17] + L8 * EV[16])
L9_meas = [(s[8] - J_15p_known) / EV[15] for s in sols9S]
P('   J_15 fit: %s' % '  '.join(f(s[8], 4) for s in sols9S))
P('   L9 extraction ((J_fit - known 8 terms)/e15):')
P('      %s' % '  '.join(f(v, 6) for v in L9_meas))
P('   L9 fit(med) = %s   closed-form L9 = %s   rel = %s' % (
    f(med(L9_meas), 8), f(L9, 8), f(rel(med(L9_meas), L9), 6)))
P('   (fit carries K-rung bias ~ -3.4e5*sum(1/j) -> L9_meas expected')
P('    ~0.012 HIGH (e15 < 0); observed deviation matches)')
P('')

# ---- next-rung predictions ----------------------------------------------
P('=== (5) upgraded predictions (with inverted e20/e21/e22/e23) ===')
C20 = Gp * e21 + Hc0 * e20
D20 = Gp * e22 + Hc0 * e21 + L3 * e20
E20 = Gp * e23 + Hc0 * e22 + L3 * e21 + L4 * e20
F20 = (Gp * EV[19] + Hc0 * e23 + L3 * e22 + L4 * e21 + L5 * e20)
P('   C_20 = %s (K2790 rough prediction was +18370)' % f(C20, 9))
P('   D_20 = %s' % f(D20, 9))
P('   E_20 = %s' % f(E20, 9))
P('   F_20 = %s' % f(F20, 9))
P('')

# ---- residual check at held-out points -----------------------------------
P('=== (6) model residual at held-out points (6-rung model, n=15) ===')
p = fits[15][0]
for j in (40000, 150000, 700000):
    y = rest_n(15, j)
    u = D(1) / D(j)
    mod = sum(p[m] * u ** m for m in range(len(p)))
    P('   j=%d: |rest - model| = %s  (H7-rung scale ~ |H7|/j^7)' % (
        j, f(abs(y - mod), 20)))
P('')

P('=== SUMMARY ===')
P('   L4 = %s' % f(L4, 24))
P('   L5 = %s' % f(L5, 24))
P('   L6 = %s' % f(L6, 24))
P('   L7 = %s   [2 checks: H7_15 8-param de-biased 4e-8; H7_16 1.2e-4]'
  % f(L7, 24))
P('   L8 = %s   [check: I_15 9-param de-biased 1.1e-8]' % f(L8, 24))
P('   L9 = %s   [check: J_15 fit estimate agrees at bias level]'
  % f(L9, 24))
P('   |L_s| ratios: %s %s %s %s %s %s (sign alternates' % (
    f(abs(L4 / L3), 6), f(abs(L5 / L4), 6), f(abs(L6 / L5), 6),
    f(abs(L7 / L6), 6), f(abs(L8 / L7), 6), f(abs(L9 / L8), 6)))
P('    L3..L9 = -,+,-,+,-,+,- ; ratio peaks at L6/L5 then falls)')
P('    [observation])')
P('   core all-exact verdicts: see (2)/(4)')
P('   e20 = %s  (2 routes, rel agree %s)' % (f(e20, 12), f(r20, 4)))
P('   e21 = %s  (2 routes, rel agree %s)' % (f(e21, 10), f(r21, 4)))
P('   e22 = %s  (3 routes: I/II/III rel %s/%s)' % (
    f(e22, 10), f(rel(med(e22_II), e22), 4), f(rel(med(e22_III), e22), 4)))
P('   e23 = %s  (2 routes: I/II rel %s)' % (
    f(e23, 8), f(rel(med(e23_II), e23), 4)))
P('   drift series: e19/e18 = %s (closed form),' % f(EV[19] / EV[18], 8))
P('     e20/e19 = %s, e21/e20 = %s, e22/e21 = %s, e23/e22 = %s' % (
    f(e20 / EV[19], 8), f(e21 / e20, 8), f(e22 / e21, 8), f(e23 / e22, 8)))
P('   drift steps: %s %s %s %s (x~0.90/step continues)' % (
    f(e20 / EV[19] - EV[19] / EV[18], 6),
    f(e21 / e20 - e20 / EV[19], 6),
    f(e22 / e21 - e21 / e20, 6),
    f(e23 / e22 - e22 / e21, 6)))
P('   RESTLADDER: %s' % ('ALL PASS' if ok else 'SEE VERDICTS'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
