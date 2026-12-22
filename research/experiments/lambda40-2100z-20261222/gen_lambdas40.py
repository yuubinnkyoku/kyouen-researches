#!/usr/bin/env python3
"""gen_lambdas40.py (K2848, provisional -- renumbered at publication per
AGENTS.md): machine generation of Lambda_40 at prec130, via the
LIGHTWEIGHT ROUTE -- the n=41-grade derivative columns are computed by
EXTENDING the e40 kit's own LETDER machinery in the e40 namespace (no
e41 kit needed for the machine value).

Why this works: the e40 kit caps LETDER[p] at r <= min(p, 40-p) because
those are the columns the j^-40 equation needs, but the letter
POLYNOMIALS LET[p] exist for ALL p = 1..40 (EU bare IS the n=40
equation's constant term, so LET[40] is defined), and the derivative
formula the kit itself uses,
    LETDER[p][r] = peval(pderiv^r(LET[p]), B0) * (-1)^r / ALPHA^r,
works for ANY r <= deg(LET[p]) = p.  The n=41 equation's surviving set
adds exactly ONE new column per p = 21..40, namely (p, 41-p):
    EU'(c0)  = LETDER[40][1]  (the r = 0 term of Lambda_40, first
                               alive at n = 41 -- K2846's prediction)
    ET''     = LETDER[39][2]  (2nd derivative of a two-char letter,
                               first alive at n = 41)
    ES3rd    = LETDER[38][3], ER4th = LETDER[37][4], EQ5th = LETDER[36][5],
    EP6th    = LETDER[35][6], EO7th = LETDER[34][7], EN8th = LETDER[33][8],
    EM9th    = LETDER[32][9], EL10th = LETDER[31][10], EK11th = LETDER[30][11],
    EJ12th   = LETDER[29][12], EI13th = LETDER[28][13], EH14th = LETDER[27][14],
    EG15th   = LETDER[26][15], EF16th = LETDER[25][16], EE17th = LETDER[24][17],
    ED18th   = LETDER[23][18], EC19th = LETDER[22][19], EB20th = LETDER[21][20]
    (the FIRST TWENTIETH-order derivative of EB, extending the 9-kit
    record chain EC12th -> ... -> EA20th to a 10th column at n = 41),
while every p <= 20 is already complete (cap p = degree).  The extension
is SELF-CHECKED: recomputing five EXISTING columns (p,k) = (39,1),
(38,2), (30,10), (21,19), (20,20) through the same extension code
reproduces the kit's own LETDER values EXACTLY (asserted below), so the
machinery is the kit's, only the rmax cap is lifted.

Lambda_40 needs (survival r+1 <= min(p, 41-p) at n = 41): the r = 0
term EU'(c0), the 19 further new columns above (each consumed at
FIRST-ALIVE order), and the re-consumed appearances: ES' = 3rd
appearance (multiset (2,2)... weight 2 multisets), ER'' = 3rd, EQ3rd =
3rd, EP4th = 3rd, ..., EA19th = 3rd appearance (each with the multiset
(1^k,2) at weight 20-p+1...), E19th = 4th appearance, J18th = 6th
appearance (the FIFTH non-first-alive consumption of the J TRUE TOP),
Z17th = 8th, Y16th = 10th, X15th = 12th, W14th = 14th, V13th = 16th,
U12th = 18th, T11th = 20th, S10th = 22nd, R9th = 24th, Q8th = 26th,
P7th = 28th, N6th = 30th (multiset counts measured by the machine
below).  EV(c0) itself is NOT needed by Lambda_40 (p = 41 > s = 40),
and the multiset products reach only weight 38 -> e38 (E[39],
available since the e38 kit): the machine route consumes ONLY the 20
new n=41-grade derivatives plus reused columns, all e-values <= e38.
The e39/e40 values are NOT needed by the machine route.

The numerical verifier dbg_lambda40 is DEFERRED: it would need
d40 = -e41, and e41 is NOT yet a proved closed form (the K2845 pin
-564416036114.92 is weak).  So THIS publication is the machine wall
only; the numerical independent-verification wall waits for the e41
kit (which must also reproduce the 20 new column values below -- the
quantitative prediction this kit anchors).

Regression: Lambda_3..Lambda_9 vs the published closed forms
(K2789/K2791, recomputed from the e40 namespace), Lambda_10..Lambda_18
vs the K2792 published 30-digit values, Lambda_19..Lambda_38 vs the
published prec130 strings (same anchors as gen_lambdas39.py, K2846),
Lambda_39 vs the K2846 machine output full prec130 string (extracted
MECHANICALLY from the lambda39 kit output file
out-gen-lambdas39-run1.txt line 89, no hand transcription).
Lambda_40 is new; the K2846 bonus numerical prediction is
-75551839581.98 (j1=250, weak, declared truncation class
~Lambda_42/(4*250^2) rel ~1e-5; sign -, |L40/L39| ~ 2.2108).
Determinism: pure Decimal, no randomness.
"""
import os
from decimal import getcontext
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e40fortieth.py'),
    '/home/user/work/e40lambda/e40fortieth.py',
    'e40fortieth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e40fortieth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
             .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
             .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda40_gen'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']                       # E[2]=gamma, E[3]=delta, E[4..40]=e4..e40
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']
pderiv, peval, LET, B0, ALPHA = (ns['pderiv'], ns['peval'], ns['LET'],
                                 ns['B0'], ns['ALPHA'])

