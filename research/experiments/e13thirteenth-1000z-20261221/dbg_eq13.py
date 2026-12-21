#!/usr/bin/env python3
# Independent semi-numeric verification of e13 via direct tLoX evaluation.
# With d truncated at k=11 (d12=0), [T_lo(x)-1]_13 = (j^-13 equation with
# d12=0) = -(G' d12_true) = G' e13, so rest(j) = j^13 (T_lo(x_trunc11)-1)
#   = G' e13 + C/j + O(1/j^2)  ->  Richardson -> e13 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124): the prec62 rest
# is only valid for j <~ 1e4 (tLoX noise ~1e-61 * j^13), prec130 up to
# j ~ 1e9.  Also: Newton e13_j at prec130 (end-to-end check against the
# closed form; deviation = e14/j), first e14 estimate, ROUTE (B): the
# per-letter Decimal convolution of the d-array re-derives
#   sum_{p>=2} C_p = G' e13
# by ORDERED-tuple convolution (no multiset table, no perm/r! coefficient
# logic) -- the primary wall for the machine-generated 100-term E13
# equation (K2772 route-(b) lesson; the display formula is also
# machine-generated here, so route (b) is the independent check).
# Cross-validation vs K2772 published constants + recorded e13 ~ -467.894.
from decimal import getcontext

src62 = open('/home/user/work/e10kit/e13thirteenth.py').read()
src62 = src62.replace('if __name__ == "__main__":\n    main()', '')
src130 = (src62.replace('getcontext().prec = 62', 'getcontext().prec = 130')
               .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
               .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns62 = {}
exec(src62, ns62)          # sets prec 62
ns130 = {}
exec(src130, ns130)        # sets prec 130 (global context now prec130)

E13_closed = ns62['E13']   # 62-digit closed form (from out-e13-run1)
E13_130 = ns130['E13']     # same formula re-computed at prec130

def rest_at(ns, j):
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j) - ns['E4'] / (j ** 3)
         - ns['E5'] / (j ** 4) - ns['E6'] / (j ** 5) - ns['E7'] / (j ** 6)
         - ns['E8'] / (j ** 7) - ns['E9'] / (j ** 8)
         - ns['E10'] / (j ** 9) - ns['E11'] / (j ** 10)
         - ns['E12'] / (j ** 11))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 13

def e13j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)
            - ns['E10'] / (j ** 8) - ns['E11'] / (j ** 9)
            - ns['E12'] / (j ** 10)) * j ** 11

def e14j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)
            - ns['E10'] / (j ** 8) - ns['E11'] / (j ** 9)
            - ns['E12'] / (j ** 10) - ns['E13'] / (j ** 11)) * j ** 12

print('=== rest(j) = j^13*(T_lo(x_trunc11)-1), e13 = rest/G\' (Richardson) ===')
print('-- prec62 (valid j <~ 1e4):')
for j in (10 ** 3, 10 ** 4):
    r = rest_at(ns62, j)
    print(f'  j={j:>8}: rest={float(r):+.6f}  e13_raw={float(r / ns62["Gp"]):+.6f}')
r3, r4 = rest_at(ns62, 10 ** 3), rest_at(ns62, 10 ** 4)
R34 = (10 * r4 - r3) / 9
print(f'  rich(1e3,1e4): e13 = {float(R34 / ns62["Gp"]):+.8f}')
print('-- prec130:')
rr = {}
for j in (10 ** 7, 10 ** 8, 10 ** 9, 2 * 10 ** 9):
    rr[j] = rest_at(ns130, j)
    print(f'  j={j:>11}: rest={float(rr[j]):+.8f}  '
          f'e13_raw={float(rr[j] / ns130["Gp"]):+.8f}')
R78 = (10 * rr[10 ** 8] - rr[10 ** 7]) / 9
R89 = (10 * rr[10 ** 9] - rr[10 ** 8]) / 9
R9b = ((2 * 10 ** 9) * rr[2 * 10 ** 9] - (10 ** 9) * rr[10 ** 9]) / (10 ** 9)
print(f'  rich(1e7,1e8):  e13 = {float(R78 / ns130["Gp"]):+.10f}')
print(f'  rich(1e8,1e9):  e13 = {float(R89 / ns130["Gp"]):+.10f}')
print(f'  rich(1e9,2e9):  e13 = {float(R9b / ns130["Gp"]):+.10f}')
print(f'  closed form e13 = {float(E13_closed):+.10f}')

print()
print('=== Newton e13_j at prec130 (end-to-end; deviation = e14/j) ===')
for j in (10 ** 7, 10 ** 8, 10 ** 9):
    v = e13j_at(ns130, j)
    print(f'  j={j:>11}: e13_j = {float(v):+.8f}  '
          f'(closed {float(E13_closed):+.8f}, diff {float(v - E13_closed):+.2e})')

