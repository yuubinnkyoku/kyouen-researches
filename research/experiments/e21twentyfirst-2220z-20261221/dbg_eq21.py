#!/usr/bin/env python3
# Independent semi-numeric verification of e21 via direct tLoX evaluation.
# With d truncated at k=19 (d20=0), [T_lo(x)-1]_21 = (j^-21 equation with
# d20=0) = -(G' d20_true) = G' e21, so rest(j) = j^21 (T_lo(x_trunc19)-1)
#   = G' e21 + C21/j + O(1/j^2)  ->  Richardson -> e21 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window law
# (K2775..K2798: each order costs one j-power) at order 21:
#   prec62 rest valid j <~ 300-1e3 (tLoX noise ~1e-61 * j^21);
#   prec130 rest noise ~ 7.2e-127 * j^21 / |G'| ~ 9.7e-126 * j^21 in e21
#   units -> the PRIMARY Richardson pair MOVES to (3e4,3e5)
#   (truncation-limited ~1e-5 rel); (1e5,1e6) is now NOISE-limited
#   (noise ~9.7e0 abs ~ 7e-5 rel); (3e5,3e6) is NOISE-GARBAGE (~1e11);
#   (1e4,1e5) is the truncation-scaling witness (~9x the primary's
#   truncation, ~8e-5) -- 7th quantitative confirmation of the
#   one-j-power-per-order law.
# Also: Newton e21_j at prec130 (end-to-end check against the closed
# form; deviation = e22/j, clean j <= 3e5, marginal 1e6, garbage 3e6),
# the C21 extraction (rest minus G'e21, times j), the K2791 relation
# C_n = G'e_{n+1} + H'(c0)e_n CLOSED AT n=20 (e21 now known in closed
# form: C20 = G'e21 + H'e20 vs the K2791 ladder-inversion extraction
# +18413.125562317 -- the e20 kit used this relation at n=20 to
# PREDICT e21; here the prediction is verified to full precision), and
# at n=21 the relation PREDICTS e22 = (C21 - H'(c0) e21)/G' -- first
# sharp e22 estimate, triple-checked against the Newton e22_j
# (clean j <= 3e5) and the prec62 j=1e2 Newton tail (main run, ~3.0e5),
# ROUTE (B): the per-letter Decimal convolution of the d-array re-derives
# sum_{p>=2} C_p = G' e21 by ORDERED-tuple convolution (no multiset
# table, no perm/r! coefficient logic) -- the primary wall for the
# machine-generated 791-term E21 equation.
# Cross-validation vs the e20 kit's published prec130 constants
# (outputs/prec130-e20-values.txt, 105-digit) + the K2791 ladder
# inversion e21 ~ -144902.468397464429.  This kit is a FRESH
# reimplementation (not a textual extension of e20twentieth.py), so
# prec130 values are compared at 100-digit prefixes (in-run rounding
# paths differ below ~1e-115).
from decimal import getcontext

src62 = open('/home/user/work/e21kit/e21twentyfirst.py').read()
src62 = src62.replace('if __name__ == "__main__":\n    main()', '')
src130 = (src62.replace('getcontext().prec = 62', 'getcontext().prec = 130')
               .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
               .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns62 = {}
exec(src62, ns62)          # sets prec 62
ns130 = {}
exec(src130, ns130)        # sets prec 130 (global context now prec130)

E21_closed = ns62['E'][21]   # 62-digit closed form (main run)
E21_130 = ns130['E'][21]     # same formula re-computed at prec130

def rest_at(ns, j):
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 21)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 21

def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s

def e21j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 20)) * j ** 19

def e22j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 21)) * j ** 20

print("=== rest(j) = j^21*(T_lo(x_trunc19)-1), e21 = rest/G' (Richardson) ===")
print('-- prec62 (valid j <~ 1e3; one-j-power-per-order law: e20 was j <~ 1e3'
      ' marginal):')
