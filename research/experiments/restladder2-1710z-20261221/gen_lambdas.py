#!/usr/bin/env python3
"""gen_lambdas.py (K2792): machine generation of the T_lo_x letter
coefficients Lambda_3..Lambda_18 at prec130.

Lambda_s is the coefficient of j^-s in T_lo_x(j, x*(j)) with
x* = c0 + d, d = sum_k d_k j^-k, d_1 = -gamma, d_2 = -delta,
d_k = -e_{k+1} (k >= 3).  Taylor-expanding each letter X_p(c0 + d):

  Lambda_s = sum_{p=2..s} sum_{r-multisets M, weight(M) = s-p}
             X_p^{(r+1)}(c0) * prod_{w in M}(-e_w) / prod m_i!

where the r+1 RULE gives the (r+1)-st letter derivative for an
r-factor multiset (T_lo_x is already one c-derivative of T_lo), the
divisor runs over equal-weight multiplicities m_i ({1,1}->2!,
{1,2}->1, {1,1,1}->3!), letters are G,H,K,L,M,N,P,Q,R,S,T,U,V,W,X,Y,
Z,J at positions p = 1..18 (X_p degree p in b -> X_p^{(r+1)} = 0 for
r+1 > p), and e_1 = gamma, e_2 = delta, e_w = crossing constant of
weight w (e19 kit closed forms).  All needed letter derivatives
(S^(9), T^(8), U^(7), V^(6), W^(5), X^(4), Y^(3), Z'', J' and every
lower order) already exist in the e19 kit namespace.

Regression vs the published Lambda_3..Lambda_9 closed forms (K2789 /
K2791) validates the machine; Lambda_10..Lambda_18 are new.
Determinism: pure Decimal, no randomness -> byte-exact reruns.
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
assert SRC is not None, 'e19nineteenth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
             .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
             .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
EV = {k: ns['E%d' % k] for k in range(4, 20)}

# published Lambda_3..Lambda_9 (K2791 closed forms)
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

LET = {1: 'G', 2: 'H', 3: 'K', 4: 'L', 5: 'M', 6: 'N', 7: 'P', 8: 'Q',
       9: 'R', 10: 'S', 11: 'T', 12: 'U', 13: 'V', 14: 'W', 15: 'X',
       16: 'Y', 17: 'Z', 18: 'J'}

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
for s in range(3, 19):
    LM[s] = lambda_machine(s)

def rel(a, b):
    return abs(a - b) / abs(b)

def f(x, d=12):
    return ('%.*f' % (d, float(x)))

out = []
P = out.append
P('=== gen_lambdas (K2792): T_lo_x letter coefficients L3..L18 ===')
P('')
P('-- regression vs published Lambda_3..Lambda_9 (K2789/K2791):')
ok = True
for s in range(3, 10):
    r = rel(LM[s], PUB[s])
    tag = 'PASS' if r < D(10) ** -24 else 'FAIL'
    if tag == 'FAIL':
        ok = False
    dd = 6 if s == 3 else 30
    P('   L%-2d machine = %s  pub = %s  [%s]' % (
        s, f(LM[s], dd), f(PUB[s], dd), tag))
P('   machine regression: 7/7 %s' % ('PASS' if ok else 'FAIL'))
P('')
P('-- machine constants Lambda_3..Lambda_18 (prec130):')
for s in range(3, 19):
    P('   L%-2d = %s' % (s, f(LM[s], 30)))
P('')
P('-- series structure:')
signs = ['-' if LM[s] < 0 else '+' for s in range(3, 19)]
P('   signs (L3..L18): %s' % ' '.join(signs))
P('   |L| ratios: %s' % ' '.join(
    f(abs(LM[s + 1] / LM[s]), 4) for s in range(3, 18)))
P('   [sign alternation L3..L12 (10 consecutive) BREAKS at L13:')
P('    L12 = +3.229 and L13 = +1.542 are BOTH positive; |L| ratio')
P('    peaks at L6/L5 = 1.5559, dips below 1 at L12/L11 = 0.8672 and')
P('    L13/L12 = 0.4774, then grows ~2.5-3.7x/step for s >= 14')
P('    (factorial-like) — observation]')
P('')

import sys
sys.stdout.write('\n'.join(out) + '\n')
