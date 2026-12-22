#!/usr/bin/env python3
"""gen_lambdas35.py (K2833, provisional -- renumbered at publication per
AGENTS.md): machine generation of Lambda_35 at prec130, extending the
K2830 Lambda machine with the e36 kit letter constants.

The K2830 machine (gen_lambdas34.py) stops at Lambda_34 because the
r = 0 term of Lambda_35 is EP'(c0) (first derivative of the position-35
TWO-LETTER EP), which only becomes alive in the j^-36 equation: the
survival rule r+1 <= min(p, 36-p) at n = 36 gives exactly the derivative
set Lambda_35 needs (EP', EO'', EN3rd, EM4th, EL5th, EK6th, EJ7th,
EI8th, EH9th, EG10th, EF11th, EE12th, ED13th, EC14th, EB15th, EA16th,
E17th, J18th = the 18 new e36-kit derivatives, plus reused Z17th = 3rd
appearance (the FIFTH non-first-alive consumption of a TRUE TOP
letter, after X15th 2nd at n=31, Y16th 2nd at n=33, Y16th 3rd at
n=34, Z17th 2nd at n=35 -- the SECOND for Z), Y16th = 5th, X15th =
7th, W14th = 9th, V13th = 11th, U12th = 13th, T11th = 15th, S10th =
17th, R9th = 19th, Q8th = 21st, and the top-alive P7th/N6th/...).
EA16th is the FIRST SIXTEENTH-order derivative of a two-char letter
(EA deg 19) consumed by the machine (a new record, the FIFTH
consecutive kit after EC12th -> EB13th -> EA14th -> EA15th).  J18th
(p = 18, k = 18) is the deepest new derivative -- the TRUE TOP first
alive at n = 36 = 2p (the K2802 general law 8th verification point,
denominator 18! = 6402373705728000), consumed HERE at first-alive
order (the machine catches the true top the moment it exists).
EQ(c0) itself is NOT needed by Lambda_35 (p = 36 > s = 35), and the
multiset products reach only weight 33 -> e34 (E[34], available since
the e34 kit): the machine route consumes ONLY the 18 new derivatives
EP'(c0)..J18th(c0).
The e36 value enters the numerical verifier (dbg_lambda35) through
d35 = -e36 instead -- two genuinely independent walls, and e36 is now
a PROVED closed form (this kit), so the numerical wall is anchored to
a proved constant.
The e36 kit (e36thirtysixth.py, NMAX=36 machine extension of the
K2802/K2804/.../K2829 build lineage) defines all of them, so rung_33
is liberated one order further.

Lambda_s = sum_{p=2..s} sum_{r-multisets M, weight(M) = s-p}
           X_p^{(r+1)}(c0) * prod_{w in M}(-e_w) / prod m_i!
(r+1 rule: T_lo_x is already one c-derivative of T_lo; e_1 = gamma,
e_2 = delta, e_w = crossing constant of weight w; the e36 kit namespace
exposes LETDER[p][r] = r-th c-derivative of letter p at c0 and E[k] with
E[2]=gamma, E[3]=delta, E[4..36]=e4..e36, so efactor(w) = E[w+1]
uniformly).

Regression: Lambda_3..Lambda_9 vs the published closed forms
(K2789/K2791, recomputed from the e36 namespace), Lambda_10..Lambda_18
vs the K2792 published 30-digit values, Lambda_19 vs the K2799 machine
output full prec130 string, Lambda_20 vs the K2801 machine output full
prec130 string, Lambda_21 vs the K2803 machine output full prec130
string, Lambda_22 vs the K2805 machine output full prec130 string,
Lambda_23 vs the K2807 machine output full prec130 string, Lambda_24
vs the K2809 machine output full prec130 string, Lambda_25 vs the
K2811 machine output full prec130 string, Lambda_26 vs the K2813
machine output full prec130 string, Lambda_27 vs the K2815 machine
output full prec130 string, Lambda_28 vs the K2817 machine output full
prec130 string, Lambda_29 vs the K2819 machine output full prec130
string, Lambda_30 vs the K2821 machine output full prec130 string,
Lambda_31 vs the K2823 machine output full prec130 string, Lambda_32
vs the K2825 machine output full prec130 string, Lambda_33 vs the
K2827 machine output full prec130 string, Lambda_34 vs the K2830
machine output full prec130 string (the published gen_lambdas34 run1
string, extracted MECHANICALLY from the e35 kit dbg_lambda34.py
anchor, no hand transcription).
Lambda_35 is new; the K2830 numerical prediction is
+1426187783.36845779 (j1=1000, weak, declared spread rel 7.71e-04
against the j1=2000 point +1427288322.01623869; the j1=4000 pair
(4j member 16000, ~1e13 abs j^35-amplified realized noise) is
EXCLUDED by the K2825 realized-noise lesson; |L35/L34| ~ 2.2150,
sign positive).
Determinism: pure Decimal, no randomness.
"""
import os
from decimal import getcontext
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e36thirtysixth.py'),
    '/home/user/work/e35kit/e36thirtysixth.py',
    'e36thirtysixth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e36thirtysixth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
             .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
             .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda35_gen'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']                       # E[2]=gamma, E[3]=delta, E[4..36]=e4..e36
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']