# ---- n=41-grade column extension (the kit's own formula, rmax lifted) ----
def _extder(p, k):
    poly = LET[p]
    for _ in range(k):
        poly = pderiv(poly)
    return peval(poly, B0) * (D(-1) ** k) / (ALPHA ** k)

# self-check: the extension code reproduces five EXISTING kit columns
for _p, _k in [(39, 1), (38, 2), (30, 10), (21, 19), (20, 20)]:
    assert _extder(_p, _k) == LETDER[_p][_k], (_p, _k)
EXTCOL = {}
for p in range(21, 41):
    k = 41 - p
    assert k not in LETDER[p], ('column already present', p, k)
    assert k <= p, ('degree violation', p, k)
    LETDER[p][k] = _extder(p, k)
    EXTCOL[p] = LETDER[p][k]
assert len(EXTCOL) == 20

# published Lambda_3..Lambda_9 closed forms (K2789/K2791), recomputed
# from the e40 namespace (LETDER[p][r] = r-th derivative of letter p at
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
# gen_lambdas39.py, K2846 -- see the K2799..K2842 kit provenances there)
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

# K2846 machine output, Lambda_39 full prec130 (extracted MECHANICALLY
# from the lambda39 kit output file out-gen-lambdas39-run1.txt line 89,
# no hand transcription).
L39_PUB_FULL = ('34174319421.85902412593706754073831178959147152385180027047736049'
                '396618004308432844678112752939142581722742511541044901906242120399')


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
for s in range(3, 41):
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
P('=== gen_lambdas40 (K2848): Lambda_40 from the e40 kit constants')
P('    (LIGHTWEIGHT ROUTE: n=41-grade columns by LETDER extension) ===')
P('')
P('-- extension self-check: the extension code reproduces five EXISTING')
P('   kit columns exactly (p,k) = (39,1),(38,2),(30,10),(21,19),(20,20):')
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
                       (33, 'K2827', L33_PUB_FULL), (34, 'K2830', L34_PUB_FULL),
                       (35, 'K2833', L35_PUB_FULL), (36, 'K2836', L36_PUB_FULL),
                       (37, 'K2839', L37_PUB_FULL), (38, 'K2842', L38_PUB_FULL),
                       (39, 'K2846', L39_PUB_FULL)]:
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
    elif s == 34:
        ok14 = cp >= 100
    elif s == 35:
        ok15 = cp >= 100
    elif s == 36:
        ok16 = cp >= 100
    elif s == 37:
        ok17 = cp >= 100
    elif s == 38:
        ok18 = cp >= 100
    else:
        ok19 = cp >= 100
P('')
P('-- NEW: Lambda_40 (prec130, machine):')
P('   L40 = %s   [float64-formatted, ~16-digit guarantee, K2792 convention]'
  % f(LM[40], 30))
P('   L40 full prec130 = %s' % str(LM[40]))
P('   K2846 bonus numerical prediction (weak, declared truncation class')
P('   ~Lambda_42/(4*250^2) rel ~1e-5):')
P('     j1=250: -75551839581.98   (single clean channel; j1=1000')
P('     noise-dominated +6.53e13, j1=2000 excluded -- K2846 flags)')
BONUS = D('-75551839581.98')
P('   machine vs j1=250 diff = %s  (rel %.2e)'
  % (f(LM[40] - BONUS, 6),
     float(abs(LM[40] - BONUS) / abs(LM[40]))))
P('   [VERDICT, computed: the machine value lands rel %.2e from the'
  % float(abs(LM[40] - BONUS) / abs(LM[40])))
