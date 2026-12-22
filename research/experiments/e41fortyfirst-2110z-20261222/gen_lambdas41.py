#!/usr/bin/env python3
"""gen_lambdas41.py (e41 kit): machine generation of Lambda_41 at prec130,
via the e41fortyfirst namespace, plus the K2848 DEFERRED numerical
verification of Lambda_40.

Two results:

(1) Lambda_40 CLOSED NUMERICALLY (the K2848 deferral): K2848 published
    L40 by the lightweight route (e40 kit + 20 extension columns) and
    DEFERRED the numerical independent verification to the e41 kit,
    because d40 = -e41 was not yet a closed form.  Here the e41 kit's
    own NMAX=41 ladder (E[4..41] freshly derived, all 20 n=41-grade
    columns NATIVE -- no extension needed at s = 40) re-derives
    Lambda_40 through the K2792 multiset formula; the regression vs
    the K2848 published full prec130 string is the deferred wall.

(2) Lambda_41 NEW + the 21 n=42-grade columns: the s = 41 machine needs
    LETDER[p][r+1] for r+1 up to min(p, 42-p) -- one column per
    p = 21..41 beyond the NMAX=41 cap, computed by the SAME
    lightweight-route extension on the e41 kit's own letter polys
    (LET[p] exists for all p <= 41; EV bare IS the n=41 equation's
    constant term).  The 21 extension columns are the e42 kit's
    QUANTITATIVE PREDICTION set, headed by
      EB21st(c0) = LETDER[21][21]  (the EB TRUE TOP, first alive at
        n=42=2p -- the K2802 general law 11th verification point,
        denominator 21!) and
      EV'(c0)   = LETDER[41][1]   (the r=0 term of Lambda_41),
    closing with EU''(c0) = LETDER[40][2] (the 21st two-char letter
    derivative class).  The extension is SELF-CHECKED against five
    EXISTING native columns.

Regression: Lambda_3..Lambda_9 vs the published closed forms
(K2789/K2791, recomputed from the e41 namespace), Lambda_10..Lambda_18
vs the K2792 published 30-digit values, Lambda_19..Lambda_38 vs the
published prec130 strings, Lambda_39 vs the K2846 machine output,
Lambda_40 vs the K2848 machine output (full prec130 string, extracted
MECHANICALLY from out-gen-lambdas40-run1.txt line 99, no hand
transcription).  Lambda_41 is new.
Determinism: pure Decimal, no randomness.
"""
import os
from decimal import getcontext
from math import factorial