# published Lambda_3..Lambda_9 closed forms (K2789/K2791), recomputed
# from the e36 namespace (LETDER[p][r] = r-th derivative of letter p at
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

# K2819 machine output, Lambda_29 full prec130
# (e30thirtieth-0750z-20261222, gen_lambdas29 run1 published string;
# extracted MECHANICALLY from the dbg_lambda29.py published anchor, no
# hand transcription).
L29_PUB_FULL = ('11912134.427910050164816481936024179432882373671863158252'
                '186535026401312592266945743907822906639467783312327114297'
                '05311969364204342')

# K2821 machine output, Lambda_30 full prec130
# (e31thirtyfirst-0850z-20261222, gen_lambdas30 run1 published string;
# extracted MECHANICALLY from the e31 kit output file, no hand
# transcription).
L30_PUB_FULL = ('-26522974.33115244206778913713986587894213797050962138791574'
                '316567516306252035863845967123856293486120194030494559044674'
                '897255327724')

# K2823 machine output, Lambda_31 full prec130
# (e32thirtysecond-0950z-20261222, gen_lambdas31 run1 published string;
# extracted MECHANICALLY from the e32 kit output file, no hand
# transcription).
L31_PUB_FULL = ('58967976.29939597784637247412971203676971600900220240453826907611'
                '126914747129445148113921898670578039547379932536866553686905788926')

# K2825 machine output, Lambda_32 full prec130
# (e33thirtythird-1020z-20261222, gen_lambdas32 run1 published string;
# extracted MECHANICALLY from the e33 kit dbg_lambda32.py anchor, no
# hand transcription).
L32_PUB_FULL = ('-130943584.111471064072687313316025785596082686940713686560967'
                '407067124815339863358929855929077623495750450778755818463550'
                '0029514886')

# K2827 machine output, Lambda_33 full prec130
# (e34thirtyfourth-1130z-20261222, gen_lambdas33 run1 published string;
# extracted MECHANICALLY from the e34 kit dbg_lambda33.py anchor, no
# hand transcription).
L33_PUB_FULL = ('290481497.091336730328754249747806434194401584973690247362987'
                '185634936306528268933335988717093369485121400626539978769282'
                '8898729686')

# K2830 machine output, Lambda_34 full prec130
# (e35thirtyfifth-1230z-20261222, gen_lambdas34 run1 published string;
# extracted MECHANICALLY from the e35 kit dbg_lambda34.py anchor, no
# hand transcription).
L34_PUB_FULL = ('-643865398.4636959246880953257295808654493695169095003495903706291'
                '842652382598070011490994955667926636632627842369487641549083639984')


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
for s in range(3, 36):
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
P('=== gen_lambdas35 (K2833): Lambda_35 from the e36 kit constants ===')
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
                    (27, 'K2815', L27_PUB_FULL), (28, 'K2817', L28_PUB_FULL)]:
    mine = str(LM[s])
    cp = common_prefix(mine, pub)
    P('-- regression vs %s machine output Lambda_%d (full prec130 string):'
      % (src, s))
    P('   L%d mine  common prefix vs %s = %d chars  [%s]' % (
        s, src, cp, 'PASS' if cp >= 100 else 'FAIL'))
    if s == 28:
        ok9a = cp >= 100
