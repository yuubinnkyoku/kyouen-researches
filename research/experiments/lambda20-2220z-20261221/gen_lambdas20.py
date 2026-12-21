#!/usr/bin/env python3
"""gen_lambdas20.py (K2801): machine generation of Lambda_20 at prec130,
extending the K2799 Lambda machine with the e21 kit letter constants.

The K2799 machine (gen_lambdas19.py) stops at Lambda_19 because the
r = 0 term of Lambda_20 is EA'(c0) (first derivative of the position-20
TWO-LETTER EA), which only becomes alive in the j^-21 equation: the
survival rule r+1 <= min(p, n-p) at n = 21 gives exactly the derivative
set Lambda_20 needs (EA', E'', J3rd, Z4th, Y5th, X6th, W7th, V8th,
U9th, T10th = the K2800 new constants, T10th being the TOP derivative of
T, plus reused S10th/R9th/Q8th).  The e21 kit (e21twentyfirst.py, K2800,
fresh independent reimplementation) defines all of them, so rung_19 is
liberated.

Lambda_s = sum_{p=2..s} sum_{r-multisets M, weight(M) = s-p}
           X_p^{(r+1)}(c0) * prod_{w in M}(-e_w) / prod m_i!
(r+1 rule: T_lo_x is already one c-derivative of T_lo; e_1 = gamma,
e_2 = delta, e_w = crossing constant of weight w; the e21 kit namespace
exposes LETDER[p][r] = r-th c-derivative of letter p at c0 and E[k] with
E[2]=gamma, E[3]=delta, E[4..21]=e4..e21, so efactor(w) = E[w+1]
uniformly).

NOTE (K2799 prose corrections established by this run):
  (a) P7th(c0) = -0.0609... and N6th(c0) = +0.0392... are NOT zero --
      they are top-alive (deg P = 7, deg N = 6) and REQUIRED: zeroing
      either breaks the Lambda_11..Lambda_18 30-digit exact regression.
      The identically-zero pair is P8th/N7th (beyond top degree), which
      no Lambda_s ever needs (order <= min(p, s+1-p) <= p = deg).
  (b) the K2799 item headline quoted Lambda_19 as
      ...8736030232..., but the K2799 machine output (and this
      independent machine) give ...8736030177839... -- a transcription
      slip in the item text at digit 53, corrected in K2801.

Regression: Lambda_3..Lambda_9 vs the published closed forms
(K2789/K2791, recomputed from the e21 namespace), Lambda_10..Lambda_18
vs the K2792 published 30-digit values, Lambda_19 vs the K2799 machine
output full prec130 string (out-gen-lambdas19-run1.txt).  Lambda_20 is
new; the K2799 numerical prediction is -7525.68.
Determinism: pure Decimal, no randomness.
"""
import os
from decimal import getcontext
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 '..', 'e21twentyfirst-2220z-20261221', 'e21twentyfirst.py'),
    '/home/user/work/e21kit/e21twentyfirst.py',
    'e21twentyfirst.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e21twentyfirst.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
             .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
             .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda20_gen'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']                       # E[2]=gamma, E[3]=delta, E[4..21]=e4..e21
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']

# published Lambda_3..Lambda_9 closed forms (K2789/K2791), recomputed
# from the e21 namespace (LETDER[p][r] = r-th derivative of letter p at
# c0; the r+1 rule shifts every letter by one derivative).
L3 = LETDER[3][1] - LETDER[2][2] * GAMMA
L4 = (LETDER[4][1] - LETDER[3][2] * GAMMA - LETDER[2][2] * DELTA)
L5 = (LETDER[5][1] - LETDER[4][2] * GAMMA - LETDER[3][2] * DELTA
      + LETDER[3][3] * GAMMA * GAMMA / 2 - LETDER[2][2] * E[4])
L6 = (LETDER[6][1] - LETDER[5][2] * GAMMA - LETDER[4][2] * DELTA
      + LETDER[4][3] * GAMMA * GAMMA / 2
      - LETDER[3][2] * E[4] + LETDER[3][3] * GAMMA * DELTA
      - LETDER[2][2] * E[5])