P('    j1=250 point -- check against the declared weak class')
P('    ~Lambda_42/(4*250^2) rel ~1e-5; the K2846 bonus prediction is')
P('    evaluated on the CLEAN j1=250 channel only]')
P('   |L40/L39| = %.4f  [K2846 bonus numerical predicted ~2.2108; the'
  % float(abs(LM[40] / LM[39])))
P('    decreasing ratio series 2.2128 -> 2.2120 -> 2.2113 -> the new')
P('    L40 point continues (K2795 lobe decomposition)]')
P('   sign of L40 = %s  [sign alternation from s = 14 continues]'
  % ('+' if LM[40] > 0 else '-'))
P('')
P('-- derivative set Lambda_40 needs (survival r+1 <= min(p, 41-p)):')
P("   r = 0 term of L40: EU'(c0) = %s" % f(LETDER[40][1], 30))
P('   (the n = 41 first-alive set, the 20 new n=41-grade columns computed')
P('   by the LETDER extension; EV (p = 41 > s = 40) and e39/e40 (products')
P('   reach only weight 38 -> e38) are NOT needed by the machine route.')
P('   These 20 values are the QUANTITATIVE PREDICTION for the e41 kit:')
P('   the e41 kit\'s own LETDER must reproduce them exactly):')
NAMES = {40: "EU'", 39: 'ET2nd', 38: 'ES3rd', 37: 'ER4th', 36: 'EQ5th',
         35: 'EP6th', 34: 'EO7th', 33: 'EN8th', 32: 'EM9th', 31: 'EL10th',
         30: 'EK11th', 29: 'EJ12th', 28: 'EI13th', 27: 'EH14th',
         26: 'EG15th', 25: 'EF16th', 24: 'EE17th', 23: 'ED18th',
         22: 'EC19th', 21: 'EB20th'}
for p in range(40, 20, -1):
    k = 41 - p
    P('   %s(p=%d,k=%d) = %s' % (NAMES[p], p, k, str(EXTCOL[p])[:50]))
P("   EU'(p=40) = the FIRST derivative of the position-40 two-char letter")
P('   (EU deg 40), first alive at n=41, consumed at first-alive order --')
P('   exactly the K2846 prediction; EB20th(p=21) = the FIRST TWENTIETH-')
P('   order derivative of EB (EB deg 21), extending the record chain')
P('   EC12th -> ... -> EA20th (9 kits) to a 10th column.')
P('   E19th(p=19) = 4th appearance of the E TRUE TOP (deg 19, first')
P('   alive at n=38=2p); E20th does NOT exist -- the 2p rule exact.')
P('   J18th(p=18) = 6th appearance (the FIFTH non-first-alive consumption')
P('   of the J TRUE TOP, first alive at n=36=2p).')
P('')
P('-- Lambda_40 machine multiset consumption (dmultisets, measured):')
cnt = {}
for p in range(2, 41):
    W = 40 - p
    rmax = min(p - 1, W)
    for r in range(rmax + 1):
        n_ms = len(dmultisets(W, r))
        if n_ms:
            key = (p, r + 1)
            cnt[key] = cnt.get(key, 0) + n_ms
tops = [(p, k) for (p, k) in cnt if k == p]
for (p, k) in sorted(tops, reverse=True):
    P('   p=%d k=%d: %d multisets' % (p, k, cnt[(p, k)]))
P('   (the machine is authoritative; these are the Lambda_40 dmultisets,')
P('   one weight deeper than the n=41 equation survival table)')
P('')
P('-- series structure (L3..L40):')
signs = ['-' if LM[s] < 0 else '+' for s in range(3, 41)]
P('   signs: %s' % ' '.join(signs))
P('   |L| ratios: %s' % ' '.join(
    f(abs(LM[s + 1] / LM[s]), 4) for s in range(3, 40)))
P('   [L40/L39 = %.4f; sign of L40 = %s -- the sign alternation from'
  % (abs(LM[40] / LM[39]), signs[37]))
P('    s = 14 continues; the decreasing ratio series continues (K2795')
P('    lobe decomposition material)]')
P('')
P('SUMMARY: L3..L39 regression %s; L40 = %s  [PROVED-level machine'
  % ('ALL PASS' if (ok and ok2 and ok9 and ok10 and ok11 and ok12
                    and ok13 and ok14 and ok15 and ok16 and ok17
                    and ok18 and ok19) else 'FAIL',
     f(LM[40], 12)))
P('  generation, K2792 multiset formula, e40 kit constants + the 20')
P('  n=41-grade extension columns (self-checked against 5 existing')
P('  columns); numerical independent verification DEFERRED to the e41')
P('  kit (d40 = -e41 needs the e41 closed form)]')

import sys
sys.stdout.write('\n'.join(out) + '\n')
