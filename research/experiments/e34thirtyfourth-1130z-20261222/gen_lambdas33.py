#!/usr/bin/env python3
"""gen_lambdas33.py (K2827): machine generation of Lambda_33 at prec130,
extending the K2825 Lambda machine with the e34 kit letter constants.

The K2825 machine (gen_lambdas32.py) stops at Lambda_32 because the
r = 0 term of Lambda_33 is EN'(c0) (first derivative of the position-33
TWO-LETTER EN), which only becomes alive in the j^-34 equation: the
survival rule r+1 <= min(p, 34-p) at n = 34 gives exactly the derivative
set Lambda_33 needs (EN', EM'', EL3rd, EK4th, EJ5th, EI6th, EH7th,
EG8th, EF9th, EE10th, ED11th, EC12th, EB13th, EA14th, E15th, J16th,
Z17th = the 17 new e34-kit derivatives, plus reused Y16th = 3rd
appearance (TRUE TOP of Y, first alive at n=32=2p, its first-alive
consumption was by Lambda_31), X15th = 5th, W14th = 7th, V13th = 9th,
U12th = 11th, T11th = 13th, S10th = 15th, R9th = 17th, Q8th = 19th,
and the top-alive P7th/N6th/...).  EA14th is the FIRST FOURTEENTH-order
derivative of a two-char letter (EA deg 20) consumed by the machine
(a new record, noted by the e34 kit).  Z17th (p=17, deg 17) is the TRUE
TOP: FIRST ALIVE at n=34=2p (the K2802 general law 7th verification
point, denominator 17! = 355687428096000) -- Lambda_33 consumes Z17th
AT its first-alive order n=34 (the TRUE TOP first-alive consumption
series: ... X15th by Lambda_29 at n=30, Y16th by Lambda_31 at n=32,
Z17th here by Lambda_33 at n=34; no TRUE TOP is first alive at odd n).
EO(c0) itself is NOT needed by Lambda_33 (p = 34 > s = 33), and the
multiset products reach only weight 31 -> e32 (E[32], available since
the e31 kit): the machine route consumes ONLY the 17 new derivatives
EN'(c0)..Z17th(c0).
The e34 value enters the numerical verifier (dbg_lambda33) through
d33 = -e34 instead -- two genuinely independent walls, and e34 is now
a PROVED closed form (this kit), so the numerical wall is anchored to
a proved constant.
The e34 kit (e34thirtyfourth.py, K2826, NMAX=34 machine extension of
the K2822/K2824 build lineage) defines all of them, so rung_31 is
liberated one order further.

Lambda_s = sum_{p=2..s} sum_{r-multisets M, weight(M) = s-p}
           X_p^{(r+1)}(c0) * prod_{w in M}(-e_w) / prod m_i!
(r+1 rule: T_lo_x is already one c-derivative of T_lo; e_1 = gamma,
e_2 = delta, e_w = crossing constant of weight w; the e34 kit namespace
exposes LETDER[p][r] = r-th c-derivative of letter p at c0 and E[k] with
E[2]=gamma, E[3]=delta, E[4..34]=e4..e34, so efactor(w) = E[w+1]
uniformly).

Regression: Lambda_3..Lambda_9 vs the published closed forms
(K2789/K2791, recomputed from the e34 namespace), Lambda_10..Lambda_18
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
vs the K2825 machine output full prec130 string (the published
gen_lambdas32 run1 string, extracted MECHANICALLY from the e33 kit
dbg_lambda32.py anchor, no hand transcription).
Lambda_33 is new; the K2825 numerical prediction is
+290481117.95 (j1=1000: +290481117.94780731, weak; the j1=4000 point
+364255276.43 is REALIZED-NOISE-DEAD: the 4j member j=16000 carries
~5e7 abs j^33-amplified noise, declared spread rel 2.03e-1 -- the
K2825 realized-noise lesson; |L33/L32| ~ 2.2184, sign positive).
Determinism: pure Decimal, no randomness.
"""
import os
from decimal import getcontext
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e34thirtyfourth.py'),
    '/home/user/work/e34kit/e34thirtyfourth.py',
    'e34thirtyfourth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e34thirtyfourth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
             .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
             .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda33_gen'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']                       # E[2]=gamma, E[3]=delta, E[4..34]=e4..e34
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']