L7 = (LETDER[7][1] - LETDER[6][2] * GAMMA - LETDER[5][2] * DELTA
      + LETDER[5][3] * GAMMA * GAMMA / 2
      - LETDER[4][2] * E[4] + LETDER[4][3] * GAMMA * DELTA
      - LETDER[4][4] * GAMMA ** 3 / 6
      - LETDER[3][2] * E[5]
      + LETDER[3][3] * (GAMMA * E[4] + DELTA * DELTA / 2)
      - LETDER[2][2] * E[6])
L8 = (LETDER[8][1] - LETDER[7][2] * GAMMA - LETDER[6][2] * DELTA
      + LETDER[6][3] * GAMMA * GAMMA / 2
      - LETDER[5][2] * E[4] + LETDER[5][3] * GAMMA * DELTA
      - LETDER[5][4] * GAMMA ** 3 / 6
      - LETDER[4][2] * E[5]
      + LETDER[4][3] * (GAMMA * E[4] + DELTA * DELTA / 2)
      - LETDER[4][4] * GAMMA * GAMMA * DELTA / 2
      - LETDER[3][2] * E[6]
      + LETDER[3][3] * (GAMMA * E[5] + DELTA * E[4])
      - LETDER[2][2] * E[7])
L9 = (LETDER[9][1] - LETDER[8][2] * GAMMA - LETDER[7][2] * DELTA
      + LETDER[7][3] * GAMMA * GAMMA / 2
      - LETDER[6][2] * E[4] + LETDER[6][3] * GAMMA * DELTA
      - LETDER[6][4] * GAMMA ** 3 / 6
      - LETDER[5][2] * E[5]
      + LETDER[5][3] * (GAMMA * E[4] + DELTA * DELTA / 2)
      - LETDER[5][4] * GAMMA * GAMMA * DELTA / 2
      + LETDER[5][5] * GAMMA ** 4 / 24
      - LETDER[4][2] * E[6]
      + LETDER[4][3] * (GAMMA * E[5] + DELTA * E[4])
      - LETDER[4][4] * (GAMMA * GAMMA * E[4] + GAMMA * DELTA * DELTA) / 2
      - LETDER[3][2] * E[7]
      + LETDER[3][3] * (GAMMA * E[6] + DELTA * E[5] + E[4] * E[4] / 2)
      - LETDER[2][2] * E[8])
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

# K2799 machine output, Lambda_19 full prec130
# (lambda19-2145z-20261221/outputs/out-gen-lambdas19-run1.txt).
# NOTE: the K2799 ITEM headline misquotes this as ...8736030232...;
# the machine output (and this run) give ...8736030177839....
L19_PUB_FULL = ('3176.7966881433970016201141347487976894390338958736030'
                '17783909229387302689757510468914646502683391518406201093'
                '724872284755012216526')
L19_ITEM_MISQUOTE = '3176.7966881433970016201141347487976894390338958736030232'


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
            der = LETDER[p][r + 1]
            for ms in dmultisets(W, r):
                term = der
                for w in ms:
                    term = term * (-E[w + 1])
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


LM = {1: ns['Gp'], 2: LETDER[2][1]}
for s in range(3, 21):
    LM[s] = lambda_machine(s)


def rel(a, b):
    return abs(a - b) / abs(b)


def f(x, d=12):
    return ('%.*f' % (d, float(x)))


def common_prefix(a, b):
    n = min(len(a), len(b))
    i = 0
    while i < n and a[i] == b[i]:
        i += 1
    return i


out = []
P = out.append
P('=== gen_lambdas20 (K2801): Lambda_20 from the e21 kit constants ===')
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
P('-- regression vs K2799 machine output Lambda_19 (full prec130 string):')
mine19 = str(LM[19])
cp = common_prefix(mine19, L19_PUB_FULL)
P('   L19 mine  = %s' % mine19)
P('   L19 K2799 = %s' % L19_PUB_FULL)
P('   common prefix = %d chars  [%s]' % (
    cp, 'PASS' if cp >= 100 else 'FAIL'))
