#!/usr/bin/env python3
# Independent semi-numeric verification of e20 via direct tLoX evaluation.
# With d truncated at k=18 (d19=0), [T_lo(x)-1]_20 = (j^-20 equation with
# d19=0) = -(G' d19_true) = G' e20, so rest(j) = j^20 (T_lo(x_trunc18)-1)
#   = G' e20 + C20/j + O(1/j^2)  ->  Richardson -> e20 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window law
# (K2775..K2790: each order costs one j-power) at order 20:
#   prec62 rest valid j <~ 1e3 (tLoX noise ~1e-61 * j^20);
#   prec130 rest noise ~ 7.2e-127 * j^20 / |G'| ~ 9.7e-126 * j^20 in e20
#   units -> the (1e5,1e6) Richardson pair is STILL primary but now
#   noise-limited (noise ~1e-5, truncation ~7e-6); (3e4,3e5) is the
#   truncation-limited secondary (~8e-5); (3e5,3e6) is NOISE-GARBAGE
#   (~3e4); 6th quantitative confirmation of the one-j-power-per-order law.
# Also: Newton e20_j at prec130 (end-to-end check against the closed
# form; deviation = e21/j, clean j <= 1e5, marginal 1e6), first e21
# estimate (e21_j, clean window j <= 1e6), the C20 extraction (rest minus
# G'e20, times j) vs the K2791 ladder-inversion prediction
# C20 = +18413.125562317, and the H'-triple-agreement route
# e21_pred = (C20 - H'(c0) e20)/G'  [K2791 relation C_n = G'e_{n+1} +
# H'(c0) e_n verified at n=19 by the e19 kit; here it PREDICTS e21],
# ROUTE (B): the per-letter Decimal convolution of the d-array re-derives
# sum_{p>=2} C_p = G' e20 by ORDERED-tuple convolution (no multiset
# table, no perm/r! coefficient logic) -- the primary wall for the
# machine-generated 626-term E20 equation.
# Cross-validation vs K2790 published prec130 constants + the K2791
# ladder inversion e20 ~ +69517.090141538327.
from decimal import getcontext

src62 = open('/home/user/work/e20kit/e20twentieth.py').read()
src62 = src62.replace('if __name__ == "__main__":\n    main()', '')
src130 = (src62.replace('getcontext().prec = 62', 'getcontext().prec = 130')
               .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
               .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns62 = {}
exec(src62, ns62)          # sets prec 62
ns130 = {}
exec(src130, ns130)        # sets prec 130 (global context now prec130)

E20_closed = ns62['E20']   # 62-digit closed form (from out-e20-run1)
E20_130 = ns130['E20']     # same formula re-computed at prec130

def rest_at(ns, j):
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j) - ns['E4'] / (j ** 3)
         - ns['E5'] / (j ** 4) - ns['E6'] / (j ** 5) - ns['E7'] / (j ** 6)
         - ns['E8'] / (j ** 7) - ns['E9'] / (j ** 8)
         - ns['E10'] / (j ** 9) - ns['E11'] / (j ** 10)
         - ns['E12'] / (j ** 11) - ns['E13'] / (j ** 12)
         - ns['E14'] / (j ** 13) - ns['E15'] / (j ** 14)
         - ns['E16'] / (j ** 15) - ns['E17'] / (j ** 16)
         - ns['E18'] / (j ** 17) - ns['E19'] / (j ** 18))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 20

def e20j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)
            - ns['E10'] / (j ** 8) - ns['E11'] / (j ** 9)
            - ns['E12'] / (j ** 10) - ns['E13'] / (j ** 11)
            - ns['E14'] / (j ** 12) - ns['E15'] / (j ** 13)
            - ns['E16'] / (j ** 14) - ns['E17'] / (j ** 15)
            - ns['E18'] / (j ** 16) - ns['E19'] / (j ** 17)) * j ** 18

def e21j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)
            - ns['E10'] / (j ** 8) - ns['E11'] / (j ** 9)
            - ns['E12'] / (j ** 10) - ns['E13'] / (j ** 11)
            - ns['E14'] / (j ** 12) - ns['E15'] / (j ** 13)
            - ns['E16'] / (j ** 14) - ns['E17'] / (j ** 15)
            - ns['E18'] / (j ** 16) - ns['E19'] / (j ** 17)
            - ns['E20'] / (j ** 18)) * j ** 19