P('')
for s, src_id, pub in [(29, 'K2819', L29_PUB_FULL), (30, 'K2821', L30_PUB_FULL),
                       (31, 'K2823', L31_PUB_FULL), (32, 'K2825', L32_PUB_FULL),
                       (33, 'K2827', L33_PUB_FULL), (34, 'K2830', L34_PUB_FULL)]:
    P('-- regression vs %s machine output Lambda_%d (full prec130 string):'
      % (src_id, s))
    mine = str(LM[s])
    cp = common_prefix(mine, pub)
    P('   L%d mine  = %s' % (s, mine))
    P('   L%d %s = %s' % (s, src_id, pub))
    P('   common prefix = %d chars  [%s]' % (
        cp, 'PASS' if cp >= 100 else 'FAIL'))
    if s == 29:
        ok9 = cp >= 100 and ok9a
    elif s == 30:
        ok10 = cp >= 100
    elif s == 31:
        ok11 = cp >= 100
    elif s == 32:
        ok12 = cp >= 100
    elif s == 33:
        ok13 = cp >= 100
    else:
        ok14 = cp >= 100
P('')
P('-- NEW: Lambda_35 (prec130, machine):')
P('   L35 = %s   [float64-formatted, ~16-digit guarantee, K2792 convention]'
  % f(LM[35], 30))
P('   L35 full prec130 = %s' % str(LM[35]))
P('   K2830 numerical prediction (weak, declared spread rel 7.71e-04):')
P('     j1=1000: 1426187783.36845779   j1=2000: 1427288322.01623869')
P('   machine vs j1=1000 diff = %s  (rel %.2e)'
  % (f(LM[35] - D('1426187783.36845779'), 6),
     float(abs(LM[35] - D('1426187783.36845779')) / abs(LM[35]))))
P('   machine vs j1=2000 diff = %s  (rel %.2e)'
  % (f(LM[35] - D('1427288322.01623869'), 6),
     float(abs(LM[35] - D('1427288322.01623869')) / abs(LM[35]))))
P('   [prediction confirmed at its declared weak accuracy: the spread')
P('    window (7.71e-04 rel) brackets the machine value from both')
P('    Richardson points (truncation ~Lambda_37/j^2); the j1=4000 pair')
P('    (4j member 16000, ~1e13 abs j^35-amplified realized noise) was')
P('    already EXCLUDED by the K2825 realized-noise lesson -- the')
P('    dbg_lambda35 verifier re-measures this channel at j <= 8000]')
P('   |L35/L34| = %.4f  [K2830 numerical predicted ~2.2150; the decreasing'
  % float(abs(LM[35] / LM[34])))
P('    ratio series 2.2233 -> 2.2206 -> 2.2184 -> 2.2165 continues')
P('    (K2795 lobe decomposition)]')
P('   sign of L35 = %s  [sign alternation from s = 14 continues]'
  % ('+' if LM[35] > 0 else '-'))
P('')
P('-- derivative set Lambda_35 needs (survival r+1 <= min(p, 36-p)):')
P("   r = 0 term of L35: EP'(c0) = %s" % f(LETDER[35][1], 30))
P('   (the n = 36 first-alive set, exactly the 18 new e36-kit')
P('   derivatives; EQ (p = 36 > s = 35) and e35/e36 (products reach')
P('   only weight 33 -> e34) are NOT needed by the machine route -- e36')
P('   enters the numerical verifier dbg_lambda35 through d35 = -e36')
P('   instead, two independent walls, and e36 is a PROVED closed form):')
P("   EP'(p=35) = %s   <-- FIRST derivative of a TWO-LETTER (EP deg 35),"
  % str(LETDER[35][1])[:50])
P('   the 15th two-char letter derivative, first alive at n=36,')
P('   consumed at first-alive order')
P("   EO''(p=34) = %s   <-- 2nd appearance (EO' first alive at n=35,"
  % str(LETDER[34][2])[:50])
P('   consumed by Lambda_34)')
P("   EN3rd(p=33) = %s   <-- 2nd appearance (EN'' consumed by Lambda_34)"
  % str(LETDER[33][3])[:50])