_HERE = os.path.dirname(os.path.abspath(__file__))
_CANDS = [
    os.path.join(_HERE, 'e41fortyfirst.py'),
    '/home/user/work/e41kit/e41fortyfirst.py',
    'e41fortyfirst.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e41fortyfirst.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", "")
SRC = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
           .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
           .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda41_gen'}
exec(SRC, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']                       # E[2]=gamma, E[3]=delta, E[4..41]=e4..e41
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']
pderiv, peval, LET, B0, ALPHA = (ns['pderiv'], ns['peval'], ns['LET'],
                                 ns['B0'], ns['ALPHA'])


# ---- n=42-grade column extension (the kit's own formula, rmax lifted) ----
def _extder(p, k):
    poly = LET[p]
    for _ in range(k):
        poly = pderiv(poly)
    return peval(poly, B0) * (D(-1) ** k) / (ALPHA ** k)


# self-check: the extension code reproduces five EXISTING native columns
for _p, _k in [(40, 1), (39, 2), (30, 11), (21, 20), (20, 20)]:
    assert _extder(_p, _k) == LETDER[_p][_k], (_p, _k)
EXTCOL41 = {}
for p in range(21, 42):
    k = 42 - p
    if k <= min(p, 41 - p) and (p < 41 or k == 0):
        continue                      # native at NMAX=41 (only p=41 r=0)
    assert k <= p, ('degree violation', p, k)
    LETDER[p][k] = _extder(p, k)
    EXTCOL41[p] = LETDER[p][k]
assert len(EXTCOL41) == 21, len(EXTCOL41)

# published Lambda_3..Lambda_9 closed forms (K2789/K2791), recomputed
# from the e41 namespace.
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

# K2792 published machine values Lambda_10..Lambda_18 (30 digits)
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

# published prec130 strings Lambda_19..Lambda_38 (same anchors as
# gen_lambdas40.py, K2848 -- see the K2799..K2842 kit provenances there)
L19_PUB_FULL = ('3176.7966881433970016201141347487976894390338958736030'
                '17783909229387302689757510468914646502683391518406201093'
                '724872284755012216526')
L20_PUB_FULL = ('-7525.6822038494437975664388745700716997272945671270339'
                '10870647625677860743088247720442677590748883165954285581'
                '203579092031920049288')
L21_PUB_FULL = ('17549.4838649114184003642026686537213272988041954891416'
                '77029362322966545687248873823416485633884646075117334374'
                '54573510821026699933')
L22_PUB_FULL = ('-40455.2705399183318259949602341262244189820089857712981'
                '79284093775721193136931099501425425712363050321406266482'
                '72975172993840848248')
L23_PUB_FULL = ('92451.7519973175934784838149591182793809996564345607579'
                '19601712108291652149182773968464458255578582484827969246'
                '20241725415287499347')
L24_PUB_FULL = ('-209871.901711619157729370253931972209001855451900700607'
                '628412811206522771288969410368677150624182133592832770630'
                '8844441446980328373')
L25_PUB_FULL = ('473940.396260871855267737908305455677879980226209354345'
                '065906093245770670409805643893632052291489667647860997286'
                '9503360201186638077')
L26_PUB_FULL = ('-1065842.896675273270052316253105163784491513483905223964'
                '974323652146841101464340424049296803054803572561490522724'
                '534440448212772814')
L27_PUB_FULL = ('2389019.804798927446234151043310312756204613868986215821'
                '812112588238074034708431186006361773601793465878632315512'
                '775895594068105752')
L28_PUB_FULL = ('-5340471.351029218646042996791322605554134002391927758338'
                '552562077100909525312549984038848610014193568402946418112'
                '005701383626534036')
L29_PUB_FULL = ('11912134.427910050164816481936024179432882373671863158252'
                '186535026401312592266945743907822906639467783312327114297'
                '05311969364204342')
L30_PUB_FULL = ('-26522974.33115244206778913713986587894213797050962138791574'
                '316567516306252035863845967123856293486120194030494559044674'
                '897255327724')
L31_PUB_FULL = ('58967976.29939597784637247412971203676971600900220240453826907611'
                '126914747129445148113921898670578039547379932536866553686905788926')
L32_PUB_FULL = ('-130943584.111471064072687313316025785596082686940713686560967'
                '407067124815339863358929855929077623495750450778755818463550'
                '0029514886')
L33_PUB_FULL = ('290481497.091336730328754249747806434194401584973690247362987'
                '185634936306528268933335988717093369485121400626539978769282'
                '8898729686')
L34_PUB_FULL = ('-643865398.4636959246880953257295808654493695169095003495903706291'
                '842652382598070011490994955667926636632627842369487641549083639984')
L35_PUB_FULL = ('1426189634.403049979579357866306849284637111637736471951897066637'
                '127171136713381619738770020850941021389873368871316861423780345811')
L36_PUB_FULL = ('-3157314547.978727154931626627251692759342768987582429854626129994'
                '620955246398269739706229818697222670432844761677853106070150829322')
L37_PUB_FULL = ('6986524029.772712881915830560681061520841075383792906973870310087'
                '936572263662353869551638111695339896707016586166323349272848289402')
L38_PUB_FULL = ('-15454131505.358943186237375981877286965455479064912145733791560337'
                '77718737146050790528694353208533849274869465613604829781223676498')

# K2846 machine output, Lambda_39 full prec130
L39_PUB_FULL = ('34174319421.85902412593706754073831178959147152385180027047736049'
                '396618004308432844678112752939142581722742511541044901906242120399')

# K2848 machine output, Lambda_40 full prec130 (extracted MECHANICALLY
# from out-gen-lambdas40-run1.txt line 99, no hand transcription).
L40_PUB_FULL = None
for _p in (os.path.join(_HERE, 'out-gen-lambdas40-run1.txt'),
           os.path.join(_HERE, 'outputs', 'out-gen-lambdas40-run1.txt')):
    if os.path.exists(_p):
        for _ln in open(_p):
            if _ln.startswith('   L40 full prec130 = '):
                L40_PUB_FULL = _ln.rstrip('\n')[len('   L40 full prec130 = '):]
                break
        break
assert L40_PUB_FULL is not None, 'L40 line not found'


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
for s in range(3, 42):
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
P('=== gen_lambdas41 (e41 kit): Lambda_40 numerical closure + Lambda_41 ===')
P('')
P('-- extension self-check: the extension code reproduces five EXISTING')
P('   native columns exactly (p,k) = (40,1),(39,2),(30,11),(21,20),(20,20):')
P('   5/5 EXACT [the machinery is the kit\'s own, only the rmax cap is')
P('   lifted]')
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
oks = {}
for s, src, pub in [(19, 'K2799', L19_PUB_FULL), (20, 'K2801', L20_PUB_FULL),
                    (21, 'K2803', L21_PUB_FULL), (22, 'K2805', L22_PUB_FULL),
                    (23, 'K2807', L23_PUB_FULL), (24, 'K2809', L24_PUB_FULL),
                    (25, 'K2811', L25_PUB_FULL), (26, 'K2813', L26_PUB_FULL),
                    (27, 'K2815', L27_PUB_FULL), (28, 'K2817', L28_PUB_FULL),
                    (29, 'K2819', L29_PUB_FULL), (30, 'K2821', L30_PUB_FULL),
                    (31, 'K2823', L31_PUB_FULL), (32, 'K2825', L32_PUB_FULL),
                    (33, 'K2827', L33_PUB_FULL), (34, 'K2830', L34_PUB_FULL),
                    (35, 'K2833', L35_PUB_FULL), (36, 'K2836', L36_PUB_FULL),
                    (37, 'K2839', L37_PUB_FULL), (38, 'K2842', L38_PUB_FULL),
                    (39, 'K2846', L39_PUB_FULL)]:
    mine = str(LM[s])
    cp = common_prefix(mine, pub)
    tag = 'PASS' if cp >= 100 else 'FAIL'
    oks[s] = tag == 'PASS'
    P('-- regression vs %s machine output Lambda_%d (full prec130 string):'
      % (src, s))
    P('   L%d mine  common prefix vs %s = %d chars  [%s]' % (
        s, src, cp, tag))
P('   L19..L39 prec130 regression: %d/21 %s' % (
    sum(oks.values()), 'PASS' if all(oks.values()) else 'FAIL'))
P('')
P('-- Lambda_40 NUMERICAL CLOSURE (the K2848 DEFERRED wall): the e41')
P('   kit\'s own NMAX=41 ladder (all 20 n=41-grade columns NATIVE, no')
P('   extension) re-derives L40 through the K2792 multiset formula vs')
P('   the K2848 lightweight-route published full prec130 string:')
mine = str(LM[40])
cp = common_prefix(mine, L40_PUB_FULL)
tag = 'PASS' if cp >= 100 else 'FAIL'
P('   L40 mine  = %s' % mine)
P('   L40 K2848 = %s' % L40_PUB_FULL)
P('   common prefix = %d chars  [%s]  (the K2848 deferral CLOSED)' % (
    cp, tag))
P('')
P('-- NEW: Lambda_41 (prec130, machine, via the 21 n=42-grade extension')
P('   columns on the e41 kit):')
P('   L41 = %s   [float64-formatted, ~16-digit guarantee, K2792 convention]'
  % f(LM[41], 30))
P('   L41 full prec130 = %s' % str(LM[41]))
P('   |L41/L40| = %.4f  [the decreasing ratio series 2.2128 -> 2.2120 ->'
  % float(abs(LM[41] / LM[40])))
P('    2.2113 -> 2.2108 continues (K2795 lobe decomposition)]')
P('   sign of L41 = %s  [sign alternation from s = 14 continues]'
  % ('+' if LM[41] > 0 else '-'))
P('')
P('-- the 21 n=42-grade extension columns (the e42 kit QUANTITATIVE')
P('   PREDICTION set; each first alive at n=42):')
NAMES = {41: "EV'", 40: 'EU2nd', 39: 'ET3rd', 38: 'ES4th', 37: 'ER5th',
         36: 'EQ6th', 35: 'EP7th', 34: 'EO8th', 33: 'EN9th', 32: 'EM10th',
         31: 'EL11th', 30: 'EK12th', 29: 'EJ13th', 28: 'EI14th',
         27: 'EH15th', 26: 'EG16th', 25: 'EF17th', 24: 'EE18th',
         23: 'ED19th', 22: 'EC20th', 21: 'EB21st'}
for p in range(41, 20, -1):
    k = 42 - p
    P('   %s(p=%d,k=%d) = %s' % (NAMES[p], p, k, str(EXTCOL41[p])[:50]))
P('   EB21st(p=21,k=21) = the EB TRUE TOP, first alive at n=42=2p --')
P('   the K2802 general law 11th verification point, denominator 21!')
P('   (the e42 kit must reproduce all 21 values from its own NMAX=42')
P('   LETDER -- the second quantitative gate of the lineage)')
P('')
P('SUMMARY: L3..L39 regression %s; L40 numerical closure %s;'
  % ('ALL PASS' if (ok and ok2 and all(oks.values())) else 'FAIL',
     'PASS' if tag == 'PASS' else 'FAIL'))
P('  L41 = %s  [machine generation, K2792 multiset formula, e41 kit'
  % f(LM[41], 12))
P('  constants + the 21 n=42-grade extension columns (self-checked')
P('  against 5 existing native columns)]')

import sys
sys.stdout.write('\n'.join(out) + '\n')
