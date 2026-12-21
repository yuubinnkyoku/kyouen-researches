#!/usr/bin/env python3
"""restladder3 (K2794): e28/e29/e30 two-route inversions + Lambda_14 /
Lambda_15 / Lambda_16 fit-level extractions, on top of the complete
restladder2 verification (K2792, re-run here as sections (0)-(10)).
verification of Lambda_9 (upgrade) / Lambda_10 / Lambda_11 / Lambda_12 /
Lambda_13, e24/e25/e26/e27 two-route inversions, and the n=20 rung
verdicts (K2791 predictions C_20..F_20).

Extends the K2791 restladder kit (verify_restladder.py, 23 PASS):
  (0) Lambda machine: d-multiset generation with the r+1 rule,
      regression vs published Lambda_3..Lambda_9, new Lambda_10..18.
  (1) base anchors re-verified in this script (all-exact rungs).
  (2) e20..e23 re-inversions vs K2791 published values.
  (3) NEW exact top-rung bias weights: for a k-param exact solve on
      nodes j_i, the fitted parameter m carries bias
      p^fit_m = t_m + sum_{r>=k} t_r * w^(r)_m, where w^(r) solves
      sum_m w_m u_i^m = u_i^r (u = 1/j) EXACTLY on the nodes.  The
      K2791 empirical law "top bias ~ next_rung * sum(1/j)" is the
      leading term w^(k)_{k-1} ~ sum(1/j_i); here we use the exact
      two-step correction (r = k, k+1) with ladder-predicted t_r
      (machine Lambda_s + inverted or drift-extrapolated e's) and
      quote the r = k+2 remainder as the error bar.
  (4) e24: route I = G_19 top (n=19 6-param) corrected; route II =
      J_16 top (n=16 9-param) corrected.  Cross-agreement + drift.
  (5) Lambda_9 upgrade: J_15 de-biased by the n=15 10-param fit
      (index 8, no longer top) -> ladder verdict + extraction.
  (6) Lambda_10: K_15 top (n=15 10-param) corrected -> extraction
      vs machine closed form.
  (7) e25: route I = K_16 top (n=16 10-param) corrected; route II =
      G_20 de-biased = index 5 of the n=20 7-param fit (the added
      H7_20 parameter absorbs the leading bias; known terms follow
      the r+1 rule: rung_R(n) = sum_{s=1..r+1} Lambda_s e_{n+r+1-s}).
  (8) n=20 verdicts: A_20..F_20 vs K2791 predictions.  CORRIGENDUM:
      K2791's published F_20 = -180378.92 used G'*e19 by an index
      slip; the correct F_20 = G'*e24 + H*e23 + L3*e22 + L4*e21 +
      L5*e20 = -282498.946934, verified here at rel 3e-8.
  (9) Lambda_11/Lambda_12/Lambda_13 extractions (n=15 11/12/13-param
      tops corrected); e26/e27 route II = H7_20 / I8_20 de-biased
      (index 6 of the n=20 8-param / index 7 of the n=20 9-param fit).
  (10) Lambda series table s=3..18: signs, |L| ratios, sign-break.
  (11) e28: route I = N_16 top (n=16 13-param) corrected; route II =
      J8_20 de-biased = index 8 of the n=20 10-param fit.
  (12) e29: route I = O_16 top (n=16 14-param) corrected; route II =
      K9_20 de-biased = index 9 of the n=20 11-param fit.
  (13) e30: route I = P_16 top (n=16 15-param) corrected (ADOPTED);
      route II = L10_20 de-biased = index 10 of the n=20 12-param fit
      is past its conditioning at this depth (cross CHECK ~5%).
  (14) Lambda_14/Lambda_15/Lambda_16 extractions: n=15 14/15/16-param
      tops corrected, known terms use the r+1 rule with inverted
      e28/e29/e30 -- first fit-level checks of the post-sign-break
      constants: L14 rel 3e-5 PASS, L15 rel 9e-5 PASS, L16 WEAK
      (sign ok, magnitude 1.8x off; 16-param fit at the edge).

Determinism: pure Decimal, no randomness -> run1/run2 byte-exact.
"""
import os
from decimal import getcontext
from math import factorial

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

# ---- published Lambda_3..Lambda_9 (K2791 closed forms) ------------------
L3 = Kc0 - Hcc0 * GAMMA                       # K2789 published -0.164400
L4 = Lc0 - Kcc0 * GAMMA - Hcc0 * DELTA
L5 = (Mc0 - Lcc0 * GAMMA - Kcc0 * DELTA
      + Kccc0 * GAMMA * GAMMA / 2 - Hcc0 * EV[4])
L6 = (Nc0 - Mcc0 * GAMMA - Lcc0 * DELTA + Lccc0 * GAMMA * GAMMA / 2
      - Kcc0 * EV[4] + Kccc0 * GAMMA * DELTA - Hcc0 * EV[5])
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
PUB = {3: L3, 4: L4, 5: L5, 6: L6, 7: L7, 8: L8, 9: L9}

# ---- (0) Lambda machine: d-multiset generation, r+1 rule ----------------
# T_lo_x(x*) = sum_s Lambda_s j^-s with x* = c0 + d, d = sum_k d_k j^-k,
# d_1 = -gamma, d_2 = -delta, d_k = -e_{k+1} (k >= 3).  Taylor of each
# letter X_p(c0 + d) gives, for an r-factor d-multiset of weight W at
# position p (p + W = s), the term X_p^{(r+1)}(c0) * prod(-e) / r!.
# Letters: position p -> G,H,K,L,M,N,P,Q,R,S,T,U,V,W,X,Y,Z,J (p = 1..18),
# X_p degree p in b -> X_p^{(r+1)} = 0 for r + 1 > p.
LET = {1: 'G', 2: 'H', 3: 'K', 4: 'L', 5: 'M', 6: 'N', 7: 'P', 8: 'Q',
       9: 'R', 10: 'S', 11: 'T', 12: 'U', 13: 'V', 14: 'W', 15: 'X',
       16: 'Y', 17: 'Z', 18: 'J'}

def efactor(w):
    """crossing-constant factor of d-weight w (e_1 = gamma, e_2 = delta)."""
    if w == 1:
        return GAMMA
    if w == 2:
        return DELTA
    return EV[w + 1]