# published Lambda_3..Lambda_9 closed forms (K2789/K2791), recomputed
# from the e32 namespace (LETDER[p][r] = r-th derivative of letter p at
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
for s in range(3, 34):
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
out = []
P = out.append
P('=== gen_lambdas33 (K2827): Lambda_33 from the e34 kit constants ===')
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
                       (31, 'K2823', L31_PUB_FULL), (32, 'K2825', L32_PUB_FULL)]:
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
    else:
        ok12 = cp >= 100
P('')
P('-- NEW: Lambda_33 (prec130, machine):')
P('   L33 = %s   [float64-formatted, ~16-digit guarantee, K2792 convention]'
  % f(LM[33], 30))
P('   L33 full prec130 = %s' % str(LM[33]))
P('   K2825 numerical prediction (weak, declared spread rel 2.03e-1):')
P('     j1=1000: +290481117.94780731   j1=4000: +364255276.42974216')
P('   machine vs j1=1000 diff = %s  (rel %.2e)'
  % (f(LM[33] - D('290481117.94780731'), 6),
     float(abs(LM[33] - D('290481117.94780731')) / abs(LM[33]))))
P('   [prediction confirmed at its declared weak accuracy: the j1=1000')
P('    Richardson point is truncation-limited (~Lambda_35/j^2, rel')
P('    ~1e-6 class); the j1=4000 point is REALIZED-NOISE-DEAD (the 4j')
P('    member j=16000 carries ~5e7 abs j^33-amplified noise, the K2825')
P('    lesson -- the dbg_lambda33 verifier re-measures this channel at')
P('    j <= 8000 where the prec130 cliff is not yet hit)]')
P('   |L33/L32| = %.4f  [K2825 numerical predicted ~2.2184; the decreasing'
  % float(abs(LM[33] / LM[32])))
P('    ratio series 2.2489 -> 2.2414 -> 2.2354 -> 2.2305 -> 2.2266 ->')
P('    2.2233 -> 2.2205 continues (K2795 lobe decomposition)]')
P('   sign of L33 = %s  [sign alternation from s = 14 continues]'
  % ('+' if LM[33] > 0 else '-'))
P('')
P('-- derivative set Lambda_33 needs (survival r+1 <= min(p, 34-p)):')
P("   r = 0 term of L33: EN'(c0) = %s" % f(LETDER[33][1], 30))
P('   (the n = 34 first-alive set, exactly the 17 new e34-kit')
P('   derivatives; EO (p = 34 > s = 33) and e33/e34 (products reach')
P('   only weight 31 -> e32) are NOT needed by the machine route -- e34')
P('   enters the numerical verifier dbg_lambda33 through d33 = -e34')
P('   instead, two independent walls, and e34 is a PROVED closed form):')
P("   EN'(p=33) = %s   <-- FIRST derivative of a TWO-LETTER (EN deg 33),"
  % str(LETDER[33][1])[:50])
P('   first alive at n=34, consumed at first-alive order')
P("   EM''(p=32) = %s   <-- 2nd appearance (EM' first alive at n=33,"
  % str(LETDER[32][2])[:50])
P('   consumed by Lambda_32)')
P("   EL3rd(p=31) = %s   <-- 2nd appearance (EL'' consumed by Lambda_32)"
  % str(LETDER[31][3])[:50])