print()
print('=== first e14 estimate (e14_j at prec130) ===')
for j in (10 ** 7, 10 ** 8, 10 ** 9):
    print(f'  j={j:>11}: e14_j = {float(e14j_at(ns130, j)):+.4f}')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 12                    # dd[k] = d_k, k = 1..11
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 12):
    dd[k] = -ns['E' + str(k + 1)]   # d3=-e4 ... d11=-e12
def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=11,
    of prod d_{k_i}  (= the Taylor [Delta^r]_m = sum over multisets of
    perms/r! * prod).  Pure convolution: no multiset table."""
    arr = [D(0)] * 12
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 12
        for i in range(0, 12):
            if arr[i] == 0:
                continue
            for k in range(1, 12 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]
LSEQ = '?GHKLMNPQRSTUV'
total = D(0)
for p in range(2, 14):
    if p == 13:
        Cp = ns['V0']
    else:
        Cp = D(0)
        for r in range(1, min(p, 13 - p) + 1):
            const = ns[LSEQ[p] + 'c' * r + '0']
            Cp += const * convpow(r)[13 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe13 = ns['Gp'] * E13_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f'  G\'(c0) * e13 (D-form)    = {float(Gpe13):+.10f}')
print(f'  |route-b - D-form| = {abs(total - Gpe13):.2e}  (prec62 noise floor ~1e-55)')

print()
print('=== cross-validation vs K2772 (independent routes) ===')
# K2772 published prec130 constants (e12 kit, all-digit verified) and the
# recorded e13 observation -467.894 (prec130 e13_j 3-point flat).
K2772 = {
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
    'U0': '-23.858112880117482771262010034912596005076536731442026',
    'Ncccccc0': '0.03922742843630979906956297895221462313075497811945460',
    'Pccccc0': '-0.877034520487897959360405707587881390419363547935919',
    'Qcccc0': '2.9291613324308648934634030193256403541005098585329019',
    'Rccc0': '-1.4505228513674481715940549553442829843536138244438879',
    'Scc0': '-7.8905053060615660693749048528719569792287442743873173',
    'Tc0': '19.367326490136337147528242461862908107154421997312606',
    'e13obs': -467.894,
}
print('-- my prec130 constants vs K2772 published constants (prefix match):')
allok = True
MODNAME = {'gamma': 'GAMMA', 'delta': 'DELTA'}
for name, val in K2772.items():
    if name == 'e13obs':
        continue
    mine = str(ns130[MODNAME.get(name, name)])
    okk = mine[:len(val)] == val
    allok = allok and okk
    print(f'  {name:10s}: {"PASS" if okk else "FAIL"}  (my prec130: {mine[:60]}...)')
print(f'  constants cross-validation: {"PASS" if allok else "FAIL"}')
print('-- my prec130 closed-form e13 vs recorded observation -467.894(3pt flat):')
dd = abs(float(E13_130) - K2772['e13obs'])
print(f'  mine (prec130 D-form): {float(E13_130):+.10f}')
print(f'  recorded (K2772)    : {K2772["e13obs"]:+.4f}')
print(f'  |diff| = {dd:.2e}  -> {"PASS" if dd < 5e-4 else "FAIL"}')
print('-- my prec130 closed-form e12 vs K2772 published e12:')
e12n = ns130['D'](K2772['E12'])
dd12 = abs(ns130['E12'] - e12n)
print(f'  |diff| = {float(dd12):.3e}  (must be < 1e-50: 56-char truncation tail of a ~236-magnitude value)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
for name in ('GAMMA', 'DELTA', 'E4', 'E5', 'E6', 'E7', 'E8', 'E9', 'E10',
             'E11', 'E12', 'E13'):
    v130 = ns130[name]
    v62 = ns62[name]
    print(f'  {name:6s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2772 table)')

ok = (abs(E13_130 - E13_closed) < ns62['D'](10) ** -54
      and abs(float(R89 / ns130['Gp']) - float(E13_closed)) < 1e-6
      and abs(float(R9b / ns130['Gp']) - float(E13_closed)) < 1e-3
      and abs(float(e13j_at(ns130, 10 ** 8)) - float(E13_closed)) < 1e-4
      and abs(total - Gpe13) < ns62['D'](10) ** -55
      and allok
      and dd < 5e-4
      and abs(ns130['E12'] - e12n) < ns130['D'](10) ** -50)
print('DBG-EQ13:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq12): (i) |E13_130-E13_closed| < 1e-54, not
# 1e-55: the in-run prec62 noise of the 13th-order constant is ~9.4e-56
# (see the residual table below; the noise grows ~x2.6 per order:
# E11 1.3e-56 -> E12 3.6e-56 -> E13 9.4e-56), so 1e-55 would fail on
# pure prec62 roundoff.  (ii) rich(1e9,2e9) < 1e-3, not 1e-5: the rest
# noise at prec130 grows as j^13 (vs j^12 for e12), ~1e-4 in e13 at
# j~1e9.  (iii) e12 tail < 1e-50, not 1e-51: the published e12 constant
# is a 56-char truncation of a ~236-magnitude value (tail ~2.6e-51).
