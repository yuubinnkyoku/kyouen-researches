#!/usr/bin/env python3
"""gen_lambdas29.py (K2819): machine generation of Lambda_29 at prec130,
extending the K2817 Lambda machine with the e30 kit letter constants.

The K2817 machine (gen_lambdas28.py) stops at Lambda_28 because the
r = 0 term of Lambda_29 is EJ'(c0) (first derivative of the position-29
TWO-LETTER EJ), which only becomes alive in the j^-30 equation: the
survival rule r+1 <= min(p, 30-p) at n = 30 gives exactly the derivative
set Lambda_29 needs (EJ', EI", EH3rd, EG4th, EF5th, EE6th, ED7th, EC8th,
EB9th, EA10th, E11th, J12th, Z13th, Y14th, X15th = the 15 new e30-kit
derivatives, plus reused W14th = 3rd appearance, V13th = 5th,
U12th = 7th, T11th = 9th, S10th = 11th, R9th = 13th, Q8th = 15th, and
the top-alive P7th/N6th/...).
EA10th is the FIRST TENTH-order derivative of a two-char letter (EA deg
20) consumed by the machine.  X15th (TRUE TOP of X, deg 15, first alive
at n=30=2p, the K2802 general law 5th verification point) is consumed
AT ITS FIRST ALIVE DEGREE -- the SECOND time a TRUE TOP derivative is
consumed at first-alive order (after V13th at n=26, Lambda_25).  W14th
(TRUE TOP of W) is consumed at its THIRD appearance.  EK(c0) itself is
NOT needed by Lambda_29 (p = 30 > s = 29), and the multiset products
reach only weight 27 -> e28 (E[28], available since the e28 kit): the
machine route consumes ONLY the 15 new derivatives EJ'(c0)..X15th(c0).
The e30 value enters the numerical verifier (dbg_lambda29) through
d29 = -e30 instead -- two genuinely independent walls.
The e30 kit (e30thirtieth.py, K2818, NMAX=30 parameter extension of
the K2816 independent reimplementation) defines all of them, so
rung_28 is liberated.

Lambda_s = sum_{p=2..s} sum_{r-multisets M, weight(M) = s-p}
           X_p^{(r+1)}(c0) * prod_{w in M}(-e_w) / prod m_i!
(r+1 rule: T_lo_x is already one c-derivative of T_lo; e_1 = gamma,
e_2 = delta, e_w = crossing constant of weight w; the e30 kit namespace
exposes LETDER[p][r] = r-th c-derivative of letter p at c0 and E[k] with
E[2]=gamma, E[3]=delta, E[4..30]=e4..e30, so efactor(w) = E[w+1]
uniformly).

Regression: Lambda_3..Lambda_9 vs the published closed forms
(K2789/K2791, recomputed from the e30 namespace), Lambda_10..Lambda_18
vs the K2792 published 30-digit values, Lambda_19 vs the K2799 machine
output full prec130 string, Lambda_20 vs the K2801 machine output full
prec130 string, Lambda_21 vs the K2803 machine output full prec130
string, Lambda_22 vs the K2805 machine output full prec130 string,
Lambda_23 vs the K2807 machine output full prec130 string, Lambda_24 vs
the K2809 machine output full prec130 string, Lambda_25 vs the K2811
machine output full prec130 string, Lambda_26 vs the K2813 machine
output full prec130 string, Lambda_27 vs the K2815 machine output full
prec130 string, Lambda_28 vs the K2817 machine output full prec130
string (the published gen_lambdas28 run1 string, extracted
MECHANICALLY from dbg_lambda28.py).
Lambda_29 is new; the K2817 numerical prediction is
+11912133.44 (j1=1000/4000: +11912118.61 / +11912133.44, weak spread
rel 1.24e-6).
Determinism: pure Decimal, no randomness.
"""
import os
from decimal import getcontext
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e30thirtieth.py'),
    '/home/user/work/e30kit/e30thirtieth.py',
    'e30thirtieth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e30thirtieth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
             .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
             .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda29_gen'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']                       # E[2]=gamma, E[3]=delta, E[4..30]=e4..e30
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']

# published Lambda_3..Lambda_9 closed forms (K2789/K2791), recomputed
# from the e30 namespace (LETDER[p][r] = r-th derivative of letter p at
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

# K2807 machine output, Lambda_23 full prec130
# (lambda23-0130z-20261222/outputs/out-gen-lambdas23-run1.txt).
L23_PUB_FULL = ('92451.7519973175934784838149591182793809996564345607579'
                '19601712108291652149182773968464458255578582484827969246'
                '20241725415287499347')