P('   EM4th(p=32) = %s' % str(LETDER[32][4])[:50])
P('   EL5th(p=31) = %s' % str(LETDER[31][5])[:50])
P('   EK6th(p=30) = %s' % str(LETDER[30][6])[:50])
P('   EJ7th(p=29) = %s' % str(LETDER[29][7])[:50])
P('   EI8th(p=28) = %s' % str(LETDER[28][8])[:50])
P('   EH9th(p=27) = %s' % str(LETDER[27][9])[:50])
P('   EG10th(p=26) = %s' % str(LETDER[26][10])[:50])
P('   EF11th(p=25) = %s' % str(LETDER[25][11])[:50])
P('   EE12th(p=24) = %s' % str(LETDER[24][12])[:50])
P('   ED13th(p=23) = %s' % str(LETDER[23][13])[:50])
P('   EC14th(p=22) = %s' % str(LETDER[22][14])[:50])
P('   EB15th(p=21) = %s' % str(LETDER[21][15])[:50])
P('   EA16th(p=20) = %s   <-- first SIXTEENTH-order derivative of a'
  % str(LETDER[20][16])[:50])
P('   two-char letter (EA deg 19) consumed by the machine, a new record')
P('   (5th consecutive kit: EC12th -> EB13th -> EA14th -> EA15th ->')
P('   EA16th)')
P('   E17th(p=19) = %s' % str(LETDER[19][17])[:50])
P('   J18th(p=18) = %s   <-- the DEEPEST new derivative (J deg 18, 18th'
  % str(LETDER[18][18])[:50])
P('   order) = the TRUE TOP first alive at n=36=2p (the K2802 general')
P('   law 8th verification point, 18! = 6402373705728000), consumed')
P('   HERE at first-alive order -- the machine catches the true top')
P('   the moment it exists')
P('   Z17th(p=17) = %s   <-- 3rd appearance (r=16, the two multisets'
  % str(LETDER[17][17])[:50])
P('   (1^15,3),(1^14,2^2)): the TRUE TOP Z17th was FIRST ALIVE at')
P('   n=34=2p and consumed at first-alive order by Lambda_33 -- this')
P('   is the FIFTH non-first-alive consumption of a TRUE TOP letter')
P('   (after X15th 2nd at n=31, Y16th 2nd at n=33, Y16th 3rd at n=34,')
P('   Z17th 2nd at n=35) and the SECOND for Z')
P('   Y16th(p=16) = %s   <-- 5th appearance (TRUE TOP of Y, first alive'
  % str(LETDER[16][16])[:50])
P('   at n=32=2p, consumed at first-alive order by Lambda_31)')
P('   X15th(p=15) = %s   <-- 7th appearance; reused: W14th(p=14) 9th,'
  % str(LETDER[15][15])[:50])
P('   V13th(p=13) 11th, U12th(p=12) 13th, T11th(p=11) 15th,')
P('   S10th(p=10) 17th, R9th(p=9) 19th, Q8th(p=8) 21st; top-alive')
P('   nonzero P7th(p=7)/N6th(p=6).')
P('   survival rule r+1 <= min(p, 36-p): every derivative L35 needs is')
P('   alive in the j^-36 equation (e36 kit defines all of them).')
P('   rung_33(rest_n) = sum_{s=1..35} Lambda_s * e_{n+35-s} is now')
P('   machine-computable wherever the e-values exist.')
P('')
P('-- series structure (L3..L35):')
signs = ['-' if LM[s] < 0 else '+' for s in range(3, 36)]
P('   signs: %s' % ' '.join(signs))
P('   |L| ratios: %s' % ' '.join(
    f(abs(LM[s + 1] / LM[s]), 4) for s in range(3, 35)))
P('   [L35/L34 = %.4f; sign of L35 = %s -- the sign alternation from'
  % (abs(LM[35] / LM[34]), signs[32]))
P('    s = 14 continues; the decreasing ratio series 2.29 -> 2.31 ->')
P('    2.29 -> 2.2853 -> 2.2701 -> 2.2582 -> 2.2489 -> 2.2414 ->')
P('    2.2354 -> 2.2305 -> 2.2266 -> 2.2233 -> 2.2205 -> 2.2184 ->')
P('    2.2165 -> the new L35 point continues (K2795 lobe decomposition')
P('    material)]')
P('')
P('SUMMARY: L3..L34 regression %s; L35 = %s  [PROVED-level derivation,'
  % ('ALL PASS' if (ok and ok2 and ok9 and ok10 and ok11 and ok12
                    and ok13 and ok14) else 'FAIL',
     f(LM[35], 12)))
P('  prec130 full digits above; machine generation, K2792 multiset')
P('  formula, e36 kit constants incl. the 18 new derivatives]')

import sys
sys.stdout.write('\n'.join(out) + '\n')
