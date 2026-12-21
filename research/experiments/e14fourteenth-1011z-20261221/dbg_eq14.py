#!/usr/bin/env python3
# Independent semi-numeric verification of e14 via direct tLoX evaluation.
# With d truncated at k=12 (d13=0), [T_lo(x)-1]_14 = (j^-14 equation with
# d13=0) = -(G' d13_true) = G' e14, so rest(j) = j^14 (T_lo(x_trunc12)-1)
#   = G' e14 + C/j + O(1/j^2)  ->  Richardson -> e14 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124): the prec62 rest
# is only valid for j <~ 1e4 (tLoX noise ~1e-61 * j^14), prec130 up to
# j ~ 1e8 (noise ~1e-124 * j^14; j=1e9 is garbage for the 14th order).
# Also: Newton e14_j at prec130 (end-to-end check against the closed form;
# deviation = e15/j; the j=1e9 point is contaminated by the j^13
# amplification of the Newton tolerance -- K2773 lesson), first e15
# estimate, ROUTE (B): the per-letter Decimal convolution of the d-array
# re-derives sum_{p>=2} C_p = G' e14 by ORDERED-tuple convolution (no
# multiset table, no perm/r! coefficient logic) -- the primary wall for
# the machine-generated 134-term E14 equation.
# Cross-validation vs K2773 published constants + recorded e14 ~ +937.295.
from decimal import getcontext

src62 = open('/home/user/work/e10kit/e14fourteenth.py').read()
src62 = src62.replace('if __name__ == "__main__":\n    main()', '')
src130 = (src62.replace('getcontext().prec = 62', 'getcontext().prec = 130')
               .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
               .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns62 = {}
exec(src62, ns62)          # sets prec 62
ns130 = {}
exec(src130, ns130)        # sets prec 130 (global context now prec130)

E14_closed = ns62['E14']   # 62-digit closed form (from out-e14-run1)
E14_130 = ns130['E14']     # same formula re-computed at prec130

def rest_at(ns, j):
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j) - ns['E4'] / (j ** 3)
         - ns['E5'] / (j ** 4) - ns['E6'] / (j ** 5) - ns['E7'] / (j ** 6)
         - ns['E8'] / (j ** 7) - ns['E9'] / (j ** 8)
         - ns['E10'] / (j ** 9) - ns['E11'] / (j ** 10)
         - ns['E12'] / (j ** 11) - ns['E13'] / (j ** 12))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 14

def e14j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)
            - ns['E10'] / (j ** 8) - ns['E11'] / (j ** 9)
            - ns['E12'] / (j ** 10) - ns['E13'] / (j ** 11)) * j ** 12

def e15j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)
            - ns['E10'] / (j ** 8) - ns['E11'] / (j ** 9)
            - ns['E12'] / (j ** 10) - ns['E13'] / (j ** 11)
            - ns['E14'] / (j ** 12)) * j ** 13

print('=== rest(j) = j^14*(T_lo(x_trunc12)-1), e14 = rest/G\' (Richardson) ===')
print('-- prec62 (valid j <~ 1e4):')
for j in (10 ** 3, 10 ** 4):
    r = rest_at(ns62, j)
    print(f'  j={j:>8}: rest={float(r):+.6f}  e14_raw={float(r / ns62["Gp"]):+.6f}')
r3, r4 = rest_at(ns62, 10 ** 3), rest_at(ns62, 10 ** 4)
R34 = (10 * r4 - r3) / 9
print(f'  rich(1e3,1e4): e14 = {float(R34 / ns62["Gp"]):+.8f}')
print('-- prec130 (valid j <~ 1e8; j=1e9 is 14th-order garbage):')
rr = {}
for j in (10 ** 6, 10 ** 7, 10 ** 8):
    rr[j] = rest_at(ns130, j)
    print(f'  j={j:>11}: rest={float(rr[j]):+.8f}  '
          f'e14_raw={float(rr[j] / ns130["Gp"]):+.8f}')
R67 = (10 * rr[10 ** 7] - rr[10 ** 6]) / 9
R78 = (10 * rr[10 ** 8] - rr[10 ** 7]) / 9
print(f'  rich(1e6,1e7):  e14 = {float(R67 / ns130["Gp"]):+.10f}')
print(f'  rich(1e7,1e8):  e14 = {float(R78 / ns130["Gp"]):+.10f}')
print(f'  closed form e14 = {float(E14_closed):+.10f}')

print()
print('=== Newton e14_j at prec130 (end-to-end; deviation = e15/j) ===')
for j in (10 ** 7, 10 ** 8):
    v = e14j_at(ns130, j)
    print(f'  j={j:>11}: e14_j = {float(v):+.8f}  '
          f'(closed {float(E14_closed):+.8f}, diff {float(v - E14_closed):+.2e})')

print()
print('=== first e15 estimate (e15_j at prec130) ===')
for j in (10 ** 7, 10 ** 8):
    print(f'  j={j:>11}: e15_j = {float(e15j_at(ns130, j)):+.4f}')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 13                    # dd[k] = d_k, k = 1..12
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 13):
    dd[k] = -ns['E' + str(k + 1)]   # d3=-e4 ... d12=-e13