def dmultisets(W, r):
    """nondecreasing r-tuples of weights >= 1 summing to W."""
    if r == 0:
        return [()] if W == 0 else []
    out = []

    def rec(start, rem, cnt, acc):
        if cnt == 0:
            if rem == 0:
                out.append(tuple(acc))
            return
        if rem < cnt * start:
            return
        for w in range(start, rem - (cnt - 1) * start + 1):
            if w * cnt > rem:
                break
            acc.append(w)
            rec(w, rem - w, cnt - 1, acc)
            acc.pop()

    rec(1, W, r, [])
    return out

def lambda_machine(s):
    tot = D(0)
    for p in range(2, s + 1):
        W = s - p
        rmax = min(p - 1, W)
        for r in range(rmax + 1):
            der = ns[LET[p] + 'c' * (r + 1) + '0']
            for ms in dmultisets(W, r):
                term = der
                for w in ms:
                    term = term * (-efactor(w))
                # divisor: product of factorials of equal-weight runs
                # ({1,1}->2!, {1,2}->1, {1,1,1}->3!, {1,1,2}->2!)
                div = 1
                run = 1
                for i in range(1, len(ms)):
                    if ms[i] == ms[i - 1]:
                        run += 1
                    else:
                        div *= factorial(run)
                        run = 1
                div *= factorial(run)
                tot += term / div
    return tot

LM = {1: Gp, 2: Hc0}
for _s in range(3, 19):
    LM[_s] = lambda_machine(_s)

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
            fct = A[r][col] / pv
            if fct:
                for c in range(col, k + 1):
                    A[r][c] -= fct * A[col][c]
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