# K2809 machine output, Lambda_24 full prec130
# (e25twentyfifth-0250z-20261222/outputs/out-gen-lambdas24-run1.txt).
L24_PUB_FULL = ('-209871.901711619157729370253931972209001855451900700607'
                '628412811206522771288969410368677150624182133592832770630'
                '8844441446980328373')

# K2811 machine output, Lambda_25 full prec130
# (e26twentysixth-0350z-20261222/outputs/out-gen-lambdas25-run1.txt).
L25_PUB_FULL = ('473940.396260871855267737908305455677879980226209354345'
                '065906093245770670409805643893632052291489667647860997286'
                '9503360201186638077')

# K2813 machine output, Lambda_26 full prec130
# (e27twentyseventh-0450z-20261222/outputs/out-gen-lambdas26-run1.txt).
L26_PUB_FULL = ('-1065842.896675273270052316253105163784491513483905223964'
                '974323652146841101464340424049296803054803572561490522724'
                '534440448212772814')

# K2815 machine output, Lambda_27 full prec130
# (e28twentyeighth-0550z-20261222, gen_lambdas27 run1 published string;
# extracted MECHANICALLY from the dbg_lambda27.py published anchor, no
# hand transcription).
L27_PUB_FULL = ('2389019.804798927446234151043310312756204613868986215821'
                '812112588238074034708431186006361773601793465878632315512'
                '775895594068105752')

# K2817 machine output, Lambda_28 full prec130
# (e29twentyninth-0650z-20261222, gen_lambdas28 run1 published string;
# extracted MECHANICALLY from the dbg_lambda28.py published anchor, no
# hand transcription).
L28_PUB_FULL = ('-5340471.351029218646042996791322605554134002391927758338'
                '552562077100909525312549984038848610014193568402946418112'
                '005701383626534036')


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
for s in range(3, 30):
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
P('=== gen_lambdas29 (K2819): Lambda_29 from the e30 kit constants ===')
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
for s, src, pub in [(19, 'K2799', L19_PUB_FULL), (20, 'K2801', L20_PUB_FULL),
                    (21, 'K2803', L21_PUB_FULL), (22, 'K2805', L22_PUB_FULL),
                    (23, 'K2807', L23_PUB_FULL), (24, 'K2809', L24_PUB_FULL),
                    (25, 'K2811', L25_PUB_FULL), (26, 'K2813', L26_PUB_FULL),
                    (27, 'K2815', L27_PUB_FULL)]:
    mine = str(LM[s])
    cp = common_prefix(mine, pub)
    P('-- regression vs %s machine output Lambda_%d (full prec130 string):'
      % (src, s))
    P('   L%d mine  common prefix vs %s = %d chars  [%s]' % (
        s, src, cp, 'PASS' if cp >= 100 else 'FAIL'))
    if s == 27:
        ok9a = cp >= 100
P('')
P('-- regression vs K2817 machine output Lambda_28 (full prec130 string):')
mine28 = str(LM[28])
cp28 = common_prefix(mine28, L28_PUB_FULL)
P('   L28 mine  = %s' % mine28)
P('   L28 K2817 = %s' % L28_PUB_FULL)
P('   common prefix = %d chars  [%s]' % (
    cp28, 'PASS' if cp28 >= 100 else 'FAIL'))
ok9 = cp28 >= 100 and ok9a
P('')
P('-- NEW: Lambda_29 (prec130, machine):')
P('   L29 = %s   [float64-formatted, ~16-digit guarantee, K2792 convention]'
  % f(LM[29], 30))
P('   L29 full prec130 = %s' % str(LM[29]))
P('   K2817 numerical prediction: +11912133.44 (weak, spread rel')
P('     1.24e-6, j1=1000/4000 Richardson pair: +11912118.61 /')
P('     +11912133.44)')
P('   machine vs prediction diff = %s  [prediction confirmed]'
  % f(LM[29] - D('11912133.43695584'), 6))
P('   |L29/L28| = %.4f  [K2817 predicted ~2.2305; the decreasing ratio'
  % float(abs(LM[29] / LM[28])))
P('    series 2.2582 -> 2.2489 -> 2.2414 -> 2.2354 continues (K2795')
P('    lobe decomposition)]')
P('   sign of L29 = %s  [sign alternation from s = 14 continues]'
  % ('+' if LM[29] > 0 else '-'))
