#!/usr/bin/env python3
# Independent semi-numeric verification of e15 via direct tLoX evaluation.
# With d truncated at k=13 (d14=0), [T_lo(x)-1]_15 = (j^-15 equation with
# d14=0) = -(G' d14_true) = G' e15, so rest(j) = j^15 (T_lo(x_trunc13)-1)
#   = G' e15 + C/j + O(1/j^2)  ->  Richardson -> e15 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124): the prec62 rest
# is only valid for j <~ 1e4 (tLoX noise ~1e-61 * j^15), prec130 up to
# j ~ 3e7 (noise ~5e-127 * j^15; the j=1e8 rest point sits at the noise
# edge, j=1e9 is garbage for the 15th order).
# Also: Newton e15_j at prec130 (end-to-end check against the closed form;
# deviation = e16/j), first e16 estimate (+3848.58, 4-point flat at
# j <= 3e7; the j=1e8 e16_j point is garbage -- Newton tolerance amplified
# by j^14, the K2773 j^13 lesson one order up), ROUTE (B): the per-letter
# Decimal convolution of the d-array re-derives sum_{p>=2} C_p = G' e15 by
# ORDERED-tuple convolution (no multiset table, no perm/r! coefficient
# logic) -- the primary wall for the machine-generated 175-term E15
# equation.
# Cross-validation vs K2774 published constants + recorded e15 ~ -1892.667.
# PLUS: quantitative closure of the K2774 X(c0) preview incident -- the
# recorded R14/R15 residuals at j=1e4 (prec62) share ONE tLoX noise field,
# so the "2 independent estimates" of X(c0) ~ +153.4 were correlated noise;
# excess14*j = excess15 = +72.15, and true X(c0) = +81.2261 (closed form).
from decimal import getcontext

src62 = open('/home/user/work/e10kit/e15fifteenth.py').read()
src62 = src62.replace('if __name__ == "__main__":\n    main()', '')
src130 = (src62.replace('getcontext().prec = 62', 'getcontext().prec = 130')
               .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
               .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns62 = {}
exec(src62, ns62)          # sets prec 62
ns130 = {}
exec(src130, ns130)        # sets prec 130 (global context now prec130)

E15_closed = ns62['E15']   # 62-digit closed form (from out-e15-run2)
E15_130 = ns130['E15']     # same formula re-computed at prec130

def rest_at(ns, j):
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j) - ns['E4'] / (j ** 3)
         - ns['E5'] / (j ** 4) - ns['E6'] / (j ** 5) - ns['E7'] / (j ** 6)
         - ns['E8'] / (j ** 7) - ns['E9'] / (j ** 8)
         - ns['E10'] / (j ** 9) - ns['E11'] / (j ** 10)
         - ns['E12'] / (j ** 11) - ns['E13'] / (j ** 12)
         - ns['E14'] / (j ** 13))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 15

def e15j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)
            - ns['E10'] / (j ** 8) - ns['E11'] / (j ** 9)
            - ns['E12'] / (j ** 10) - ns['E13'] / (j ** 11)
            - ns['E14'] / (j ** 12)) * j ** 13

def e16j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)
            - ns['E10'] / (j ** 8) - ns['E11'] / (j ** 9)
            - ns['E12'] / (j ** 10) - ns['E13'] / (j ** 11)
            - ns['E14'] / (j ** 12) - ns['E15'] / (j ** 13)) * j ** 14

print('=== rest(j) = j^15*(T_lo(x_trunc13)-1), e15 = rest/G\' (Richardson) ===')
print('-- prec62 (valid j <~ 1e4):')
for j in (10 ** 3, 10 ** 4):
    r = rest_at(ns62, j)
    print(f'  j={j:>8}: rest={float(r):+.6f}  e15_raw={float(r / ns62["Gp"]):+.6f}')
r3, r4 = rest_at(ns62, 10 ** 3), rest_at(ns62, 10 ** 4)
R34 = (10 * r4 - r3) / 9
print(f'  rich(1e3,1e4): e15 = {float(R34 / ns62["Gp"]):+.8f}')
print('-- prec130 (clean j <= 3e7; j=1e8 sits at the order-15 noise edge):')
rr = {}
for j in (10 ** 6, 3 * 10 ** 6, 10 ** 7, 3 * 10 ** 7, 10 ** 8):
    rr[j] = rest_at(ns130, j)
    tag = '  [noise edge ~5e-6: excluded from gates]' if j == 10 ** 8 else ''
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e15_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R67 = (10 * rr[10 ** 7] - rr[10 ** 6]) / 9
R37 = (10 * rr[3 * 10 ** 7] - rr[3 * 10 ** 6]) / 9
print(f'  rich(1e6,1e7):  e15 = {float(R67 / ns130["Gp"]):+.10f}')
print(f'  rich(3e6,3e7):  e15 = {float(R37 / ns130["Gp"]):+.10f}')
print(f'  closed form e15 = {float(E15_closed):+.10f}')
print('  (rest(j) = G\'e15 + C/j + ...: the C/j trend holds with C ~ +494'
      ' across j=1e5..3e7; the j=1e8 excess ~5e-6 is prec130 rounding'
      ' amplified by j^15, i.e. noise(T-1) ~ 5e-127)')

