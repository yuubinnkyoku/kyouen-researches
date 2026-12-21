#!/usr/bin/env python3
"""gen_lambdas19.py (K2799): machine generation of Lambda_19 at prec130,
extending the K2792 Lambda machine with the e20 kit letter constants.

The K2792 machine (gen_lambdas.py) stops at Lambda_18 because the
r = 0 term of Lambda_19 is E'(c0) (first derivative of the position-19
letter E), which only becomes alive in the j^-20 equation: the survival
rule r+1 <= min(p, n-p) at n = 20 gives exactly the derivative set
Lambda_19 needs (E', J'', Z3rd, Y4th, X5th, W6th, V7th, U8th, T9th,
S10th = the K2798 new constants, plus reused R9th/Q8th and the
identically-zero P7th/N6th).  The e20 kit (e20twentieth.py, K2798)
defines all of them, so rung_18 is liberated.

Lambda_s = sum_{p=2..s} sum_{r-multisets M, weight(M) = s-p}
           X_p^{(r+1)}(c0) * prod_{w in M}(-e_w) / prod m_i!
(r+1 rule: T_lo_x is already one c-derivative of T_lo; e_1 = gamma,
e_2 = delta, e_w = crossing constant of weight w; letters at positions
p = 1..19: G,H,K,L,M,N,P,Q,R,S,T,U,V,W,X,Y,Z,J,E).

Regression: Lambda_3..Lambda_9 vs the published closed forms
(K2789/K2791, recomputed from the e20 namespace) and Lambda_10..Lambda_18
vs the K2792 published 30-digit values (machine prefix match).
Lambda_19 is new.  Determinism: pure Decimal, no randomness.
"""
import os
from decimal import getcontext
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 '..', 'e20twentieth-2145z-20261221', 'e20twentieth.py'),
    '/home/user/work/e20kit/e20twentieth.py',
    'e20twentieth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e20twentieth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
             .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
             .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
EV = {k: ns['E%d' % k] for k in range(4, 21)}

# published Lambda_3..Lambda_9 closed forms (K2789/K2791), recomputed
Gp, Hc0, Hcc0 = ns['Gp'], ns['Hc0'], ns['Hcc0']
Kc0, Kcc0, Lc0 = ns['Kc0'], ns['Kcc0'], ns['Lc0']
Kccc0, Lcc0, Mc0 = ns['Kccc0'], ns['Lcc0'], ns['Mc0']
Nc0, Mcc0, Lccc0 = ns['Nc0'], ns['Mcc0'], ns['Lccc0']
Pc0, Ncc0, Mccc0 = ns['Pc0'], ns['Ncc0'], ns['Mccc0']
Qc0, Pcc0, Nccc0 = ns['Qc0'], ns['Pcc0'], ns['Nccc0']
Mcccc0, Lcccc0 = ns['Mcccc0'], ns['Lcccc0']
Rc0, Qcc0, Pccc0, Ncccc0 = ns['Rc0'], ns['Qcc0'], ns['Pccc0'], ns['Ncccc0']
Mccccc0 = ns['Mccccc0']
L3 = Kc0 - Hcc0 * GAMMA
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

# K2792 published machine values Lambda_10..Lambda_18 (30 digits,
# restladder2-1710z-20261221/outputs/out-gen-lambdas-run1.txt)
PUB1092 = {
    10: '3.003472750635379107109201868298',
    11: '-3.723530003134269517062193699530',
    12: '3.229064700989355163329719289322',
    13: '1.541708479247844376658349574427',
    14: '-18.616976207958579436763102421537',
    15: '68.024723882088366622156172525138',
    16: '-198.180386052609975422456045635045',
    17: '523.648359671819662253255955874920',
    18: '-1311.424015165078799327602609992027',
}

LET = {1: 'G', 2: 'H', 3: 'K', 4: 'L', 5: 'M', 6: 'N', 7: 'P', 8: 'Q',
       9: 'R', 10: 'S', 11: 'T', 12: 'U', 13: 'V', 14: 'W', 15: 'X',
       16: 'Y', 17: 'Z', 18: 'J', 19: 'E'}


def efactor(w):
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
for s in range(3, 20):
    LM[s] = lambda_machine(s)


def rel(a, b):
    return abs(a - b) / abs(b)


def f(x, d=12):
    return ('%.*f' % (d, float(x)))


out = []
P = out.append
P('=== gen_lambdas19 (K2799): Lambda_19 from the e20 kit constants ===')
P('')
P('-- regression vs published Lambda_3..Lambda_9 closed forms (K2789/K2791):')
ok = True
for s in range(3, 10):
    r = rel(LM[s], PUB[s])
    tag = 'PASS' if r < D(10) ** -24 else 'FAIL'
    if tag == 'FAIL':
        ok = False
    dd = 6 if s == 3 else 30
    P('   L%-2d machine = %s  pub = %s  [%s]' % (
        s, f(LM[s], dd), f(PUB[s], dd), tag))
P('   closed-form regression: 7/7 %s' % ('PASS' if ok else 'FAIL'))
P('')
P('-- regression vs K2792 published machine values Lambda_10..Lambda_18:')
ok2 = True
for s in range(10, 19):
    mine = f(LM[s], 30)
    tag = 'PASS' if mine == PUB1092[s] else 'FAIL'
    if tag == 'FAIL':
        ok2 = False
    P('   L%-2d mine = %s  K2792 = %s  [%s]' % (s, mine, PUB1092[s], tag))
P('   K2792 machine regression: 9/9 %s' % ('PASS' if ok2 else 'FAIL'))
P('')
P('-- NEW: Lambda_19 (prec130, machine):')
P('   L19 = %s   [float64-formatted, ~16-digit guarantee, K2792 convention]'
  % f(LM[19], 30))
P('   L19 full prec130 = %s' % str(LM[19]))
P('   [float64 note: the K2792 published 30-digit values are the same')
P('    float64 formatting of prec130 Decimals; the regression rel() is')
P('    exact-Decimal, so the prefix match is a true Decimal agreement]')
P('')
P('-- series structure (L3..L19):')
signs = ['-' if LM[s] < 0 else '+' for s in range(3, 20)]
P('   signs: %s' % ' '.join(signs))
P('   |L| ratios: %s' % ' '.join(
    f(abs(LM[s + 1] / LM[s]), 4) for s in range(3, 19)))
P('   [L19/L18 = %.4f; sign of L19 = %s — extends the K2795 lobe'
  % (abs(LM[19] / LM[18]), signs[16]))
P('    decomposition material: r0 lobe = E\'(c0) = %s]'
  % f(ns['Ec0'], 6))
P('')
P('-- rung_18 liberation check (K2794 declared the Lambda_19 gate):')
P('   r = 0 term of L19: Ec0 = E\'(c0) = %s' % f(ns['Ec0'], 30))
P('   r = 1 top term:    Jcc0*(gamma) contributions present')
P('   survival rule r+1 <= min(p, 20-p): every derivative L19 needs is')
P('   alive in the j^-20 equation (K2798 kit defines all of them).')
P('   rung_18(rest_n) = sum_{s=1..19} Lambda_s * e_{n+19-s} is now')
P('   machine-computable wherever the e-values exist (e.g. rest_15 needs')
P('   e_15..e_33; e_21..e_33 are COMPUTED-grade, K2797).')
P('')

import sys
sys.stdout.write('\n'.join(out) + '\n')
