#!/usr/bin/env python3
# Independent semi-numeric verification of e10 via direct tLoX evaluation.
# With d truncated at k=8 (d9=0), [T_lo(x)-1]_10 = (j^-10 equation with d9=0)
#   = -(G' d9_true) = G' e10, so rest(j) = j^10 (T_lo(x_trunc8)-1)
#   = G' e10 + C11/j + O(1/j^2)  ->  Richardson -> e10 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124): the prec62 rest
# is only valid for j <~ 1e6 (tLoX noise ~1e-61 * j^10), prec130 up to
# j ~ 1e12.  Also: Newton e10_j at prec130 (end-to-end check against the
# closed form), first e11 estimate, and a literal re-code of the printed
# display formula (validates the gamma/delta/e4..e9 substitution algebra).
from decimal import getcontext

src62 = open('/home/user/work/e10kit/e10tenth.py').read()
src62 = src62.replace('if __name__ == "__main__":\n    main()', '')
src130 = (src62.replace('getcontext().prec = 62', 'getcontext().prec = 130')
               .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
               .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns62 = {}
exec(src62, ns62)          # sets prec 62
ns130 = {}
exec(src130, ns130)        # sets prec 130 (global context now prec130)

E10_closed = ns62['E10']   # 62-digit closed form (from out-e10-run1)
E10_130 = ns130['E10']     # same formula re-computed at prec130

def rest_at(ns, j):
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j) - ns['E4'] / (j ** 3)
         - ns['E5'] / (j ** 4) - ns['E6'] / (j ** 5) - ns['E7'] / (j ** 6)
         - ns['E8'] / (j ** 7) - ns['E9'] / (j ** 8))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 10

def e10j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)) * j ** 8

def e11j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)
            - ns['E10'] / (j ** 8)) * j ** 9

print('=== rest(j) = j^10*(T_lo(x_trunc8)-1), e10 = rest/G\' (Richardson) ===')
print('-- prec62 (valid j <~ 1e6):')
for j in (10 ** 4, 10 ** 5, 10 ** 6):
    r = rest_at(ns62, j)
    print(f'  j={j:>8}: rest={float(r):+.6f}  e10_raw={float(r / ns62["Gp"]):+.6f}')
r4, r5, r6 = (rest_at(ns62, 10 ** 4), rest_at(ns62, 10 ** 5),
              rest_at(ns62, 10 ** 6))
R65 = (10 * r5 - r4) / 9
R76 = (10 * r6 - r5) / 9
print(f'  rich(1e4,1e5): e10 = {float(R65 / ns62["Gp"]):+.8f}')
print(f'  rich(1e5,1e6): e10 = {float(R76 / ns62["Gp"]):+.8f}')
print('-- prec130:')
rr = {}
for j in (10 ** 7, 10 ** 8, 10 ** 9, 2 * 10 ** 9):
    rr[j] = rest_at(ns130, j)
    print(f'  j={j:>11}: rest={float(rr[j]):+.8f}  '
          f'e10_raw={float(rr[j] / ns130["Gp"]):+.8f}')
R78 = (10 * rr[10 ** 8] - rr[10 ** 7]) / 9
R89 = (10 * rr[10 ** 9] - rr[10 ** 8]) / 9
R9b = ((2 * 10 ** 9) * rr[2 * 10 ** 9] - (10 ** 9) * rr[10 ** 9]) / (10 ** 9)
print(f'  rich(1e7,1e8):  e10 = {float(R78 / ns130["Gp"]):+.10f}')
print(f'  rich(1e8,1e9):  e10 = {float(R89 / ns130["Gp"]):+.10f}')
print(f'  rich(1e9,2e9):  e10 = {float(R9b / ns130["Gp"]):+.10f}')
print(f'  closed form e10 = {float(E10_closed):+.10f}')

print()
print('=== Newton e10_j at prec130 (end-to-end) ===')
for j in (10 ** 7, 10 ** 8, 10 ** 9):
    v = e10j_at(ns130, j)
    print(f'  j={j:>11}: e10_j = {float(v):+.8f}  '
          f'(closed {float(E10_closed):+.8f}, diff {float(v - E10_closed):+.2e})')

print()
print('=== first e11 estimate (e11_j at prec130) ===')
for j in (10 ** 7, 10 ** 8, 10 ** 9):
    print(f'  j={j:>11}: e11_j = {float(e11j_at(ns130, j)):+.4f}')