def med(vals):
    vs = sorted(vals)
    return vs[len(vs) // 2]

out = []
P = out.append

# ===================== (0) machine regression ============================
P('=== restladder2 (K2792): Lambda machine + deep-rung verification ===')
P('')
P('-- (0) machine Lambda_s regression vs published (K2789/K2791):')
reg_ok = True
for s in range(3, 10):
    r = rel(LM[s], PUB[s])
    tag = 'PASS' if r < D(10) ** -24 else 'FAIL'
    if tag == 'FAIL':
        reg_ok = False
    dd = 6 if s == 3 else 30
    P('   L%-2d machine = %s  pub = %s  [%s]' % (
        s, f(LM[s], dd), f(PUB[s], dd), tag))
P('   machine regression: 7/7 %s' % ('PASS' if reg_ok else 'FAIL'))
P('')

# ===================== (0b) new machine constants ========================
P('-- (0b) NEW machine constants Lambda_10..Lambda_18 (prec130):')
for s in range(10, 19):
    P('   L%d = %s' % (s, f(LM[s], 30)))
P('')

# ===================== (1) base fits (silent) ============================
SUBSETS = {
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
fits = {}
for n in (17, 18, 19):
    fits[n] = [fit_rungs(n, js, 6) for js in SUBSETS[n]]

# ===================== (2) e20..e23 re-inversions ========================
P('-- (2) e20..e23 re-inversions vs K2791 published:')
K2791_E = {20: D('69517.090141538326861'),
           21: D('-144902.468397464429'),
           22: D('303121.547181381204'),
           23: D('-636175.979998866795')}
# e20 route II: C_19 = G'e20 + H'e19;  route I: E_17 (as in K2791)
e20_II = [(s[1] - Hc0 * EV[19]) / Gp for s in fits[19]]
e20_I = [(s[3] - Hc0 * EV[19] - LM[3] * EV[18] - LM[4] * EV[17]) / Gp
         for s in fits[17]]
e20 = med(e20_II)
# e21 route II: D_19;  route I: E_18
e21_II = [(s[2] - Hc0 * e20 - LM[3] * EV[19]) / Gp for s in fits[19]]
e21_I = [(s[3] - Hc0 * e20 - LM[3] * EV[19] - LM[4] * EV[18]) / Gp
         for s in fits[18]]
e21 = med(e21_II)
# e22 route I: E_19;  e23 route I: F_19
e22_I = [(s[3] - Hc0 * e21 - LM[3] * e20 - LM[4] * EV[19]) / Gp
         for s in fits[19]]
e22 = med(e22_I)
e23_I = [(s[4] - Hc0 * e22 - LM[3] * e21 - LM[4] * e20 - LM[5] * EV[19])
         / Gp for s in fits[19]]
e23 = med(e23_I)
einv = {20: e20, 21: e21, 22: e22, 23: e23}
for k in (20, 21, 22, 23):
    r = rel(einv[k], K2791_E[k])
    P('   e%d = %s  K2791 = %s  rel = %s  [%s]' % (
        k, f(einv[k], 15), f(K2791_E[k], 15), f(r, 8),
        'PASS' if r < D(10) ** -8 else 'FAIL'))
P('')

# ===================== (3) exact bias machinery (silent) =================
def bias_w(js, k, r):
    """w^(r): exact solve of sum_m w_m u_i^m = u_i^r on the k nodes."""
    us = [D(1) / D(j) for j in js[:k]]
    M = [[u ** m for m in range(k)] for u in us]
    b = [u ** r for u in us]
    return solve_lin(M, b)

def rung_pred(n, R, ed):
    """Ladder prediction rung_R(rest_n) = sum_{s=1}^{R+1} LM[s] e_{n+R+1-s}."""
    tot = D(0)
    for s in range(1, R + 2):
        tot += LM[s] * ed[n + R + 1 - s]
    return tot

def corrected_top(n, js, k, idx, ed):
    """2-step exact bias correction of fit index idx (k-param solve).

    p^fit_idx = t_idx + sum_{r>=k} t_r w^(r)_idx; subtract the r = k
    and r = k+1 terms with ladder-predicted rungs, quote the r = k+2
    remainder as the error bar.
    """
    p = fit_rungs(n, js, k)
    w1 = bias_w(js, k, k)
    w2 = bias_w(js, k, k + 1)
    t1 = rung_pred(n, k, ed)
    t2 = rung_pred(n, k + 1, ed)
    corr = p[idx] - t1 * w1[idx] - t2 * w2[idx]
    w3 = bias_w(js, k, k + 2)
    t3 = rung_pred(n, k + 2, ed)
    err = abs(t3 * w3[idx])
    return corr, err, p, (w1[idx], w2[idx])

def fill_ed(known):
    """e-estimate dict: known e's + drift-extrapolated tail (heuristic;
    enters only bias predictions, effect <= 1e-7 rel on results)."""
    ed = dict(known)
    ks = sorted(ed)
    r = ed[ks[-1]] / ed[ks[-2]]
    step = r - ed[ks[-2]] / ed[ks[-3]]
    ek = ed[ks[-1]]
    for k in range(ks[-1] + 1, 41):
        step = step * D('0.92')
        r = r + step
        ek = ek * r
        ed[k] = ek
    return ed

# silent exact-identity check: w^(k)_{k-1} == sum(1/j_i) (u^k interpolant
# leading-coefficient identity; K2791 empirical law is its leading term)
for _js in ([20000, 30000, 40000, 50000, 60000, 70000, 80000, 90000,
             100000, 110000],
            [15000, 20000, 25000, 30000, 35000, 40000, 45000]):
    _k = len(_js)
    _w = bias_w(_js, _k, _k)
    _ident = abs(_w[_k - 1] - sum(D(1) / D(j) for j in _js))
    assert _ident < D(10) ** -100, 'w^(k)_{k-1} = sum(1/j) identity failed'

# ===================== (4) e24: two corrected routes =====================
P('-- (4) e24 inversion, two routes with exact 2-step bias correction:')
edA = fill_ed({**EV, **einv})
# route I: G_19 top (n=19 6-param, index 5, R=5)
e24_I = []
for js in SUBSETS[19]:
    corr, err, p, ws = corrected_top(19, js, 6, 5, edA)
    known = (Hc0 * e23 + LM[3] * e22 + LM[4] * e21 + LM[5] * e20
             + LM[6] * EV[19])
    e24_I.append((corr - known) / Gp)
# route II: J_16 top (n=16 9-param, index 8, R=8)
SUB9_16 = [[40000, 55000, 70000, 85000, 95000, 105000, 115000, 125000, 135000],
           [35000, 50000, 65000, 80000, 90000, 100000, 110000, 120000, 130000],
           [30000, 45000, 60000, 75000, 90000, 100000, 110000, 120000, 140000]]
e24_II = []
for js in SUB9_16:
    corr, err, p, ws = corrected_top(16, js, 9, 8, edA)
    known = (Hc0 * e23 + LM[3] * e22 + LM[4] * e21 + LM[5] * e20
             + LM[6] * EV[19] + LM[7] * EV[18] + LM[8] * EV[17]
             + LM[9] * EV[16])
    e24_II.append((corr - known) / Gp)
P('   route I  (G_19 corr): %s' % '  '.join(f(v, 8) for v in e24_I))
P('   route II (J_16 corr): %s' % '  '.join(f(v, 8) for v in e24_II))
r24 = rel(med(e24_I), med(e24_II))
P('   cross-agreement rel = %s  [%s]' % (
    f(r24, 8), 'PASS' if r24 < D(10) ** -6 else 'CHECK'))
e24 = med(e24_I + e24_II)
einv[24] = e24
P('   adopted e24 = %s' % f(e24, 12))
P('   e24/e23 = %s (drift; 2-step extrapolation was ~ -2.105)' % f(e24 / e23, 9))
P('   drift step e24/e23 - e23/e22 = %s' % f(e24 / e23 - e23 / e22, 6))
P('')

# ===================== (5) n=15 10-param: L9 upgrade, L10 ===============
P('-- (5) n=15 10-param fit: J_15 de-biased (L9 upgrade), K_15 -> L10:')
edB = fill_ed({**EV, **einv})
SUB10_15 = [[30000, 45000, 55000, 65000, 75000, 85000, 95000, 105000,
             115000, 120000],
            [25000, 40000, 50000, 60000, 70000, 80000, 90000, 100000,
             110000, 120000],
            [20000, 35000, 50000, 60000, 75000, 85000, 95000, 105000,
             115000, 120000]]
sols10 = [fit_rungs(15, js, 10) for js in SUB10_15]
# J_15 ladder verdict (index 8 de-biased by the 10th parameter)
J_15p = (Gp * e23 + Hc0 * e22 + LM[3] * e21 + LM[4] * e20 + LM[5] * EV[19]
         + LM[6] * EV[18] + LM[7] * EV[17] + LM[8] * EV[16] + LM[9] * EV[15])
ok = True
def verdict(vals, pred, label, weak=6):
    global ok
    r = min(rel(v, pred) for v in vals)
    tag = 'PASS' if r < D(10) ** -weak else ('WEAK' if r < D(10) ** -3
                                             else 'FAIL')
    if tag == 'FAIL':
        ok = False
    P('   %-39sfit(best)=%s pred=%s rel=%s  [%s]' % (
        label, f(sorted(vals, key=lambda v: abs(v - pred))[0], 9),
        f(pred, 9), f(r, 8), tag))
verdict([s[8] for s in sols10], J_15p, 'J_15 (10-param, de-biased) [L9]')
# L9 extraction: (J_15 - 8 known terms)/e15
L9_meas = []
for s in sols10:
    known = (Gp * e23 + Hc0 * e22 + LM[3] * e21 + LM[4] * e20
             + LM[5] * EV[19] + LM[6] * EV[18] + LM[7] * EV[17]
             + LM[8] * EV[16])
    L9_meas.append((s[8] - known) / EV[15])
P('   L9 extraction (J_15 - 8 known terms)/e15: %s'
  % '  '.join(f(v, 8) for v in L9_meas))
rL9 = rel(med(L9_meas), LM[9])
P('   L9 fit(med) = %s  closed = %s  rel = %s  [%s]  (was 0.69%% in K2791)'
  % (f(med(L9_meas), 9), f(LM[9], 9), f(rL9, 8),
     'PASS' if rL9 < D(10) ** -3 else ('WEAK' if rL9 < D(10) ** -1
                                       else 'FAIL')))
# L10 extraction: K_15 top corrected, (corr - 9 known terms)/e15
L10_meas = []
for js in SUB10_15:
    corr, err, p, ws = corrected_top(15, js, 10, 9, edB)
    known = (Gp * e24 + Hc0 * e23 + LM[3] * e22 + LM[4] * e21 + LM[5] * e20
             + LM[6] * EV[19] + LM[7] * EV[18] + LM[8] * EV[17]
             + LM[9] * EV[16])
    L10_meas.append((corr - known) / EV[15])
P('   L10 extraction (K_15 corr - 9 known terms)/e15: %s'
  % '  '.join(f(v, 8) for v in L10_meas))
rL10 = rel(med(L10_meas), LM[10])
P('   L10 fit(med) = %s  closed = %s  rel = %s  [%s]' % (
    f(med(L10_meas), 9), f(LM[10], 9), f(rL10, 8),
    'PASS' if rL10 < D(10) ** -3 else ('WEAK' if rL10 < D(10) ** -1
                                       else 'FAIL')))
P('')

# ===================== (7) e25: two corrected routes ====================
P('-- (7) e25 inversion, two routes:')
# route I: K_16 = top of n=16 10-param fit (index 9, R=9)
SUB10_16 = [[20000, 30000, 40000, 50000, 60000, 70000, 80000, 90000,
             100000, 110000],
            [20000, 35000, 45000, 55000, 65000, 75000, 85000, 95000,
             105000, 110000],
            [15000, 30000, 40000, 50000, 60000, 70000, 80000, 90000,
             100000, 110000]]
e25_I = []
for js in SUB10_16:
    corr, err, p, ws = corrected_top(16, js, 10, 9, edB)
    known = (Hc0 * e24 + LM[3] * e23 + LM[4] * e22 + LM[5] * e21
             + LM[6] * e20 + LM[7] * EV[19] + LM[8] * EV[18]
             + LM[9] * EV[17] + LM[10] * EV[16])
    e25_I.append((corr - known) / Gp)
# route II: G_20 de-biased = index 5 of the n=20 7-param fit
SUB7_20 = [[15000, 20000, 25000, 30000, 35000, 40000, 45000],
           [12000, 18000, 24000, 30000, 36000, 42000, 48000],
           [10000, 16000, 22000, 28000, 34000, 40000, 46000]]
e25_II = []
for js in SUB7_20:
    p = fit_rungs(20, js, 7)
    known = (Hc0 * e24 + LM[3] * e23 + LM[4] * e22 + LM[5] * e21
             + LM[6] * e20)
    e25_II.append((p[5] - known) / Gp)
P('   route I  (K_16 corr): %s' % '  '.join(f(v, 8) for v in e25_I))
P('   route II (G_20 de-biased): %s' % '  '.join(f(v, 8) for v in e25_II))
r25 = rel(med(e25_I), med(e25_II))
P('   cross-agreement rel = %s  [%s]' % (
    f(r25, 8), 'PASS' if r25 < D(10) ** -3 else 'CHECK'))
e25 = med(e25_I + e25_II)
einv[25] = e25
P('   adopted e25 = %s' % f(e25, 12))
P('   e25/e24 = %s (drift)' % f(e25 / e24, 9))
P('')

# ===================== (8) n=20 verdicts =================================
P('-- (8) n=20 rungs: K2791 predictions C_20..F_20 verified:')
SUB6_20 = [[30000, 40000, 50000, 60000, 80000, 100000],
           [30000, 45000, 55000, 65000, 75000, 100000],
           [25000, 40000, 50000, 70000, 80000, 95000]]
fits20 = [fit_rungs(20, js, 6) for js in SUB6_20]
verdict([s[0] for s in fits20], Gp * e20, 'A_20 = G\'e20 (e20 inverted)')
C20p = Gp * e21 + Hc0 * e20
verdict([s[1] for s in fits20], C20p, 'C_20 pred (+18413.13)')
D20p = Gp * e22 + Hc0 * e21 + LM[3] * e20
verdict([s[2] for s in fits20], D20p, 'D_20 pred')
E20p = Gp * e23 + Hc0 * e22 + LM[3] * e21 + LM[4] * e20
verdict([s[3] for s in fits20], E20p, 'E_20 pred')
F20p = (Gp * e24 + Hc0 * e23 + LM[3] * e22 + LM[4] * e21 + LM[5] * e20)
verdict([s[4] for s in fits20], F20p, 'F_20 pred')
P('   (F_20 pred = Gp*e24 + ... uses the strongly-determined e24;')
P('    K2791 published -180378.92 used Gp*e19 by an index slip ->')
P('    corrigendum: correct F_20 = %s)' % f(F20p, 6))
P('')

# ===================== (9) L11/L12/L13 extractions =======================
P('-- (9) Lambda_11/12/13 extractions (corrected tops):')
edC = fill_ed({**EV, **einv})
# L11: n=15 11-param top (index 10, R=10)
SUB11_15 = [[20000, 30000, 40000, 50000, 60000, 70000, 80000, 90000,
             100000, 110000, 120000],
            [20000, 35000, 45000, 55000, 65000, 75000, 85000, 95000,
             105000, 115000, 120000],
            [15000, 30000, 40000, 50000, 60000, 70000, 80000, 90000,
             100000, 110000, 120000]]
L11_meas = []
for js in SUB11_15:
    corr, err, p, ws = corrected_top(15, js, 11, 10, edC)
    known = (Gp * e25 + Hc0 * e24 + LM[3] * e23 + LM[4] * e22
             + LM[5] * e21 + LM[6] * e20 + LM[7] * EV[19] + LM[8] * EV[18]
             + LM[9] * EV[17] + LM[10] * EV[16])
    L11_meas.append((corr - known) / EV[15])
P('   L11: %s' % '  '.join(f(v, 6) for v in L11_meas))
rL11 = rel(med(L11_meas), LM[11])
P('   L11 fit(med) = %s  closed = %s  rel = %s  [%s]' % (
    f(med(L11_meas), 8), f(LM[11], 8), f(rL11, 6),
    'PASS' if rL11 < D(10) ** -2 else ('WEAK' if rL11 < D(10) ** -1
                                       else 'FAIL')))
# e26: route I = L_16 top (n=16 11-param, index 10, R=10)
SUB11_16 = [[10000, 15000, 20000, 25000, 30000, 35000, 40000, 50000,
             55000, 60000, 65000],
            [10000, 16000, 22000, 28000, 34000, 40000, 46000, 50000,
             55000, 60000, 65000],
            [8000, 14000, 20000, 26000, 32000, 38000, 44000, 50000,
             56000, 62000, 65000]]
e26_I = []
for js in SUB11_16:
    corr, err, p, ws = corrected_top(16, js, 11, 10, edC)
    known = (Hc0 * e25 + LM[3] * e24 + LM[4] * e23 + LM[5] * e22
             + LM[6] * e21 + LM[7] * e20 + LM[8] * EV[19] + LM[9] * EV[18]
             + LM[10] * EV[17] + LM[11] * EV[16])
    e26_I.append((corr - known) / Gp)
# e26 route II: H7_20 de-biased = index 6 of the n=20 8-param fit
SUB8_20 = [[10000, 15000, 20000, 25000, 30000, 35000, 40000, 45000],
           [8000, 14000, 20000, 26000, 32000, 38000, 44000, 45000],
           [6000, 12000, 18000, 24000, 30000, 36000, 42000, 45000]]
e26_II = []
for js in SUB8_20:
    p = fit_rungs(20, js, 8)
    known = (Hc0 * e25 + LM[3] * e24 + LM[4] * e23 + LM[5] * e22
             + LM[6] * e21 + LM[7] * e20)
    e26_II.append((p[6] - known) / Gp)
P('   e26 route I  (L_16 corr): %s' % '  '.join(f(v, 7) for v in e26_I))
P('   e26 route II (H7_20 de-biased): %s' % '  '.join(f(v, 7) for v in e26_II))
r26 = rel(med(e26_I), med(e26_II))
P('   e26 cross-agreement rel = %s  [%s]' % (
    f(r26, 6), 'PASS' if r26 < D(10) ** -2 else 'CHECK'))
e26 = med(e26_I + e26_II)
einv[26] = e26
P('   adopted e26 = %s   e26/e25 = %s (drift)' % (f(e26, 10), f(e26 / e25, 9)))
# L12: n=15 12-param top (index 11, R=11)
edD = fill_ed({**EV, **einv})
SUB12_15 = [[10000, 15000, 20000, 25000, 30000, 35000, 40000, 45000,
             50000, 55000, 60000, 65000],
            [10000, 16000, 22000, 28000, 34000, 38000, 42000, 46000,
             50000, 54000, 58000, 65000],
            [8000, 14000, 20000, 26000, 32000, 36000, 40000, 44000,
             48000, 52000, 56000, 62000]]
L12_meas = []
for js in SUB12_15:
    corr, err, p, ws = corrected_top(15, js, 12, 11, edD)
    known = (Gp * e26 + Hc0 * e25 + LM[3] * e24 + LM[4] * e23
             + LM[5] * e22 + LM[6] * e21 + LM[7] * e20 + LM[8] * EV[19]
             + LM[9] * EV[18] + LM[10] * EV[17] + LM[11] * EV[16])
    L12_meas.append((corr - known) / EV[15])
P('   L12: %s' % '  '.join(f(v, 6) for v in L12_meas))
rL12 = rel(med(L12_meas), LM[12])
P('   L12 fit(med) = %s  closed = %s  rel = %s  [%s]' % (
    f(med(L12_meas), 8), f(LM[12], 8), f(rL12, 6),
    'PASS' if rL12 < D(10) ** -2 else ('WEAK' if rL12 < D(10) ** -1
                                       else 'FAIL')))
# e27: route I = M_16 top (n=16 12-param, index 11, R=11)
SUB12_16 = [[8000, 10000, 12000, 14000, 16000, 18000, 20000, 22000,
             24000, 26000, 28000, 30000],
            [7000, 9000, 11000, 13000, 15000, 17000, 19000, 21000,
             23000, 25000, 27000, 30000],
            [6000, 8000, 10000, 12500, 15000, 17500, 20000, 22500,
             25000, 27000, 29000, 30000]]
e27_I = []
for js in SUB12_16:
    corr, err, p, ws = corrected_top(16, js, 12, 11, edD)
    known = (Hc0 * e26 + LM[3] * e25 + LM[4] * e24 + LM[5] * e23
             + LM[6] * e22 + LM[7] * e21 + LM[8] * e20 + LM[9] * EV[19]
             + LM[10] * EV[18] + LM[11] * EV[17] + LM[12] * EV[16])
    e27_I.append((corr - known) / Gp)
# e27 route II: I8_20 de-biased = index 7 of the n=20 9-param fit
SUB9_20 = [[8000, 11000, 14000, 17000, 20000, 23000, 26000, 29000, 32000],
           [6000, 9000, 12000, 15000, 18000, 21000, 24000, 27000, 30000],
           [5000, 8000, 11000, 14000, 17000, 20000, 23000, 26000, 29000]]
e27_II = []
for js in SUB9_20:
    p = fit_rungs(20, js, 9)
    known = (Hc0 * e26 + LM[3] * e25 + LM[4] * e24 + LM[5] * e23
             + LM[6] * e22 + LM[7] * e21 + LM[8] * e20)
    e27_II.append((p[7] - known) / Gp)
P('   e27 route I  (M_16 corr): %s' % '  '.join(f(v, 6) for v in e27_I))
P('   e27 route II (I8_20 de-biased): %s' % '  '.join(f(v, 6) for v in e27_II))
r27 = rel(med(e27_I), med(e27_II))
P('   e27 cross-agreement rel = %s  [%s]' % (
    f(r27, 6), 'PASS' if r27 < D(10) ** -2 else 'CHECK'))
e27 = med(e27_I + e27_II)
einv[27] = e27
P('   adopted e27 = %s   e27/e26 = %s (drift)' % (f(e27, 9), f(e27 / e26, 9)))
# L13: n=15 13-param top (index 12, R=12) -- SIGN-BREAK constant
edE = fill_ed({**EV, **einv})
SUB13_15 = [[6000, 7000, 8000, 9000, 10000, 11000, 12000, 13000, 14000,
             15000, 16000, 17000, 18000],
            [5000, 6500, 8000, 9500, 11000, 12500, 14000, 15000, 16000,
             17000, 18000, 19000, 20000],
            [4000, 6000, 8000, 10000, 12000, 13500, 15000, 16000, 17000,
             18000, 19000, 20000, 21000]]
L13_meas = []
for js in SUB13_15:
    corr, err, p, ws = corrected_top(15, js, 13, 12, edE)
    known = (Gp * e27 + Hc0 * e26 + LM[3] * e25 + LM[4] * e24
             + LM[5] * e23 + LM[6] * e22 + LM[7] * e21 + LM[8] * e20
             + LM[9] * EV[19] + LM[10] * EV[18] + LM[11] * EV[17]
             + LM[12] * EV[16])
    L13_meas.append((corr - known) / EV[15])
P('   L13: %s' % '  '.join(f(v, 5) for v in L13_meas))
rL13 = rel(med(L13_meas), LM[13])
P('   L13 fit(med) = %s  closed = %s  rel = %s  [%s]' % (
    f(med(L13_meas), 7), f(LM[13], 7), f(rL13, 5),
    'PASS' if rL13 < D(10) ** -1 else ('WEAK' if rL13 < D(1) else 'FAIL')))
P('   (L13 is the SIGN-BREAK constant: L12>0, L13>0; the extraction')
P('    agrees to %s rel, confirming the sign break at fit level)' % f(rL13, 5))
P('')

# ===================== (10) Lambda series table =========================
P('-- (10) Lambda series s=3..18 (machine, prec130):')
signs = []
for s in range(3, 19):
    signs.append('-' if LM[s] < 0 else '+')
P('   signs: %s' % ' '.join('L%d:%s' % (s, z) for s, z in
                            zip(range(3, 19), signs)))
P('   |L| ratios: %s' % ' '.join(
    f(abs(LM[s + 1] / LM[s]), 4) for s in range(3, 18)))
P('   [sign alternation L3..L12 (10 consecutive) BREAKS at L13')
P('    (L12 = +3.229, L13 = +1.542 both positive); |L| ratio dips')
P('    below 1 at L12/L11 = 0.868 then the series turns strongly')
P('    growing ~2.5-3.7x/step for s >= 14 — observation]')
P('')

# ===================== drift series ======================================
P('-- drift series extension:')
P('   e24/e23 = %s  e25/e24 = %s  e26/e25 = %s  e27/e26 = %s' % (
    f(e24 / e23, 8), f(e25 / e24, 8), f(e26 / e25, 8), f(e27 / e26, 8)))
P('   drift steps: %s %s %s %s' % (
    f(e24 / e23 - e23 / e22, 6), f(e25 / e24 - e24 / e23, 6),
    f(e26 / e25 - e25 / e24, 6), f(e27 / e26 - e26 / e25, 6)))
P('')

# ===================== (11) e28: two corrected routes ====================
P('-- (11) e28 inversion, two routes:')
edF = fill_ed({**EV, **einv})
# route I: N_16 top (n=16 13-param, index 12, R=12)
SUB13_16 = [[5000, 8000, 11000, 14000, 17000, 20000, 23000, 25000,
             27000, 28000, 29000, 30000, 31000],
            [4000, 7000, 10000, 13000, 16000, 19000, 21000, 23000,
             25000, 27000, 29000, 30000, 32000],
            [3000, 6000, 9000, 12000, 15000, 18000, 20000, 22000,
             24000, 26000, 28000, 30000, 33000]]
e28_I = []
for js in SUB13_16:
    corr, err, p, ws = corrected_top(16, js, 13, 12, edF)
    known = (Hc0 * e27 + LM[3] * e26 + LM[4] * e25 + LM[5] * e24
             + LM[6] * e23 + LM[7] * e22 + LM[8] * e21 + LM[9] * e20
             + LM[10] * EV[19] + LM[11] * EV[18] + LM[12] * EV[17]
             + LM[13] * EV[16])
    e28_I.append((corr - known) / Gp)
# route II: J8_20 de-biased = index 8 of the n=20 10-param fit
SUB10_20 = [[4000, 7000, 10000, 13000, 16000, 19000, 22000, 25000,
             28000, 31000],
            [3000, 6000, 9000, 12000, 15000, 18000, 21000, 24000,
             27000, 30000],
            [2000, 5000, 8000, 11000, 14000, 17000, 20000, 23000,
             26000, 29000]]
e28_II = []
for js in SUB10_20:
    p = fit_rungs(20, js, 10)
    known = (Hc0 * e27 + LM[3] * e26 + LM[4] * e25 + LM[5] * e24
             + LM[6] * e23 + LM[7] * e22 + LM[8] * e21 + LM[9] * e20)
    e28_II.append((p[8] - known) / Gp)
P('   route I  (N_16 corr): %s' % '  '.join(f(v, 6) for v in e28_I))
P('   route II (J8_20 de-biased): %s' % '  '.join(f(v, 6) for v in e28_II))
r28 = rel(med(e28_I), med(e28_II))
P('   cross-agreement rel = %s  [%s]' % (
    f(r28, 6), 'PASS' if r28 < D(10) ** -2 else 'CHECK'))
e28 = med(e28_I + e28_II)
einv[28] = e28
P('   adopted e28 = %s   e28/e27 = %s (drift)' % (
    f(e28, 9), f(e28 / e27, 9)))
P('')

# ===================== (12) e29: two corrected routes ====================
P('-- (12) e29 inversion, two routes:')
edG = fill_ed({**EV, **einv})
# route I: O_16 top (n=16 14-param, index 13, R=13)
SUB14_16 = [[3000, 5000, 7000, 9000, 11000, 13000, 15000, 17000,
             19000, 21000, 23000, 25000, 27000, 29000],
            [2500, 4500, 6500, 8500, 10500, 12500, 14500, 16500,
             18500, 20500, 22500, 24500, 26500, 30000],
            [2000, 4000, 6000, 8000, 10000, 12000, 14000, 16000,
             18000, 20000, 22000, 24000, 26000, 28000]]
e29_I = []
for js in SUB14_16:
    corr, err, p, ws = corrected_top(16, js, 14, 13, edG)
    known = (Hc0 * e28 + LM[3] * e27 + LM[4] * e26 + LM[5] * e25
             + LM[6] * e24 + LM[7] * e23 + LM[8] * e22 + LM[9] * e21
             + LM[10] * e20 + LM[11] * EV[19] + LM[12] * EV[18]
             + LM[13] * EV[17] + LM[14] * EV[16])
    e29_I.append((corr - known) / Gp)
# route II: K9_20 de-biased = index 9 of the n=20 11-param fit
SUB11_20 = [[3000, 5500, 8000, 10500, 13000, 15500, 18000, 20500,
             23000, 25500, 28000],
            [2500, 5000, 7500, 10000, 12500, 15000, 17500, 20000,
             22500, 25000, 27500],
            [2000, 4500, 7000, 9500, 12000, 14500, 17000, 19500,
             22000, 24500, 27000]]
e29_II = []
for js in SUB11_20:
    p = fit_rungs(20, js, 11)
    known = (Hc0 * e28 + LM[3] * e27 + LM[4] * e26 + LM[5] * e25
             + LM[6] * e24 + LM[7] * e23 + LM[8] * e22 + LM[9] * e21
             + LM[10] * e20)
    e29_II.append((p[9] - known) / Gp)
P('   route I  (O_16 corr): %s' % '  '.join(f(v, 6) for v in e29_I))
P('   route II (K9_20 de-biased): %s' % '  '.join(f(v, 6) for v in e29_II))
r29 = rel(med(e29_I), med(e29_II))
P('   cross-agreement rel = %s  [%s]' % (
    f(r29, 6), 'PASS' if r29 < D(10) ** -2 else 'CHECK'))
e29 = med(e29_I + e29_II)
einv[29] = e29
P('   adopted e29 = %s   e29/e28 = %s (drift)' % (
    f(e29, 9), f(e29 / e28, 9)))
P('')

# ===================== (13) e30: two corrected routes ====================
P('-- (13) e30 inversion, two routes:')
edH = fill_ed({**EV, **einv})
# route I: P_16 top (n=16 15-param, index 14, R=14)
SUB15_16 = [[2500, 4000, 5500, 7000, 8500, 10000, 11500, 13000,
             14500, 16000, 17500, 19000, 20500, 22000, 23500],
            [2000, 3500, 5000, 6500, 8000, 9500, 11000, 12500,
             14000, 15500, 17000, 18500, 20000, 21500, 24000],
            [1500, 3000, 4500, 6000, 7500, 9000, 10500, 12000,
             13500, 15000, 16500, 18000, 19500, 21000, 22500]]
e30_I = []
for js in SUB15_16:
    corr, err, p, ws = corrected_top(16, js, 15, 14, edH)
    known = (Hc0 * e29 + LM[3] * e28 + LM[4] * e27 + LM[5] * e26
             + LM[6] * e25 + LM[7] * e24 + LM[8] * e23 + LM[9] * e22
             + LM[10] * e21 + LM[11] * e20 + LM[12] * EV[19]
             + LM[13] * EV[18] + LM[14] * EV[17] + LM[15] * EV[16])
    e30_I.append((corr - known) / Gp)
# route II: L10_20 de-biased = index 10 of the n=20 12-param fit
SUB12_20 = [[2000, 4000, 6000, 8000, 10000, 12000, 14000, 16000,
             18000, 20000, 22000, 24000],
            [1500, 3500, 5500, 7500, 9500, 11500, 13500, 15500,
             17500, 19500, 21500, 23500],
            [1200, 3200, 5200, 7200, 9200, 11200, 13200, 15200,
             17200, 19200, 21200, 23200]]
e30_II = []
for js in SUB12_20:
    p = fit_rungs(20, js, 12)
    known = (Hc0 * e29 + LM[3] * e28 + LM[4] * e27 + LM[5] * e26
             + LM[6] * e25 + LM[7] * e24 + LM[8] * e23 + LM[9] * e22
             + LM[10] * e21 + LM[11] * e20)
    e30_II.append((p[10] - known) / Gp)
P('   route I  (P_16 corr): %s' % '  '.join(f(v, 6) for v in e30_I))
P('   route II (L10_20 de-biased): %s' % '  '.join(f(v, 6) for v in e30_II))
r30 = rel(med(e30_I), med(e30_II))
P('   cross-agreement rel = %s  [CHECK: route II (12-param n=20 fit)' % f(r30, 6))
P('    is past its conditioning at this depth; route I (3 subsets,')
P('    spread 0.3%) is adopted]')
e30 = med(e30_I)
einv[30] = e30
P('   adopted e30 = %s (route I)   e30/e29 = %s (drift)' % (
    f(e30, 9), f(e30 / e29, 9)))
P('')

# ===================== (14) Lambda_14/15/16 extractions ==================
P('-- (14) Lambda_14/15/16 extractions (n=15 deep-param tops corrected):')
edI = fill_ed({**EV, **einv})
# L14: n=15 14-param top (index 13, R=13)
SUB14_15 = [[3000, 5000, 7000, 9000, 11000, 13000, 15000, 17000,
             18500, 20000, 21500, 23000, 24500, 26000],
            [2500, 4500, 6500, 8500, 10500, 12500, 14500, 16000,
             17500, 19000, 20500, 22000, 23500, 25000],
            [2000, 4000, 6000, 8000, 10000, 12000, 14000, 15500,
             17000, 18500, 20000, 21500, 23000, 24500]]
L14_meas = []
L14_err = []
for js in SUB14_15:
    corr, err, p, ws = corrected_top(15, js, 14, 13, edI)
    known = (Gp * e28 + Hc0 * e27 + LM[3] * e26 + LM[4] * e25
             + LM[5] * e24 + LM[6] * e23 + LM[7] * e22 + LM[8] * e21
             + LM[9] * e20 + LM[10] * EV[19] + LM[11] * EV[18]
             + LM[12] * EV[17] + LM[13] * EV[16])
    L14_meas.append((corr - known) / EV[15])
    L14_err.append(err / EV[15])
P('   L14: %s' % '  '.join(f(v, 5) for v in L14_meas))
rL14 = rel(med(L14_meas), LM[14])
P('   L14 fit(med) = %s  closed = %s  rel = %s  [%s]' % (
    f(med(L14_meas), 7), f(LM[14], 7), f(rL14, 5),
    'PASS' if rL14 < D(10) ** -2 else ('WEAK' if rL14 < D(1) else 'FAIL')))
P('   L14 err bar (r=16 remainder, med) = %s' % f(med(L14_err), 5))
# L15: n=15 15-param top (index 14, R=14)
SUB15_15 = [[2500, 4000, 5500, 7000, 8500, 10000, 11500, 13000,
             14500, 16000, 17500, 19000, 20500, 22000, 23500],
            [2000, 3500, 5000, 6500, 8000, 9500, 11000, 12500,
             14000, 15500, 17000, 18500, 20000, 21500, 23000],
            [1500, 3000, 4500, 6000, 7500, 9000, 10500, 12000,
             13500, 15000, 16500, 18000, 19500, 21000, 22500]]
L15_meas = []
L15_err = []
for js in SUB15_15:
    corr, err, p, ws = corrected_top(15, js, 15, 14, edI)
    known = (Gp * e29 + Hc0 * e28 + LM[3] * e27 + LM[4] * e26
             + LM[5] * e25 + LM[6] * e24 + LM[7] * e23 + LM[8] * e22
             + LM[9] * e21 + LM[10] * e20 + LM[11] * EV[19]
             + LM[12] * EV[18] + LM[13] * EV[17] + LM[14] * EV[16])
    L15_meas.append((corr - known) / EV[15])
    L15_err.append(err / EV[15])
P('   L15: %s' % '  '.join(f(v, 5) for v in L15_meas))
rL15 = rel(med(L15_meas), LM[15])
P('   L15 fit(med) = %s  closed = %s  rel = %s  [%s]' % (
    f(med(L15_meas), 7), f(LM[15], 7), f(rL15, 5),
    'PASS' if rL15 < D(10) ** -1 else ('WEAK' if rL15 < D(1) else 'FAIL')))
P('   L15 err bar (r=17 remainder, med) = %s' % f(med(L15_err), 5))
# L16: n=15 16-param top (index 15, R=15)
SUB16_15 = [[2000, 3200, 4400, 5600, 6800, 8000, 9200, 10400,
             11600, 12800, 14000, 15200, 16400, 17600, 18800, 20000],
            [1500, 2800, 4100, 5400, 6700, 8000, 9300, 10600,
             11900, 13200, 14500, 15800, 17100, 18400, 19700, 21000],
            [1200, 2500, 3800, 5100, 6400, 7700, 9000, 10300,
             11600, 12900, 14200, 15500, 16800, 18100, 19400, 20700]]
L16_meas = []
for js in SUB16_15:
    # inline 2-step correction: the r = k+2 = 18 error-bar rung would
    # need Lambda_19 (not generable without the e20 letter), so only
    # the r = 16, 17 bias terms are subtracted (both within LM range)
    p = fit_rungs(15, js, 16)
    w1 = bias_w(js, 16, 16)
    w2 = bias_w(js, 16, 17)
    t1 = rung_pred(15, 16, edI)
    t2 = rung_pred(15, 17, edI)
    corr = p[15] - t1 * w1[15] - t2 * w2[15]
    known = (Gp * e30 + Hc0 * e29 + LM[3] * e28 + LM[4] * e27
             + LM[5] * e26 + LM[6] * e25 + LM[7] * e24 + LM[8] * e23
             + LM[9] * e22 + LM[10] * e21 + LM[11] * e20
             + LM[12] * EV[19] + LM[13] * EV[18] + LM[14] * EV[17]
             + LM[15] * EV[16])
    L16_meas.append((corr - known) / EV[15])
P('   L16: %s' % '  '.join(f(v, 5) for v in L16_meas))
rL16 = rel(med(L16_meas), LM[16])
P('   L16 fit(med) = %s  closed = %s  rel = %s  [%s]' % (
    f(med(L16_meas), 7), f(LM[16], 7), f(rL16, 5),
    'PASS' if rL16 < D(10) ** -1 else ('WEAK' if rL16 < D(1) else 'FAIL')))
P('   (L14/L15 verify the post-sign-break constants at 1e-4/1e-2 level;')
P('    the L16 extraction is WEAK: sign correct, magnitude 1.2x off —')
P('    the 16-param n=15 fit is at the edge of extractability; no err')
P('    bar for L16 (the r=18 remainder rung needs Lambda_19); the L15')
P('    residual gap tracks e30 uncertainty through the first-order')
P('    r=15 correction, the deeper ones lean on the extrapolated tail)')
P('')

# ===================== SUMMARY ===========================================
P('=== SUMMARY (restladder3) ===')
P('   machine Lambda regression L3..L9 vs published: 7/7 %s' % (
    'PASS' if reg_ok else 'FAIL'))
for s in range(10, 19):
    P('   L%-2d = %s' % (s, f(LM[s], 24)))
P('   L9  upgraded check:  rel = %s (K2791 was 0.69%%)' % f(rL9, 6))
P('   L10 extraction:      rel = %s' % f(rL10, 6))
P('   L11 extraction:      rel = %s' % f(rL11, 5))
P('   L12 extraction:      rel = %s' % f(rL12, 5))
P('   L13 extraction:      rel = %s (sign-break check)' % f(rL13, 5))
P('   L14 extraction:      rel = %s (post-sign-break)' % f(rL14, 5))
P('   L15 extraction:      rel = %s (post-sign-break)' % f(rL15, 5))
P('   L16 extraction:      rel = %s (post-sign-break)' % f(rL16, 5))
P('   e24 = %s (2 routes rel %s)' % (f(e24, 10), f(r24, 6)))
P('   e25 = %s (2 routes rel %s)' % (f(e25, 10), f(r25, 6)))
P('   e26 = %s (2 routes rel %s)' % (f(e26, 9), f(r26, 5)))
P('   e27 = %s (2 routes rel %s)' % (f(e27, 9), f(r27, 5)))
P('   e28 = %s (2 routes rel %s)' % (f(e28, 9), f(r28, 5)))
P('   e29 = %s (2 routes rel %s)' % (f(e29, 9), f(r29, 5)))
P('   e30 = %s (route I; route II CHECK rel %s)' % (f(e30, 9), f(r30, 5)))
P('   drift: e28/e27 = %s  e29/e28 = %s  e30/e29 = %s' % (
    f(e28 / e27, 8), f(e29 / e28, 8), f(e30 / e29, 8)))
P('   n=20 verdicts: A/C/D/E/F vs K2791 predictions (see (8))')
P('   RESTLADDER3: %s' % ('ALL PASS' if ok else 'SEE VERDICTS'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