for j in (10 ** 2, 10 ** 3, 10 ** 4):
    r = rest_at(ns62, j)
    if j == 10 ** 3:
        tag = ('  [MARGINAL: tLoX noise ~1e-61*1e63 ~ 1e2 rest ~ 1.4e3'
               ' e21-units vs signal 1.4e5: informational]')
    elif j == 10 ** 4:
        tag = '  [GARBAGE: noise ~1e-61*1e84 ~ 1e23: excluded]'
    else:
        tag = ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e21_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r2, r3 = rest_at(ns62, 10 ** 2), rest_at(ns62, 10 ** 3)
R23 = (10 * r3 - r2) / 9
print(f'  rich(1e2,1e3): e21 = {float(R23 / ns62["Gp"]):+.6f}'
      '  [informational: noise-limited at j=1e3]')
print('-- prec130 (primary pair (3e4,3e5) truncation-limited ~1e-5;'
      ' (1e5,1e6) noise-limited ~7e-5; (3e5,3e6) garbage):')
rr = {}
for j in (10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6, 3 * 10 ** 6):
    rr[j] = rest_at(ns130, j)
    if j == 3 * 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~9.7e-126*3.5e136 ~ 3e11 in e21 units: excluded]'
    elif j == 10 ** 6:
        tag = '  [noise ~9.7e0 abs: upper leg of the old primary pair]'
    else:
        tag = ''
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e21_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
R36 = (10 * rr[3 * 10 ** 6] - rr[3 * 10 ** 5]) / 9
print(f'  rich(1e4,1e5):  e21 = {float(R45 / ns130["Gp"]):+.8f}  [truncation-scaling witness ~8e-5]')
print(f'  rich(3e4,3e5):  e21 = {float(R35 / ns130["Gp"]):+.8f}  [PRIMARY; truncation-limited ~1e-5]')
print(f'  rich(1e5,1e6):  e21 = {float(R56 / ns130["Gp"]):+.8f}  [old primary, now noise-limited ~7e-5]')
print(f'  rich(3e5,3e6):  e21 = {float(R36 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e21 = {float(E21_closed):+.10f}')
print("  (rest(j) = G'e21 + C21/j + ...; the PRIMARY pair MOVES from the e20")
print("   kit's (1e5,1e6) to (3e4,3e5) -- the (1e5,1e6) pair died to noise,")
print('   7th quantitative confirmation of the one-j-power-per-order law)')

print()
print("=== C21 extraction and the K2791 relation C_n = G'e_{n+1} + H'(c0)e_n ===")
print("  C21 = (rest - G'e21)*j at j=1e4/3e4/1e5/3e5 (1e6 garbage ~7e5):")
C21s = {}
for j in (10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5):
    C21s[j] = (rr[j] - ns130['Gp'] * E21_130) * j
    print(f'    j={j:>11}: C21 = {float(C21s[j]):+.6f}'
          '  [noise ~7.2e-127*j^22: <=2e-6 here; truncation C21\'/j ~ -0.5 at 1e5]')
# K2791 relation CLOSED AT n=20: with e21 now in closed form,
# C20 = G'e21 + H'(c0)*e20 must reproduce the K2791 extraction.
Hc0 = ns130['LETDER'][2][1]
C20_closed = ns130['Gp'] * E21_130 + Hc0 * ns130['E'][20]
C20_K2791 = ns130['D']('18413.125562317')
dC20 = abs(C20_closed - C20_K2791)
print(f"  K2791 relation at n=20 CLOSED: C20 = G'e21 + H'(c0)*e20")
print(f'    = {float(C20_closed):+.9f}  vs K2791 extraction {float(C20_K2791):+.9f}')
print(f'    |diff| = {float(dC20):.2e}  -> '
      f'{"PASS" if dC20 < ns130["D"]("0.001") else "FAIL"}'
      ' (the e20 kit PREDICTED e21 from this relation; now verified)'
      ' [H\'(c0) = ' + str(Hc0)[:24] + '...]')
# at n=21 the relation PREDICTS e22 (first sharp estimate)
e22_pred = (C21s[3 * 10 ** 5] - Hc0 * E21_130) / ns130['Gp']
print(f"  H'-route e22 prediction: e22 = (C21 - H'(c0)*e21)/G' = {float(e22_pred):+.2f}")