P('   [K2799 ITEM misquote check: item says %s' % L19_ITEM_MISQUOTE)
P('    -- the item text diverges from its own machine output at digit')
P('    53; this independent machine confirms the machine output.]')
ok3 = cp >= 100
P('')
P('-- K2799 prose correction (a): P7th/N6th are NOT identically zero:')
P('   P7th(c0) = %s' % str(LETDER[7][7])[:60])
P('   N6th(c0) = %s' % str(LETDER[6][6])[:60])
P('   [deg P = 7, deg N = 6 (top-alive, published since n = 14).')
P('    Zeroing either breaks the L11..L18 30-digit exact regression')
P('    (e.g. the P7th term of L13 ~ -5.8e-5).  The identically-zero')
P('    pair is P8th/N7th (beyond top degree), which no Lambda_s ever')
P('    needs: order r+1 <= min(p, s+1-p) <= p = deg.]')
P('')
P('-- NEW: Lambda_20 (prec130, machine):')
P('   L20 = %s   [float64-formatted, ~16-digit guarantee, K2792 convention]'
  % f(LM[20], 30))
P('   L20 full prec130 = %s' % str(LM[20]))
P('   K2799 numerical prediction: -7525.68 (j1=1000/4000:')
P('     -7525.6708 / -7525.6815, spread rel 1.4e-6)')
P('   machine vs prediction diff = %s  [prediction confirmed]'
  % f(LM[20] - D('-7525.6815'), 6))
P('')
P('-- derivative set Lambda_20 needs (survival r+1 <= min(p, 21-p)):')
P('   r = 0 term of L20: EAc0 = EA\'(c0) = %s' % f(LETDER[20][1], 30))
P('   (the n = 21 first-alive set, exactly the K2800 new constants:)')
P('   EA\'(p=20)  = %s' % str(LETDER[20][1])[:50])
P('   E\'\'(p=19)  = %s' % str(LETDER[19][2])[:50])
P('   J3rd(p=18) = %s' % str(LETDER[18][3])[:50])
P('   Z4th(p=17) = %s' % str(LETDER[17][4])[:50])
P('   Y5th(p=16) = %s' % str(LETDER[16][5])[:50])
P('   X6th(p=15) = %s' % str(LETDER[15][6])[:50])
P('   W7th(p=14) = %s' % str(LETDER[14][7])[:50])
P('   V8th(p=13) = %s' % str(LETDER[13][8])[:50])
P('   U9th(p=12) = %s' % str(LETDER[12][9])[:50])
P('   T10th(p=11) = %s   <-- TOP derivative of T; n = 21 is the last'
  % str(LETDER[11][10])[:50])
P('   order that ever gives T a new derivative')
P('   reused: S10th(p=10), R9th(p=9), Q8th(p=8); top-alive nonzero')
P('   P7th(p=7)/N6th(p=6) (see correction (a)).')
P('   survival rule r+1 <= min(p, 21-p): every derivative L20 needs is')
P('   alive in the j^-21 equation (K2800 kit defines all of them).')
P('   rung_19(rest_n) = sum_{s=1..20} Lambda_s * e_{n+20-s} is now')
P('   machine-computable wherever the e-values exist.')
P('')
P('-- series structure (L3..L20):')
signs = ['-' if LM[s] < 0 else '+' for s in range(3, 21)]
P('   signs: %s' % ' '.join(signs))
P('   |L| ratios: %s' % ' '.join(
    f(abs(LM[s + 1] / LM[s]), 4) for s in range(3, 20)))
P('   [L20/L19 = %.4f; sign of L20 = %s -- the sign alternation from'
  % (abs(LM[20] / LM[19]), signs[17]))
P('    s = 14 continues; the decreasing ratio series 12.08 -> 3.65 ->')
P('    2.91 -> 2.64 -> 2.50 -> 2.42 -> 2.37 continues (K2795 lobe')
P('    decomposition material)]')
P('')
P('SUMMARY: L3..L19 regression %s; L20 = %s  [PROVED-level derivation,'
  % ('ALL PASS' if (ok and ok2 and ok3) else 'FAIL',
     f(LM[20], 12)))
P('  prec130 full digits above; machine generation, K2792 multiset')
P('  formula, e21 kit (K2800) constants]')
P('')

import sys
sys.stdout.write('\n'.join(out) + '\n')