print()
print('=== Newton e15_j at prec130 (end-to-end; deviation = e16/j) ===')
for j in (10 ** 7, 10 ** 8):
    v = e15j_at(ns130, j)
    print(f'  j={j:>11}: e15_j = {float(v):+.8f}  '
          f'(closed {float(E15_closed):+.8f}, diff {float(v - E15_closed):+.2e})')

print()
print('=== first e16 estimate (e16_j at prec130; j <= 3e7 only) ===')
# j=1e8 is garbage here: the Newton tolerance is amplified by j^14
# (the K2773 j^13 lesson, one order up): e16_j(1e8) = +4532.5 is noise,
# while j <= 3e7 is 4-point FLAT at +3848.58.
for j in (10 ** 6, 3 * 10 ** 6, 10 ** 7, 3 * 10 ** 7):
    print(f'  j={j:>11}: e16_j = {float(e16j_at(ns130, j)):+.4f}')
v16 = [float(e16j_at(ns130, j)) for j in (10 ** 6, 3 * 10 ** 6, 10 ** 7, 3 * 10 ** 7)]
e16est = max(v16)
print(f'  -> e16 ~= +{e16est:.2f} (4-point flat, rising ~7e-3 over the'
      f' decade -> e17 < 0, |e17| ~ 8e3 rough)')
print(f'  -> ratio e16/e15 = {e16est / abs(float(E15_closed)):.4f}'
      '  (e14/e13 = 2.0033, e15/e14 = 2.0194)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 14                    # dd[k] = d_k, k = 1..13
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 14):
    dd[k] = -ns['E' + str(k + 1)]   # d3=-e4 ... d13=-e14