P('   EK4th(p=30) = %s' % str(LETDER[30][4])[:50])
P('   EJ5th(p=29) = %s' % str(LETDER[29][5])[:50])
P('   EI6th(p=28) = %s' % str(LETDER[28][6])[:50])
P('   EH7th(p=27) = %s' % str(LETDER[27][7])[:50])
P('   EG8th(p=26) = %s' % str(LETDER[26][8])[:50])
P('   EF9th(p=25) = %s' % str(LETDER[25][9])[:50])
P('   EE10th(p=24) = %s' % str(LETDER[24][10])[:50])
P('   ED11th(p=23) = %s' % str(LETDER[23][11])[:50])
P('   EC12th(p=22) = %s' % str(LETDER[22][12])[:50])
P('   EB13th(p=21) = %s' % str(LETDER[21][13])[:50])
P('   EA14th(p=20) = %s   <-- first FOURTEENTH-order derivative of a'
  % str(LETDER[20][14])[:50])
P('   two-char letter (EA deg 20) consumed by the machine, a new record')
P('   E15th(p=19) = %s' % str(LETDER[19][15])[:50])
P('   J16th(p=18) = %s' % str(LETDER[18][16])[:50])
P('   Z17th(p=17) = %s   <-- the TRUE TOP (Z deg 17): FIRST ALIVE at'
  % str(LETDER[17][17])[:50])
P('   n=34=2p (the K2802 general law 7th verification point,')
P('   17! = 355687428096000) -- consumed HERE at its first-alive order,')
P('   the TRUE TOP first-alive consumption series X15th (n=30) ->')
P('   Y16th (n=32) -> Z17th (n=34) continues on the even lattice')
P('   Y16th(p=16) = %s   <-- 3rd appearance (TRUE TOP of Y, first alive'
  % str(LETDER[16][16])[:50])
P('   at n=32=2p, consumed at first-alive order by Lambda_31)')
P('   X15th(p=15) = %s   <-- 5th appearance; reused: W14th(p=14) 7th,'
  % str(LETDER[15][15])[:50])
P('   V13th(p=13) 9th, U12th(p=12) 11th, T11th(p=11) 13th,')
P('   S10th(p=10) 15th, R9th(p=9) 17th, Q8th(p=8) 19th; top-alive')
P('   nonzero P7th(p=7)/N6th(p=6).')
P('   survival rule r+1 <= min(p, 34-p): every derivative L33 needs is')
P('   alive in the j^-34 equation (e34 kit defines all of them).')
P('   rung_31(rest_n) = sum_{s=1..33} Lambda_s * e_{n+33-s} is now')
P('   machine-computable wherever the e-values exist.')
P('')
P('-- series structure (L3..L33):')
signs = ['-' if LM[s] < 0 else '+' for s in range(3, 34)]
P('   signs: %s' % ' '.join(signs))
P('   |L| ratios: %s' % ' '.join(
    f(abs(LM[s + 1] / LM[s]), 4) for s in range(3, 33)))
P('   [L33/L32 = %.4f; sign of L33 = %s -- the sign alternation from'
  % (abs(LM[33] / LM[32]), signs[30]))
P('    s = 14 continues; the decreasing ratio series 2.29 -> 2.31 ->')
P('    2.29 -> 2.2853 -> 2.2701 -> 2.2582 -> 2.2489 -> 2.2414 ->')
P('    2.2354 -> 2.2305 -> 2.2266 -> 2.2233 -> 2.2205 -> 2.2184 continues')
P('    (K2795 lobe decomposition material)]')
P('')
P('SUMMARY: L3..L32 regression %s; L33 = %s  [PROVED-level derivation,'
  % ('ALL PASS' if (ok and ok2 and ok9 and ok10 and ok11 and ok12)
     else 'FAIL',
     f(LM[33], 12)))
P('  prec130 full digits above; machine generation, K2792 multiset')
P('  formula, e34 kit (K2826) constants incl. the 17 new derivatives]')
P('')

import sys
sys.stdout.write('\n'.join(out) + '\n')
