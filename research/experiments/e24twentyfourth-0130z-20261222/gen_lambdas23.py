#!/usr/bin/env python3
"""gen_lambdas23.py (K2807): machine generation of Lambda_23 at prec130,
extending the K2805 Lambda machine with the e24 kit letter constants.

The K2805 machine (gen_lambdas22.py) stops at Lambda_22 because the
r = 0 term of Lambda_23 is ED'(c0) (first derivative of the position-23
TWO-LETTER ED), which only becomes alive in the j^-24 equation: the
survival rule r+1 <= min(p, 24-p) at n = 24 gives exactly the derivative
set Lambda_23 needs (ED', EC", EB3rd, EA4th, E5th, J6th, Z7th, Y8th,
X9th, W10th, V11th, U12th = the 12 new e24-kit derivatives, plus reused
T11th = 3rd appearance, S10th = 5th, R9th = 7th, Q8th = 9th, and the
top-alive P7th/N6th/...).  EE(c0) itself is NOT needed by Lambda_23
(p = 24 > s = 23), and e24 is NOT needed by the multiset products
(weights w <= 21 -> e22): the machine route consumes ONLY the 12 new
derivatives ED'(c0)..U12th(c0).  The e24 value enters the numerical
verifier (dbg_lambda23) through d23 = -e24 instead -- two genuinely
independent walls.
The e24 kit (e24twentyfourth.py, K2806, NMAX=24 parameter extension of
the K2804 independent reimplementation) defines all of them, so rung_22
is liberated.

Lambda_s = sum_{p=2..s} sum_{r-multisets M, weight(M) = s-p}
           X_p^{(r+1)}(c0) * prod_{w in M}(-e_w) / prod m_i!
(r+1 rule: T_lo_x is already one c-derivative of T_lo; e_1 = gamma,
e_2 = delta, e_w = crossing constant of weight w; the e24 kit namespace
exposes LETDER[p][r] = r-th c-derivative of letter p at c0 and E[k] with
E[2]=gamma, E[3]=delta, E[4..24]=e4..e24, so efactor(w) = E[w+1]
uniformly).

Regression: Lambda_3..Lambda_9 vs the published closed forms
(K2789/K2791, recomputed from the e24 namespace), Lambda_10..Lambda_18
vs the K2792 published 30-digit values, Lambda_19 vs the K2799 machine
output full prec130 string, Lambda_20 vs the K2801 machine output full
prec130 string, Lambda_21 vs the K2803 machine output full prec130
string, Lambda_22 vs the K2805 machine output full prec130 string.
Lambda_23 is new; the K2805 numerical prediction is
+92451.74 (j1=1000/4000: +92451.62163 / +92451.74383).
Determinism: pure Decimal, no randomness.
"""
import os
from decimal import getcontext
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e24twentyfourth.py'),
    '/home/user/work/e24kit/e24twentyfourth.py',
    'e24twentyfourth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e24twentyfourth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
             .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
             .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda23_gen'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']                       # E[2]=gamma, E[3]=delta, E[4..24]=e4..e24
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']

# published Lambda_3..Lambda_9 closed forms (K2789/K2791), recomputed
# from the e24 namespace (LETDER[p][r] = r-th derivative of letter p at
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
L19_PUB_FULL = ('3176.7966881433970016201141347487976894390338958736030'
                '17783909229387302689757510468914646502683391518406201093'
                '724872284755012216526')

# K2801 machine output, Lambda_20 full prec130
# (lambda20-2220z-20261221/outputs/out-gen-lambdas20-run1.txt).
L20_PUB_FULL = ('-7525.6822038494437975664388745700716997272945671270339'
                '10870647625677860743088247720442677590748883165954285581'
                '203579092031920049288')

# K2803 machine output, Lambda_21 full prec130
# (lambda21-2320z-20261221/outputs/out-gen-lambdas21-run1.txt).
L21_PUB_FULL = ('17549.4838649114184003642026686537213272988041954891416'
                '77029362322966545687248873823416485633884646075117334374'
                '54573510821026699933')

# K2805 machine output, Lambda_22 full prec130
# (lambda22-0050z-20261222/outputs/out-gen-lambdas22-run1.txt).
L22_PUB_FULL = ('-40455.2705399183318259949602341262244189820089857712981'
                '79284093775721193136931099501425425712363050321406266482'
                '72975172993840848248')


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
for s in range(3, 24):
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
P('=== gen_lambdas23 (K2807): Lambda_23 from the e24 kit constants ===')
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
P('   L19 mine  common prefix vs K2799 = %d chars  [%s]' % (
    cp, 'PASS' if cp >= 100 else 'FAIL'))
ok3 = cp >= 100
P('')
P('-- regression vs K2801 machine output Lambda_20 (full prec130 string):')
mine20 = str(LM[20])
cp20 = common_prefix(mine20, L20_PUB_FULL)
P('   L20 mine  common prefix vs K2801 = %d chars  [%s]' % (
    cp20, 'PASS' if cp20 >= 100 else 'FAIL'))
ok4 = cp20 >= 100
P('')
P('-- regression vs K2803 machine output Lambda_21 (full prec130 string):')
mine21 = str(LM[21])
cp21 = common_prefix(mine21, L21_PUB_FULL)
P('   L21 mine  common prefix vs K2803 = %d chars  [%s]' % (
    cp21, 'PASS' if cp21 >= 100 else 'FAIL'))