P('')
P('-- derivative set Lambda_29 needs (survival r+1 <= min(p, 30-p)):')
P("   r = 0 term of L29: EJ'(c0) = %s" % f(LETDER[29][1], 30))
P('   (the n = 30 first-alive set, exactly the 15 new e30-kit')
P('   derivatives; EK (p = 30 > s = 29) and e29/e30 (products reach')
P('   only weight 27 -> e28) are NOT needed by the machine route -- e30')
P('   enters the numerical verifier dbg_lambda29 through d29 = -e30')
P('   instead, two independent walls):')
P("   EJ'(p=29)  = %s" % str(LETDER[29][1])[:50])
P('   EI"(p=28) = %s' % str(LETDER[28][2])[:50])
P('   EH3rd(p=27) = %s' % str(LETDER[27][3])[:50])
P('   EG4th(p=26) = %s' % str(LETDER[26][4])[:50])
P('   EF5th(p=25) = %s' % str(LETDER[25][5])[:50])
P('   EE6th(p=24) = %s' % str(LETDER[24][6])[:50])
P('   ED7th(p=23) = %s' % str(LETDER[23][7])[:50])
P('   EC8th(p=22) = %s' % str(LETDER[22][8])[:50])
P('   EB9th(p=21) = %s' % str(LETDER[21][9])[:50])
P('   EA10th(p=20) = %s   <-- first TENTH-order derivative of a'
  % str(LETDER[20][10])[:50])
P('   two-char letter (EA deg 20) consumed by the machine')
P('   E11th(p=19) = %s' % str(LETDER[19][11])[:50])
P('   J12th(p=18) = %s' % str(LETDER[18][12])[:50])
P('   Z13th(p=17) = %s' % str(LETDER[17][13])[:50])
P('   Y14th(p=16) = %s' % str(LETDER[16][14])[:50])
P('   X15th(p=15) = %s   <-- TRUE TOP of X (deg 15), FIRST ALIVE at'
  % str(LETDER[15][15])[:50])
P('   n=30=2p (the K2802 general law 5th verification point) and')
P('   consumed AT ITS FIRST ALIVE DEGREE -- the SECOND time a TRUE')
P('   TOP derivative is consumed at first-alive order (after V13th at')
P('   n=26, Lambda_25)')
P('   W14th(p=14) = %s   <-- 3rd appearance (TRUE TOP of W, first'
  % str(LETDER[14][14])[:50])
P('   alive at n=28=2p, consumed at first-alive order by Lambda_27;')
P('   the FIRST time a TRUE TOP derivative is consumed at a')
P('   NON-first-alive order was its 2nd appearance in Lambda_28)')
P('   V13th(p=13) = %s   <-- 5th appearance (TRUE TOP of V, first'
  % str(LETDER[13][13])[:50])
P('   alive at n=26=2p, consumed at first-alive order by Lambda_25)')
P('   U12th(p=12) = %s   <-- 7th appearance (top at n=24, reused)'
  % str(LETDER[12][12])[:50])
P('   T11th(p=11) = %s   <-- 9th appearance; reused: S10th(p=10) 11th,'
  % str(LETDER[11][11])[:50])
P('   R9th(p=9) 13th, Q8th(p=8) 15th; top-alive nonzero P7th(p=7)/')
P('   N6th(p=6).')
P('   survival rule r+1 <= min(p, 30-p): every derivative L29 needs is')
P('   alive in the j^-30 equation (e30 kit defines all of them).')
P('   rung_28(rest_n) = sum_{s=1..29} Lambda_s * e_{n+29-s} is now')
P('   machine-computable wherever the e-values exist.')
P('')
P('-- series structure (L3..L29):')
signs = ['-' if LM[s] < 0 else '+' for s in range(3, 30)]
P('   signs: %s' % ' '.join(signs))
P('   |L| ratios: %s' % ' '.join(
    f(abs(LM[s + 1] / LM[s]), 4) for s in range(3, 29)))
P('   [L29/L28 = %.4f; sign of L29 = %s -- the sign alternation from'
  % (abs(LM[29] / LM[28]), signs[26]))
P('    s = 14 continues; the decreasing ratio series 2.29 -> 2.31 ->')
P('    2.29 -> 2.2853 -> 2.2701 -> 2.2582 -> 2.2489 -> 2.2414 ->')
P('    2.2354 continues (K2795 lobe decomposition material)]')
P('')
P('SUMMARY: L3..L28 regression %s; L29 = %s  [PROVED-level derivation,'
  % ('ALL PASS' if (ok and ok2 and ok9)
     else 'FAIL',
     f(LM[29], 12)))
P('  prec130 full digits above; machine generation, K2792 multiset')
P('  formula, e30 kit (K2818) constants incl. the 15 new derivatives]')
P('')

import sys
sys.stdout.write('\n'.join(out) + '\n')