print()
print('=== display-formula literal re-code (validates substitution algebra) ===')
ns = ns62
g, dl = ns['GAMMA'], ns['DELTA']
e4, e5, e6 = ns['E4'], ns['E5'], ns['E6']
e7, e8, e9 = ns['E7'], ns['E8'], ns['E9']
half = ns['half']
E10_disp = (-ns['Hc0'] * e9
            + ns['Hcc0'] * (g * e8 + dl * e7 + e4 * e6 + e5 * e5 * half)
            - ns['Kc0'] * e8 + ns['Kcc0'] * (g * e7 + dl * e6 + e4 * e5)
            + ns['Kccc0'] * (-g * g * e6 * half - g * dl * e5
                             - g * e4 * e4 * half - dl * dl * e4 * half)
            - ns['Lc0'] * e7 + ns['Lcc0'] * (g * e6 + dl * e5 + e4 * e4 * half)
            + ns['Lccc0'] * (-g * g * e5 * half - g * dl * e4 - dl ** 3 / 6)
            + ns['Lcccc0'] * (g ** 3 * e4 / 6 + g * g * dl * dl / 4)
            - ns['Mc0'] * e6 + ns['Mcc0'] * (g * e5 + dl * e4)
            + ns['Mccc0'] * (-g * g * e4 - g * dl * dl) * half
            + ns['Mcccc0'] * g ** 3 * dl / 6
            - ns['Mccccc0'] * g ** 5 / 120
            - ns['Nc0'] * e5 + ns['Ncc0'] * (g * e4 + dl * dl * half)
            - ns['Nccc0'] * g * g * dl * half + ns['Ncccc0'] * g ** 4 / 24
            - ns['Pc0'] * e4 + ns['Pcc0'] * g * dl
            - ns['Pccc0'] * g ** 3 / 6
            - ns['Qc0'] * dl + ns['Qcc0'] * g * g * half
            - ns['Rc0'] * g + ns['S0']) / ns['Gp']
print(f'  display-form e10 = {float(E10_disp):+.12f}')
print(f'  D-form      e10 = {float(E10_closed):+.12f}')
print(f'  |diff| = {abs(E10_disp - E10_closed):.2e}')
print(f'  prec130 D-form vs prec62 D-form |diff| = {abs(E10_130 - E10_closed):.2e}')

print()
print('=== cross-validation vs K2770 (e4trunc kit, independent route) ===')
# K2770 true constants (prec130, Vandermonde-exact-derivative rebuild) and
# their Newton-extracted e10 (research/experiments/e4trunc-0815z-20261221/
# outputs/dbg_fix-run.txt).  Hardcoded for comparison.
K2770 = {
    'gamma': '0.9399008873754018863276660999749214370305777480632493329548452872412154059725033122875252591004145638709',
    'delta': '-1.286212071467741006954506639716712351819858714613912137645123950231877990473845759488531028068240164100',
    'E4': '1.9357585188332613287586244979242837274891261655393655152192117187626099215236178472503439729113659322596',
    'E5': '-3.130081125101938496044238453228439089098128298757694904231089028953138348287084207008336593245139096290',
    'E6': '5.3378681382206101487107979926387324541517450425140436159872807027972401080942366236305548699321660163599',
    'E7': '-9.472127500279982554967859060418285814060094692605124242576788249068796688924978660151900354387939216855',
    'E8': '17.325808578744591702471047342654115919519151924994389289133948999020623424766319153290288780023062504028',
    'e10newton': '61.939298222635154290973087416954147572695046350567356558137',
}
print('-- my prec130 constants vs K2770 true constants (prefix match):')
allok = True
MODNAME = {'gamma': 'GAMMA', 'delta': 'DELTA'}
for name, val in K2770.items():
    if name == 'e10newton':
        continue
    mine = str(ns130[MODNAME.get(name, name)])
    okk = mine[:len(val)] == val
    allok = allok and okk
    print(f'  {name:6s}: {"PASS" if okk else "FAIL"}  (my prec130: {mine[:60]}...)')
print(f'  constants cross-validation: {"PASS" if allok else "FAIL"}')
print('-- my prec130 closed-form e10 vs K2770 Newton-extracted e10:')
e10n = ns130['D'](K2770['e10newton'])
print(f'  mine (prec130 D-form) : {str(E10_130)[:62]}')
print(f'  K2770 (Newton extr.)  : {K2770["e10newton"]}')
dd = abs(E10_130 - e10n)
print(f'  |diff| = {float(dd):.3e}  (K2770 uncertainty ~1e-14 from e12 pollution)')
print(f'  -> agreement to {max(0, 14 - len(str(float(dd)).split("e")[1].lstrip("-")) if float(dd) > 0 else 14)} digits'
      if float(dd) > 0 else '')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
print('-- completes K2770 open item "E9 prec62 residual unmeasured" --')
for name in ('GAMMA', 'DELTA', 'E4', 'E5', 'E6', 'E7', 'E8', 'E9', 'E10'):
    v130 = ns130[name]
    v62 = ns62[name]
    print(f'  {name:6s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (K2770 measured vs published str[:55] truncations; these are vs')
print('   full-precision in-run prec62 values, i.e. pure arithmetic noise)')

ok = (abs(E10_disp - E10_closed) < ns['D'](10) ** -55
      and abs(E10_130 - E10_closed) < ns['D'](10) ** -55
      and abs(float(R89 / ns130['Gp']) - float(E10_closed)) < 1e-6
      and abs(float(e10j_at(ns130, 10 ** 8)) - float(E10_closed)) < 1e-5
      and allok
      and abs(E10_130 - e10n) < ns130['D'](10) ** -13)
print('DBG-EQ10:', 'PASS' if ok else 'FAIL')