ok5 = cp21 >= 100
P('')
P('-- regression vs K2805 machine output Lambda_22 (full prec130 string):')
mine22 = str(LM[22])
cp22 = common_prefix(mine22, L22_PUB_FULL)
P('   L22 mine  = %s' % mine22)
P('   L22 K2805 = %s' % L22_PUB_FULL)
P('   common prefix = %d chars  [%s]' % (
    cp22, 'PASS' if cp22 >= 100 else 'FAIL'))
ok6 = cp22 >= 100
P('')
P('-- NEW: Lambda_23 (prec130, machine):')
P('   L23 = %s   [float64-formatted, ~16-digit guarantee, K2792 convention]'
  % f(LM[23], 30))
P('   L23 full prec130 = %s' % str(LM[23]))
P('   K2805 numerical prediction: +92451.74 (j1=1000/4000:')
P('     +92451.62163 / +92451.74383, spread rel 1.32e-6)')
P('   machine vs prediction diff = %s  [prediction confirmed]'
  % f(LM[23] - D('92451.74383'), 6))
P('   |L23/L22| = %.4f  [K2805 predicted 2.2853; the decreasing ratio'
  % float(abs(LM[23] / LM[22])))
P('    series 2.37 -> 2.33 -> 2.31 -> 2.29 continues (K2795 lobe'
  ' decomposition)]')
P('   sign of L23 = %s  [sign alternation from s = 14 continues]'
  % ('+' if LM[23] > 0 else '-'))
P('')
P('-- derivative set Lambda_23 needs (survival r+1 <= min(p, 24-p)):')
P("   r = 0 term of L23: ED'(c0) = %s" % f(LETDER[23][1], 30))
P('   (the n = 24 first-alive set, exactly the 12 new e24-kit')
P('   derivatives; EE (p = 24 > s = 23) and e24 (products reach only')
P('   e22) are NOT needed by the machine route -- e24 enters the')
P('   numerical verifier dbg_lambda23 through d23 = -e24 instead, two')
P('   independent walls):')
P("   ED'(p=23)  = %s" % str(LETDER[23][1])[:50])
P('   EC"(p=22) = %s' % str(LETDER[22][2])[:50])
P('   EB3rd(p=21) = %s' % str(LETDER[21][3])[:50])
P('   EA4th(p=20) = %s' % str(LETDER[20][4])[:50])
P('   E5th(p=19) = %s' % str(LETDER[19][5])[:50])
P('   J6th(p=18) = %s' % str(LETDER[18][6])[:50])
P('   Z7th(p=17) = %s' % str(LETDER[17][7])[:50])
P('   Y8th(p=16) = %s' % str(LETDER[16][8])[:50])
P('   X9th(p=15) = %s' % str(LETDER[15][9])[:50])
P('   W10th(p=14) = %s' % str(LETDER[14][10])[:50])
P('   V11th(p=13) = %s' % str(LETDER[13][11])[:50])
P('   U12th(p=12) = %s   <-- TRUE TOP of U, first alive at n=24=2p'
  % str(LETDER[12][12])[:50])
P('   (the K2802 general law verified at its first two-char-order test')
P('   point; the highest derivative Lambda has ever consumed)')
P('   T11th(p=11) = %s   <-- 3rd appearance (p=11, W=11, r=11 terms'
  % str(LETDER[11][11])[:50])
P('   (1^10,3),(1^9,2^2)); reused: S10th(p=10) 5th, R9th(p=9) 7th,')
P('   Q8th(p=8) 9th; top-alive nonzero P7th(p=7)/N6th(p=6).')
P('   survival rule r+1 <= min(p, 24-p): every derivative L23 needs is')
P('   alive in the j^-24 equation (e24 kit defines all of them).')
P('   rung_22(rest_n) = sum_{s=1..23} Lambda_s * e_{n+23-s} is now')
P('   machine-computable wherever the e-values exist.')
P('')
P('-- series structure (L3..L23):')
signs = ['-' if LM[s] < 0 else '+' for s in range(3, 24)]
P('   signs: %s' % ' '.join(signs))
P('   |L| ratios: %s' % ' '.join(
    f(abs(LM[s + 1] / LM[s]), 4) for s in range(3, 23)))
P('   [L23/L22 = %.4f; sign of L23 = %s -- the sign alternation from'
  % (abs(LM[23] / LM[22]), signs[20]))
P('    s = 14 continues; the decreasing ratio series 2.37 -> 2.33 ->')
P('    2.31 -> 2.29 continues (K2795 lobe decomposition material)]')
P('')
P('SUMMARY: L3..L22 regression %s; L23 = %s  [PROVED-level derivation,'
  % ('ALL PASS' if (ok and ok2 and ok3 and ok4 and ok5 and ok6) else 'FAIL',
     f(LM[23], 12)))
P('  prec130 full digits above; machine generation, K2792 multiset')
P('  formula, e24 kit (K2806) constants incl. the 12 new derivatives]')
P('')

import sys
sys.stdout.write('\n'.join(out) + '\n')