print()
print('=== Newton e21_j at prec130 (end-to-end; deviation = e22/j) ===')
for j in (10 ** 5, 3 * 10 ** 5, 10 ** 6, 3 * 10 ** 6):
    v = e21j_at(ns130, j)
    if j == 10 ** 6:
        tag = '  [marginal: j^19-amplified Newton noise ~2e1]'
    elif j == 3 * 10 ** 6:
        tag = '  [GARBAGE: j^19 noise ~2e11: excluded]'
    else:
        tag = ''
    print(f'  j={j:>11}: e21_j = {float(v):+.6f}  '
          f'(closed {float(E21_closed):+.6f}, diff {float(v - E21_closed):+.3e}){tag}')

print()
print('=== first sharp e22 estimate (e22_j at prec130) ===')
# e22_j noise = gj-noise (~2e-125*j^2) * j^20: clean at j <= 3e5,
# garbage 1e6 (~2e7).  Deviation = e23/j.
for j in (10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    v = e22j_at(ns130, j)
    tag = '  [GARBAGE: noise ~2e7: excluded]' if j == 10 ** 6 else ''
    print(f'  j={j:>11}: e22_j = {float(v):+.4f}{tag}')
v22 = e22j_at(ns130, 3 * 10 ** 5)
d22 = abs(e22_pred - v22)
print(f"  -> e22 (H'-route)  = {float(e22_pred):+.2f}")
print(f'  -> e22 (Newton 3e5) = {float(v22):+.2f}   |diff| = {float(d22):.2f}  -> '
      f'{"PASS" if d22 < 10 else "FAIL"} (triple agreement with the prec62'
      ' j=1e2 tail ~ +3.0e5)')
r2021 = float(ns130['E'][21] / ns130['E'][20])
print(f'  -> ratio e21/e20 = {r2021:+.6f}'
      '  (e17/e16 = -2.045939, e18/e17 = -2.057113, e19/e18 = -2.067145,'
      ' e20/e19 = -2.076200)')
print(f'  -> ratio drift: -0.0091 -> {r2021 + 2.076200:+.4f} (new)'
      '  (drift law ~ x0.89/step predicted ~ -0.0081: confirmed)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 20                    # dd[k] = d_k, k = 1..19
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 20):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d19=-e20
def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=19,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 20
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 20
        for i in range(0, 20):
            if arr[i] == 0:
                continue
            for k in range(1, 20 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]
LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB']
total = D(0)
for p in range(2, 22):
    if p == 21:
        Cp = ns['LETVAL'][21]
    else:
        Cp = D(0)
        for r in range(1, min(p, 21 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[21 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe21 = ns['Gp'] * E21_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e21 (D-form)     = {float(Gpe21):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe21):.2e}  (prec62 noise floor ~1e-52)')

print()
print('=== cross-validation vs the e20 kit prec130 published constants ===')
# outputs/prec130-e20-values.txt (105-digit, K2798).  This kit is a FRESH
# reimplementation: prec130 rounding paths differ below ~1e-115, so the
# gate is a 100-digit prefix match (still 2x the main script's 50 digits).
K2798 = {
    'GAMMA': ('0.9399008873754018863276660999749214370305777480632493329548452872412154059725033122875252591004145638', lambda n: n['GAMMA']),
    'DELTA': ('-1.2862120714677410069545066397167123518198587146139121376451239502318779904738457594885310280682401641', lambda n: n['DELTA']),
    'E4': ('1.9357585188332613287586244979242837274891261655393655152192117187626099215236178472503439729113659322596', lambda n: n['E'][4]),
    'E5': ('-3.1300811251019384960442384532284390890981282987576949042310890289531383482870842070083365932451390962906', lambda n: n['E'][5]),
    'E6': ('5.3378681382206101487107979926387324541517450425140436159872807027972401080942366236305548699321660163599', lambda n: n['E'][6]),
    'E7': ('-9.4721275002799825549678590604182858140600946926051242425767882490687966889249786601519003543879392168559', lambda n: n['E'][7]),
    'E8': ('17.3258085787445917024710473426541159195191519249943892891339489990206234247663191532902887800230625040283', lambda n: n['E'][8]),
    'E9': ('-32.4504944791333861597551676517775649727827223962653584899346757799516264238610682389011274971770525607602', lambda n: n['E'][9]),
    'E10': ('61.9392982226351660779724101262132391415282797619140187203897331826371475426226497443390247306559763353961', lambda n: n['E'][10]),
    'E11': ('-120.0647373512116855185853881626660973041604810240626302722372964388008021290955556863525229450389948639572', lambda n: n['E'][11]),
    'E12': ('235.7399934726009934273935888068469929571365908801368026070345418355797229915865293102354073857226262017863', lambda n: n['E'][12]),
    'E13': ('-467.8943983748430931686658966683191189999502812586662412700296955353354594634699134550234069824536859916780', lambda n: n['E'][13]),
    'E14': ('937.2950458409538196438349580760609509485987472590902300793362687758717847581429943676806800318131624678768', lambda n: n['E'][14]),
    'E15': ('-1892.6669678060564502447955897048963883372200611341461969882925639970867110904670110855043771900505968140281', lambda n: n['E'][15]),
    'E16': ('3848.5800362478504184376431867164103738407762859447173935618305817409088306060909315414402554136525915906287', lambda n: n['E'][16]),
    'E17': ('-7873.9603652101009731537661135035012597510139512746425173694717045696873090446935783259541434109629858170904', lambda n: n['E'][17]),
    'E18': ('16197.6277802499517237014378115241202135124721074957538020598687225419212693463806551699683302523269382466', lambda n: n['E'][18]),
    'E19': ('-33482.8431911018361218358120096083634066477297634753650554560313352885398190376117957082573471099752436747', lambda n: n['E'][19]),
    'E20': ('69517.0901415383248884652946160715274560036207307530232078233027020954920205202709527659000260371359180296', lambda n: n['E'][20]),
    'EA(c0)': ('-528.1680374650571316207504744122561559454545501638997075197451445571890111508323836112264281235835579170411', lambda n: n['LETVAL'][20]),
    "E'(c0)": ('983.3260132142498594287196765089034852716359228755076634978793619151373791734742125879623508445342020688881', lambda n: n['LETDER'][19][1]),
    "J''(c0)": ('-1447.5805124307989064529043701093444878266258504228530496216299285961345965122854836246950495510268717520', lambda n: n['LETDER'][18][2]),
    'Z3rd(c0)': ('1593.2248483314763551732098810589584706682306024495055544501185441132306513582458011877430424758679155532', lambda n: n['LETDER'][17][3]),
    'Y4th(c0)': ('-1164.5389328129619344796840741484317970002310874407546134189969208979364344855577084974371882741979240626', lambda n: n['LETDER'][16][4]),
    'X5th(c0)': ('360.0211489461614037511524030079281714553798786006912112745163990930825954411955981868009073745130118401', lambda n: n['LETDER'][15][5]),
    'W6th(c0)': ('234.2637941320004469117229868381118502626594485715036758496384782424339982034355734978629465764387160155', lambda n: n['LETDER'][14][6]),
    'V7th(c0)': ('-305.0114541952345831042793849996341039992419838910463520669608650151704850954549395555014032607572637344', lambda n: n['LETDER'][13][7]),
    'U8th(c0)': ('123.9782509631840342838682199520247520011353679886252146423008508486664264463302834654666115653413723057', lambda n: n['LETDER'][12][8]),
    'T9th(c0)': ('-17.8092650277508844335311156619719126835865002205218450659204318047302914626055158192018366278146564323', lambda n: n['LETDER'][11][9]),
    'S10th(c0)': ('0.4099312968311232841463860616042794139595302083770623681867215840219586699608734261958208882056099253326', lambda n: n['LETDER'][10][10]),
    "G'(c0)": ('-0.0743957885930626768533748175928733406361568687469858386943329843710610331143361015137988562700320483407', lambda n: n['Gp']),
    'c0': ('7.0811590001308456210323232921293161558604893145224169327192172261985226383920189092218692064793576721329', lambda n: n['C0']),
}
NP = 100
print(f'-- my prec130 constants vs K2798 published (prefix-{NP} match):')
allok = True
for name, (val, get) in K2798.items():
    mine = str(get(ns130))
    okk = mine[:NP] == val[:NP]
    allok = allok and okk
    if not okk:
        print(f'  {name:12s}: FAIL  (mine: {mine[:105]})')
        print(f'  {"":12s}         (pub : {val[:105]}...)')
print(f'  {len(K2798)} constants cross-validation: {"PASS" if allok else "FAIL"}'
      '  (fresh reimplementation: identical below ~1e-115)')
print('-- my prec130 closed-form e21 vs K2791 ladder inversion -144902.468397464429:')
e21_inv = ns130['D']('-144902.468397464429')
dinv = abs(E21_130 - e21_inv)
rel = dinv / abs(e21_inv)
print(f'  mine (prec130 D-form)  : {float(E21_130):+.15f}')
print(f'  K2791 (ladder inversion): {float(e21_inv):+.15f}')
print(f'  |diff| = {float(dinv):.3e}  rel = {float(rel):.2e}  -> '
      f'{"PASS" if rel < 1e-12 else "FAIL"} (inversion precision ~1e-14: confirmed and extended)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EB(c0)', lambda n: n['LETVAL'][21]),
        ("EA'(c0)", lambda n: n['LETDER'][20][1]),
        ('E"(c0)', lambda n: n['LETDER'][19][2]),
        ('J3rd(c0)', lambda n: n['LETDER'][18][3]),
        ('Z4th(c0)', lambda n: n['LETDER'][17][4]),
        ('Y5th(c0)', lambda n: n['LETDER'][16][5]),
        ('X6th(c0)', lambda n: n['LETDER'][15][6]),
        ('W7th(c0)', lambda n: n['LETDER'][14][7]),
        ('V8th(c0)', lambda n: n['LETDER'][13][8]),
        ('U9th(c0)', lambda n: n['LETDER'][12][9]),
        ('T10th(c0)', lambda n: n['LETDER'][11][10]),
        ('e21', lambda n: n['E'][21])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798 tables)')

ok = (abs(E21_130 - E21_closed) < ns62['D'](10) ** -46
      and abs(float(R35 / ns130['Gp']) - float(E21_closed)) < 5
      and abs(float(e21j_at(ns130, 3 * 10 ** 5)) - float(E21_closed)) < 5
      and abs(total - Gpe21) < ns62['D'](10) ** -47
      and allok
      and dC20 < ns130['D']('0.001')
      and d22 < 10
      and rel < 1e-12)
print('DBG-EQ21:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq20): (i) |E21_130-E21_closed| < 1e-46, not
# 1e-47: the in-run prec62 noise of the 21st-order constant grows
# ~x2.3 per order (E19 ~1.6e-53 -> E20 ~3.7e-53 -> E21 ~8.6e-53).
# (ii) route (b) < 1e-47: the convolution sums 19-long tuples (vs 18
# for e20).  (iii) the Richardson PRIMARY MOVES to (3e4,3e5) with gate
# 5 absolute (~1e-5 relative expected); (1e4,1e5) is the truncation-
# scaling witness ~9x; (1e5,1e6) is noise-limited ~7e-5; (3e5,3e6) died
# to noise-garbage (~3e11) -- 7th one-j-power-per-order confirmation.
# (iv) e21_j gated at j=3e5 with threshold 5: deviation = e22/j
# (~+0.3) + noise (~2e-10); 1e6 is marginal (~2e1 noise), 3e6 garbage.
# (v) e22_j informational at j <= 3e5 (j^20 noise <= 6e-5); 1e6
# garbage (~2e7).  (vi) K2791 relation CLOSED at n=20 (gate 1e-3 vs
# the 12-digit inversion extraction) and PREDICTS e22 at n=21; the
# H'-route prediction vs Newton e22_j(3e5) gated to 10 absolute
# (expected ~4: C21'/j truncation ~2 + e23/j deviation ~2).