def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=13,
    of prod d_{k_i}  (= the Taylor [Delta^r]_m = sum over multisets of
    perms/r! * prod).  Pure convolution: no multiset table."""
    arr = [D(0)] * 14
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 14
        for i in range(0, 14):
            if arr[i] == 0:
                continue
            for k in range(1, 14 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]
LSEQ = '?GHKLMNPQRSTUVWX'
total = D(0)
for p in range(2, 16):
    if p == 15:
        Cp = ns['X0']
    else:
        Cp = D(0)
        for r in range(1, min(p, 15 - p) + 1):
            const = ns[LSEQ[p] + 'c' * r + '0']
            Cp += const * convpow(r)[15 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe15 = ns['Gp'] * E15_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f'  G\'(c0) * e15 (D-form)    = {float(Gpe15):+.10f}')
print(f'  |route-b - D-form| = {abs(total - Gpe15):.2e}  (prec62 noise floor ~1e-55)')

print()
print('=== cross-validation vs K2774 (independent routes) ===')
# K2774 published prec130 constants (e14 kit, all-digit verified) and the
# recorded e15 observation -1892.667 (prec130 e15_j 2-point flat).
K2774 = {
    'gamma': '0.93990088737540188632766609997492143703057774806324933',
    'delta': '-1.2862120714677410069545066397167123518198587146139121',
    'E4': '1.9357585188332613',
    'E5': '-3.1300811251019384',
    'E6': '5.3378681382206101',
    'E7': '-9.4721275002799825',
    'E8': '17.3258085787445917',
    'E9': '-32.450494479133386',
    'E10': '61.9392982226351660779724101262132391415282797619140187',
    'E11': '-120.06473735121168551858538816266609730416048102406263',
    'E12': '235.73999347260099342739358880684699295713659088013680',
    'E13': '-467.89439837484309316866589666831911899995028125866624',
    'W0': '-54.498387910146129859942341365435085243243504252250333',
    'Vc0': '58.05068912910403950654490625013487362464139818065623',
    'Ucc0': '-39.458074159162950246011437191943336856205347209165889',
    'Tccc0': '9.6937038795144690628105183494834972558974624991203203',
    'Scccc0': '7.9925494144226533286551412115427819767736349614721236',
    'Rccccc0': '-7.0910096696040154117202116450218700308800373409675658',
    'Qcccccc0': '1.6638560024353592686295503870260394630064084805267228',
    'Pccccccc0': '-0.060905686669598328295922093388592050314607850482614',
    'E14': '937.2950458409538196438349580760609509485987472590902300',
    'e15obs': -1892.667,
}
print('-- my prec130 constants vs K2774 published constants (prefix match):')
allok = True
MODNAME = {'gamma': 'GAMMA', 'delta': 'DELTA'}
for name, val in K2774.items():
    if name == 'e15obs':
        continue
    mine = str(ns130[MODNAME.get(name, name)])
    okk = mine[:len(val)] == val
    allok = allok and okk
    print(f'  {name:10s}: {"PASS" if okk else "FAIL"}  (my prec130: {mine[:60]}...)')
print(f'  constants cross-validation: {"PASS" if allok else "FAIL"}')
print('-- my prec130 closed-form e15 vs recorded observation -1892.667(2pt flat):')
dd = abs(float(E15_130) - K2774['e15obs'])
print(f'  mine (prec130 D-form): {float(E15_130):+.10f}')
print(f'  recorded (K2774)    : {K2774["e15obs"]:+.4f}')
print(f'  |diff| = {dd:.2e}  -> {"PASS" if dd < 5e-4 else "FAIL"}')
print('-- my prec130 closed-form e14 vs K2774 published e14:')
e14n = ns130['D'](K2774['E14'])
dd14 = abs(ns130['E14'] - e14n)
print(f'  |diff| = {float(dd14):.3e}  (must be < 1e-50: 55-char truncation tail of a ~937-magnitude value)')

print()
print('=== K2774 X(c0) preview incident: correlated-noise closure ===')
# e14-run observations at j=1e4, c=c0 (prec62): R14 = -54.48305, R15 = +153.372.
# Both derive from the SAME tLoX evaluation, so their noise is identical
# up to the j-power rescaling: excess14*j must equal excess15.
R14_obs = ns62['D']('-54.48305')
R15_obs = ns62['D']('153.372')
j4 = ns62['D'](10 ** 4)
excess14 = (R14_obs - ns62['W0'] - ns62['X0'] / j4) * j4
excess15 = R15_obs - ns62['X0']
print(f'  excess14*j = {float(excess14):+.4f}   excess15 = {float(excess15):+.4f}')
print(f'  |excess14*j - excess15| = {float(abs(excess14 - excess15)):.4f}'
      f'  (relative {float(abs(excess14 - excess15) / excess15):.2e})')
print(f'  -> the two "independent" X(c0) estimates shared one noise field;')
print(f'     true X(c0) = {float(ns62["X0"]):+.6f} (closed form, this kit)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
for name in ('GAMMA', 'DELTA', 'E4', 'E5', 'E6', 'E7', 'E8', 'E9', 'E10',
             'E11', 'E12', 'E13', 'E14', 'E15'):
    v130 = ns130[name]
    v62 = ns62[name]
    print(f'  {name:6s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2774 table)')

ok = (abs(E15_130 - E15_closed) < ns62['D'](10) ** -52
      and abs(float(R67 / ns130['Gp']) - float(E15_closed)) < 1e-6
      and abs(float(R37 / ns130['Gp']) - float(E15_closed)) < 1e-6
      and abs(float(e15j_at(ns130, 10 ** 8)) - float(E15_closed)) < 1e-3
      and abs(total - Gpe15) < ns62['D'](10) ** -53
      and allok
      and dd < 5e-4
      and abs(ns130['E14'] - e14n) < ns130['D'](10) ** -50
      and abs(excess14 - excess15) < ns62['D']('0.01'))
print('DBG-EQ15:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq14): (i) |E15_130-E15_closed| < 1e-52, not
# 1e-53: the in-run prec62 noise of the 15th-order constant is ~6e-55
# (noise grows ~x2.6 per order: E13 9.4e-56 -> E14 ~2.4e-55 -> E15 ~6e-55),
# so 1e-53 could fail on pure prec62 roundoff.  (ii) route (b) < 1e-53:
# the convolution sums 13-long multisets (vs 12 for e14), slightly more
# roundoff.  (iii) e14 tail < 1e-50: the published e14 constant is a
# 55-char truncation of a ~937-magnitude value (tail ~1e-51... use 1e-50
# margin).  (iv) Richardson pairs (1e6,1e7) and (3e6,3e7) only: the
# j=1e8 rest point sits at the prec130 order-15 noise edge (excess ~5e-6
# over the C/j trend), and j=1e9 is pure garbage (noise ~1e-124 * j^15).
# (v) e15_j at j=1e8 keeps threshold 1e-3: deviation = e16/j (~3.9e-5)
# plus ~7e-6 of j^13-amplified Newton noise.  (vi) e16_j gated to
# j <= 3e7: at j=1e8 the j^14 amplification of the Newton tolerance
# dominates (+4532.5 garbage vs +3848.58 flat).  (vii)
# |excess14*j - excess15| < 0.01: the two recorded 6-digit residuals
# agree to ~1e-4 relative, quantitatively closing the correlated-noise
# explanation of the K2774 X(c0) ~ +153.4 preview incident.