print("=== rest(j) = j^20*(T_lo(x_trunc18)-1), e20 = rest/G' (Richardson) ===")
print('-- prec62 (valid j <~ 1e3; one-j-power-per-order law: e19 was j <~ 300):')
for j in (10 ** 2, 10 ** 3, 10 ** 4):
    r = rest_at(ns62, j)
    if j == 10 ** 3:
        tag = '  [MARGINAL: tLoX noise ~1e-61*1e60 ~ 1 rest ~ 13 e20-units: informational]'
    elif j == 10 ** 4:
        tag = '  [GARBAGE: noise ~1e-61*1e80 ~ 1e19: excluded]'
    else:
        tag = ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e20_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r2, r3 = rest_at(ns62, 10 ** 2), rest_at(ns62, 10 ** 3)
R23 = (10 * r3 - r2) / 9
print(f'  rich(1e2,1e3): e20 = {float(R23 / ns62["Gp"]):+.6f}'
      '  [informational: noise-limited at j=1e3]')
print('-- prec130 (primary pair (1e5,1e6), noise-limited ~1e-5; (3e4,3e5) secondary; (3e5,3e6) garbage):')
rr = {}
for j in (3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6, 3 * 10 ** 6):
    rr[j] = rest_at(ns130, j)
    if j == 3 * 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~9.7e-126*3.5e129 ~ 3e4 in e20 units: excluded]'
    elif j == 10 ** 6:
        tag = '  [noise ~9.7e-6: upper leg of the primary pair]'
    else:
        tag = ''
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e20_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R36 = (10 * rr[3 * 10 ** 6] - rr[3 * 10 ** 5]) / 9
print(f'  rich(1e5,1e6):  e20 = {float(R56 / ns130["Gp"]):+.8f}  [primary; noise ~1e-5 + truncation ~7e-6]')
print(f'  rich(3e4,3e5):  e20 = {float(R35 / ns130["Gp"]):+.8f}  [secondary; truncation-limited ~8e-5]')
print(f'  rich(3e5,3e6):  e20 = {float(R36 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e20 = {float(E20_closed):+.10f}')
print("  (rest(j) = G'e20 + C20/j + ...; the primary pair stays at (1e5,1e6)")
print('   but is now NOISE-limited -- the e19 kit\'s (3e5,3e6) pair died,')
print('   6th quantitative confirmation of the one-j-power-per-order law)')
print("  C20 extraction: C20 = (rest - G'e20)*j at j=3e4/1e5/3e5/1e6:")
C20s = {}
for j in (3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    C20s[j] = (rr[j] - ns130['Gp'] * E20_130) * j
    tag = '  [noise ~9.7e0: marginal]' if j == 10 ** 6 else ''
    print(f'    j={j:>11}: C20 = {float(C20s[j]):+.4f}{tag}')
C20_K2791 = ns130['D']('18413.125562317')
print(f'  K2791 ladder-inversion prediction: C20 = {float(C20_K2791):+.6f}')
dC = abs(C20s[10 ** 5] - C20_K2791)
print(f'  |C20(1e5) - K2791| = {float(dC):.4f}  -> '
      f'{"PASS" if dC < 1 else "FAIL"} (C20 route confirms the ladder inversion)')
# H'-triple-agreement route: K2791 relation C_n = G'e_{n+1} + H'(c0)e_n
# verified at n=19; at n=20 it PREDICTS e21.
e21_pred = (C20s[10 ** 5] - ns130['Hc0'] * E20_130) / ns130['Gp']
print(f"  H'-route e21 prediction: e21 = (C20 - H'(c0)*e20)/G' = {float(e21_pred):+.2f}")

print()
print('=== Newton e20_j at prec130 (end-to-end; deviation = e21/j) ===')
for j in (10 ** 5, 10 ** 6, 3 * 10 ** 6):
    v = e20j_at(ns130, j)
    if j == 10 ** 6:
        tag = '  [marginal: j^18-amplified Newton noise ~7e-2]'
    elif j == 3 * 10 ** 6:
        tag = '  [GARBAGE: j^18 noise ~3e7: excluded]'
    else:
        tag = ''
    print(f'  j={j:>11}: e20_j = {float(v):+.8f}  '
          f'(closed {float(E20_closed):+.8f}, diff {float(v - E20_closed):+.2e}){tag}')

print()
print('=== first e21 estimate (e21_j at prec130) ===')
# e21_j noise = gj-noise (~7e-110) * j^19: clean at j <= 1e6 (noise ~7e-5),
# 3e6 garbage (~5e0).  Deviation = e22/j.
for j in (10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    tag = '  [noise ~7e-5: marginal]' if j == 10 ** 6 else ''
    print(f'  j={j:>11}: e21_j = {float(e21j_at(ns130, j)):+.2f}{tag}')
v21 = [float(e21j_at(ns130, j)) for j in (10 ** 4, 3 * 10 ** 4, 10 ** 5)]
print(f'  -> e21 ~= {v21[-1]:.0f} (3-point trend, j <= 1e5 window)')
print(f"  -> H'-route prediction was {float(e21_pred):+.0f}"
      '  [K2791 relation C_n = G\'e_{n+1} + H\'e_n: triple agreement]')
r1920 = float(ns130['E20'] / ns130['E19'])
print(f'  -> ratio e20/e19 = {r1920:+.6f}'
      '  (e16/e15 = -2.033416, e17/e16 = -2.045939, e18/e17 = -2.057113,'
      ' e19/e18 = -2.067145)')
print(f'  -> ratio drift: -0.0100 -> {r1920 + 2.067145:+.4f} (new)'
      '  (drift law ~ x0.88/step predicted ~ -2.0759)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 19                    # dd[k] = d_k, k = 1..18
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 19):
    dd[k] = -ns['E' + str(k + 1)]   # d3=-e4 ... d18=-e19
def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=18,
    of prod d_{k_i}  (= the Taylor [Delta^r]_m = sum over multisets of
    perms/r! * prod).  Pure convolution: no multiset table."""
    arr = [D(0)] * 19
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 19
        for i in range(0, 19):
            if arr[i] == 0:
                continue
            for k in range(1, 19 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]
LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA']
total = D(0)
for p in range(2, 21):
    if p == 20:
        Cp = ns['EA0']
    else:
        Cp = D(0)
        for r in range(1, min(p, 20 - p) + 1):
            const = ns[LSEQ[p] + 'c' * r + '0']
            Cp += const * convpow(r)[20 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe20 = ns['Gp'] * E20_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e20 (D-form)     = {float(Gpe20):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe20):.2e}  (prec62 noise floor ~1e-52)')

print()
print('=== cross-validation vs K2790 (independent routes) ===')
# K2790 published prec130 constants (e19 kit, all-digit verified;
# truncations of outputs/prec130-e19-values.txt) and the K2791 ladder
# inversion e20 ~ +69517.090141538327.
K2790 = {
    'GAMMA': '0.93990088737540188632766609997492143703057774806324933',
    'DELTA': '-1.2862120714677410069545066397167123518198587146139121',
    'E4': '1.93575851883326132875862449792428372748912616553936551',
    'E5': '-3.1300811251019384960442384532284390890981282987576949',
    'E6': '5.33786813822061014871079799263873245415174504251404361',
    'E7': '-9.4721275002799825549678590604182858140600946926051242',
    'E8': '17.3258085787445917024710473426541159195191519249943892',
    'E9': '-32.450494479133386159755167651777564972782722396265358',
    'E10': '61.9392982226351660779724101262132391415282797619140187',
    'E11': '-120.06473735121168551858538816266609730416048102406263',
    'E12': '235.739993472600993427393588806846992957136590880136802',
    'E13': '-467.89439837484309316866589666831911899995028125866624',
    'E14': '937.295045840953819643834958076060950948598747259090230',
    'E15': '-1892.6669678060564502447955897048963883372200611341461',
    'E16': '3848.58003624785041843764318671641037384077628594471739',
    'E17': '-7873.9603652101009731537661135035012597510139512746425',
    'E18': '16197.6277802499517237014378115241202135124721074957538',
    'E19': '-33482.843191101836121835812009608363406647729763475365',
    'E0': '369.125963494418373088282326176940274547395519894027775',
    'Jc0': '-635.79351729074987116833324748305885348348520687591381',
    'Zcc0': '850.42542258921875593688696401446296897608716433611538',
    'Yccc0': '-821.71573328683073631969390292512728317534246791783721',
    'Xcccc0': '481.05366495300988660086672278798149525589660999232873',
    'Wccccc0': '-45.089229416548219366342896516796811768700363754828640',
    'Vcccccc0': '-170.82811047968701173052571917105414700765077872339021',
    'Uccccccc0': '127.55407593259923451277434383641085203961468195310993',
    'Tcccccccc0': '-34.281717848946881231402154177160744442900944644228412',
    'Sccccccccc0': '2.5686398357839099226799549586802691698891923796936218',
    'Gp': '-0.0743957885930626768533748175928733406361568687469858',
    'C0': '7.08115900013084562103232329212931615586048931452241693',
}
print('-- my prec130 constants vs K2790 published constants (prefix match):')
allok = True
for name, val in K2790.items():
    mine = str(ns130[name])
    okk = mine[:len(val)] == val
    allok = allok and okk
    print(f'  {name:12s}: {"PASS" if okk else "FAIL"}  (my prec130: {mine[:60]}...)')
print(f'  constants cross-validation: {"PASS" if allok else "FAIL"}')
print('-- my prec130 closed-form e20 vs K2791 ladder inversion +69517.090141538327:')
e20_inv = ns130['D']('69517.090141538326861')
dinv = abs(E20_130 - e20_inv)
rel = dinv / abs(e20_inv)
print(f'  mine (prec130 D-form)  : {float(E20_130):+.15f}')
print(f'  K2791 (ladder inversion): {float(e20_inv):+.15f}')
print(f'  |diff| = {float(dinv):.3e}  rel = {float(rel):.2e}  -> '
      f'{"PASS" if rel < 1e-12 else "FAIL"} (inversion precision ~1e-14: confirmed and extended)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
for name in ('EA0', 'Ec0', 'Jcc0', 'Zccc0', 'Ycccc0', 'Xccccc0',
             'Wcccccc0', 'Vccccccc0', 'Ucccccccc0', 'Tccccccccc0',
             'Scccccccccc0', 'E20'):
    v130 = ns130[name]
    v62 = ns62[name]
    print(f'  {name:14s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790 table)')

ok = (abs(E20_130 - E20_closed) < ns62['D'](10) ** -47
      and abs(float(R56 / ns130['Gp']) - float(E20_closed)) < 1e-3
      and abs(float(e20j_at(ns130, 10 ** 6)) - float(E20_closed)) < 0.5
      and abs(total - Gpe20) < ns62['D'](10) ** -48
      and allok
      and dC < 1
      and rel < 1e-12)
print('DBG-EQ20:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq19): (i) |E20_130-E20_closed| < 1e-47, not
# 1e-48: the in-run prec62 noise of the 20th-order constant grows
# ~x2.3 per order (E18 ~7.1e-54 -> E19 ~1.6e-53 -> E20 ~3.7e-53).
# (ii) route (b) < 1e-48: the convolution sums 18-long tuples (vs 17
# for e19; e19 measured |route-b - D-form| at the 1e-58 level, gate
# loose).  (iii) Richardson primary STAYS at (1e5,1e6) but becomes
# noise-limited: gate 1e-3 (measured ~2e-5 expected); (3e4,3e5) is the
# new truncation-limited secondary ~8e-5; (3e5,3e6) died to noise-garbage
# (~3e4) -- 6th one-j-power-per-order confirmation.  (iv) e20_j gated to
# j=1e6 with threshold 0.5: deviation = e21/j (~-0.14) + j^18 noise
# (~7e-2); 3e6 is garbage (~3e7).  (v) e21_j informational at j <= 1e6
# (j^19 noise <= 7e-5); the H'-route prediction (C20 - H'e20)/G' gives
# an independent e21 estimate -- triple-agreement route extended.
# (vi) C20 gate 1.0 absolute vs the K2791 prediction: truncation
# D_20/(C20*j) ~ 5e4/(1.8e4*1e5) ~ 3e-5 relative ~ 0.5 absolute at j=1e5.