def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=12,
    of prod d_{k_i}  (= the Taylor [Delta^r]_m = sum over multisets of
    perms/r! * prod).  Pure convolution: no multiset table."""
    arr = [D(0)] * 13
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 13
        for i in range(0, 13):
            if arr[i] == 0:
                continue
            for k in range(1, 13 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]
LSEQ = '?GHKLMNPQRSTUVW'
total = D(0)
for p in range(2, 15):
    if p == 14:
        Cp = ns['W0']
    else:
        Cp = D(0)
        for r in range(1, min(p, 14 - p) + 1):
            const = ns[LSEQ[p] + 'c' * r + '0']
            Cp += const * convpow(r)[14 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe14 = ns['Gp'] * E14_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f'  G\'(c0) * e14 (D-form)    = {float(Gpe14):+.10f}')
print(f'  |route-b - D-form| = {abs(total - Gpe14):.2e}  (prec62 noise floor ~1e-55)')

print()
print('=== cross-validation vs K2773 (independent routes) ===')
# K2773 published prec130 constants (e13 kit, all-digit verified) and the
# recorded e14 observation +937.295 (prec130 e14_j 2-point flat).
K2773 = {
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
    'V0': '36.236545252020246505578383862328938290480790672649019651',
    'Uc0': '-33.997291860472571351460364816399428942842661742650041310',
    'Tcc0': '18.549576283644305300814548874944211667155311923928555354',
    'Sccc0': '-1.105778814725116197175033220318531932527777895914627901',
    'Rcccc0': '-5.380423737145242762860583639707259494882415954877960945',
    'Qccccc0': '2.753975264807006171999178027102467552968699703343859262',
    'Pcccccc0': '-0.339636561828461622196701246191927110532262402458231681',
    'e14obs': 937.295,
}
print('-- my prec130 constants vs K2773 published constants (prefix match):')
allok = True
MODNAME = {'gamma': 'GAMMA', 'delta': 'DELTA'}
for name, val in K2773.items():
    if name == 'e14obs':
        continue
    mine = str(ns130[MODNAME.get(name, name)])
    okk = mine[:len(val)] == val
    allok = allok and okk
    print(f'  {name:10s}: {"PASS" if okk else "FAIL"}  (my prec130: {mine[:60]}...)')
print(f'  constants cross-validation: {"PASS" if allok else "FAIL"}')
print('-- my prec130 closed-form e14 vs recorded observation +937.295(2pt flat):')
dd = abs(float(E14_130) - K2773['e14obs'])
print(f'  mine (prec130 D-form): {float(E14_130):+.10f}')
print(f'  recorded (K2773)    : {K2773["e14obs"]:+.4f}')
print(f'  |diff| = {dd:.2e}  -> {"PASS" if dd < 5e-4 else "FAIL"}')
print('-- my prec130 closed-form e13 vs K2773 published e13:')
e13n = ns130['D'](K2773['E13'])
dd13 = abs(ns130['E13'] - e13n)
print(f'  |diff| = {float(dd13):.3e}  (must be < 1e-49: 56-char truncation tail of a ~468-magnitude value)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
for name in ('GAMMA', 'DELTA', 'E4', 'E5', 'E6', 'E7', 'E8', 'E9', 'E10',
             'E11', 'E12', 'E13', 'E14'):
    v130 = ns130[name]
    v62 = ns62[name]
    print(f'  {name:6s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2773 table)')

ok = (abs(E14_130 - E14_closed) < ns62['D'](10) ** -53
      and abs(float(R78 / ns130['Gp']) - float(E14_closed)) < 1e-6
      and abs(float(R67 / ns130['Gp']) - float(E14_closed)) < 1e-6
      and abs(float(e14j_at(ns130, 10 ** 8)) - float(E14_closed)) < 1e-3
      and abs(total - Gpe14) < ns62['D'](10) ** -54
      and allok
      and dd < 5e-4
      and abs(ns130['E13'] - e13n) < ns130['D'](10) ** -49)
print('DBG-EQ14:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq13): (i) |E14_130-E14_closed| < 1e-53, not
# 1e-54: the in-run prec62 noise of the 14th-order constant is ~2.4e-55
# (noise grows ~x2.6 per order: E12 3.6e-56 -> E13 9.4e-56 -> E14 ~2.4e-55),
# so 1e-54 could fail on pure prec62 roundoff.  (ii) route (b) < 1e-54:
# the convolution sums 12-long multisets (vs 11 for e13), slightly more
# roundoff.  (iii) e13 tail < 1e-49: the published e13 constant is a
# 56-char truncation of a ~468-magnitude value (tail ~2.4e-50... use
# 1e-49 margin).  (iv) no j=1e9 points: 14th-order rest/e14_j/e15_j are
# garbage there (noise ~1e-124 * j^14 and the Newton j^13 amplification).
