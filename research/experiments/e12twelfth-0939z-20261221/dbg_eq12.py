#!/usr/bin/env python3
# Independent semi-numeric verification of e12 via direct tLoX evaluation.
# With d truncated at k=10 (d11=0), [T_lo(x)-1]_12 = (j^-12 equation with
# d11=0) = -(G' d11_true) = G' e12, so rest(j) = j^12 (T_lo(x_trunc10)-1)
#   = G' e12 + C/j + O(1/j^2)  ->  Richardson -> e12 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124): the prec62 rest
# is only valid for j <~ 1e4 (tLoX noise ~1e-61 * j^12), prec130 up to
# j ~ 1e9.  Also: Newton e12_j at prec130 (end-to-end check against the
# closed form; deviation = e13/j), first e13 estimate, and a literal
# re-code of the printed display formula (validates the gamma/delta/
# e4..e11 substitution algebra; the K2771 lesson: display is transcribed
# separately and can carry sign/coefficient bugs).
from decimal import getcontext

src62 = open('/home/user/work/e10kit/e12twelfth.py').read()
src62 = src62.replace('if __name__ == "__main__":\n    main()', '')
src130 = (src62.replace('getcontext().prec = 62', 'getcontext().prec = 130')
               .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
               .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns62 = {}
exec(src62, ns62)          # sets prec 62
ns130 = {}
exec(src130, ns130)        # sets prec 130 (global context now prec130)

E12_closed = ns62['E12']   # 62-digit closed form (from out-e12-run3)
E12_130 = ns130['E12']     # same formula re-computed at prec130

def rest_at(ns, j):
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j) - ns['E4'] / (j ** 3)
         - ns['E5'] / (j ** 4) - ns['E6'] / (j ** 5) - ns['E7'] / (j ** 6)
         - ns['E8'] / (j ** 7) - ns['E9'] / (j ** 8)
         - ns['E10'] / (j ** 9) - ns['E11'] / (j ** 10))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 12

def e12j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)
            - ns['E10'] / (j ** 8) - ns['E11'] / (j ** 9)) * j ** 10

def e13j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)
            - ns['E10'] / (j ** 8) - ns['E11'] / (j ** 9)
            - ns['E12'] / (j ** 10)) * j ** 11

print('=== rest(j) = j^12*(T_lo(x_trunc10)-1), e12 = rest/G\' (Richardson) ===')
print('-- prec62 (valid j <~ 1e4):')
for j in (10 ** 3, 10 ** 4):
    r = rest_at(ns62, j)
    print(f'  j={j:>8}: rest={float(r):+.6f}  e12_raw={float(r / ns62["Gp"]):+.6f}')
r3, r4 = rest_at(ns62, 10 ** 3), rest_at(ns62, 10 ** 4)
R34 = (10 * r4 - r3) / 9
print(f'  rich(1e3,1e4): e12 = {float(R34 / ns62["Gp"]):+.8f}')
print('-- prec130:')
rr = {}
for j in (10 ** 7, 10 ** 8, 10 ** 9, 2 * 10 ** 9):
    rr[j] = rest_at(ns130, j)
    print(f'  j={j:>11}: rest={float(rr[j]):+.8f}  '
          f'e12_raw={float(rr[j] / ns130["Gp"]):+.8f}')
R78 = (10 * rr[10 ** 8] - rr[10 ** 7]) / 9
R89 = (10 * rr[10 ** 9] - rr[10 ** 8]) / 9
R9b = ((2 * 10 ** 9) * rr[2 * 10 ** 9] - (10 ** 9) * rr[10 ** 9]) / (10 ** 9)
print(f'  rich(1e7,1e8):  e12 = {float(R78 / ns130["Gp"]):+.10f}')
print(f'  rich(1e8,1e9):  e12 = {float(R89 / ns130["Gp"]):+.10f}')
print(f'  rich(1e9,2e9):  e12 = {float(R9b / ns130["Gp"]):+.10f}')
print(f'  closed form e12 = {float(E12_closed):+.10f}')

print()
print('=== Newton e12_j at prec130 (end-to-end; deviation = e13/j) ===')
for j in (10 ** 7, 10 ** 8, 10 ** 9):
    v = e12j_at(ns130, j)
    print(f'  j={j:>11}: e12_j = {float(v):+.8f}  '
          f'(closed {float(E12_closed):+.8f}, diff {float(v - E12_closed):+.2e})')

print()
print('=== first e13 estimate (e13_j at prec130) ===')
for j in (10 ** 7, 10 ** 8, 10 ** 9):
    print(f'  j={j:>11}: e13_j = {float(e13j_at(ns130, j)):+.4f}')

print()
print('=== display-formula literal re-code (validates substitution algebra) ===')
ns = ns62
g, dl = ns['GAMMA'], ns['DELTA']
e4, e5, e6 = ns['E4'], ns['E5'], ns['E6']
e7, e8, e9 = ns['E7'], ns['E8'], ns['E9']
e10, e11 = ns['E10'], ns['E11']
half = ns['half']
E12_disp = (-ns['Hc0'] * e11
            + ns['Hcc0'] * (g * e10 + dl * e9 + e4 * e8 + e5 * e7
                            + e6 * e6 * half)
            - ns['Kc0'] * e10 + ns['Kcc0'] * (g * e9 + dl * e8 + e4 * e7
                                              + e5 * e6)
            + ns['Kccc0'] * (-g * g * e8 * half - g * dl * e7
                             - g * e4 * e6 - g * e5 * e5 * half
                             - dl * dl * e6 * half - dl * e4 * e5
                             - e4 * e4 * e4 / 6)
            - ns['Lc0'] * e9 + ns['Lcc0'] * (g * e8 + dl * e7 + e4 * e6
                                              + e5 * e5 * half)
            + ns['Lccc0'] * (-g * g * e7 * half - g * dl * e6
                             - g * e4 * e5 - dl * dl * e5 * half
                             - dl * e4 * e4 * half)
            + ns['Lcccc0'] * (g ** 3 * e6 / 6 + g * g * dl * e5 / 2
                              + g * g * e4 * e4 / 4 + g * dl * dl * e4 / 2
                              + dl ** 4 / 24)
            - ns['Mc0'] * e8 + ns['Mcc0'] * (g * e7 + dl * e6 + e4 * e5)
            + ns['Mccc0'] * (-g * g * e6 * half - g * dl * e5
                             - g * e4 * e4 * half - dl * dl * e4 * half)
            + ns['Mcccc0'] * (g ** 3 * e5 / 6 + g * g * dl * e4 / 2
                              + g * dl ** 3 / 6)
            + ns['Mccccc0'] * (-g ** 4 * e4 / 24 - g ** 3 * dl * dl / 12)
            - ns['Nc0'] * e7 + ns['Ncc0'] * (g * e6 + dl * e5
                                              + e4 * e4 * half)
            + ns['Nccc0'] * (-g * g * e5 * half - g * dl * e4
                             - dl ** 3 / 6)
            + ns['Ncccc0'] * (g ** 3 * e4 / 6 + g * g * dl * dl / 4)
            - ns['Nccccc0'] * g ** 4 * dl / 24
            + ns['Ncccccc0'] * g ** 6 / 720
            - ns['Pc0'] * e6 + ns['Pcc0'] * (g * e5 + dl * e4)
            - ns['Pccc0'] * (g * g * e4 + g * dl * dl) * half
            + ns['Pcccc0'] * g ** 3 * dl / 6
            - ns['Pccccc0'] * g ** 5 / 120
            - ns['Qc0'] * e5 + ns['Qcc0'] * (g * e4 + dl * dl * half)
            - ns['Qccc0'] * g * g * dl * half
            + ns['Qcccc0'] * g ** 4 / 24
            - ns['Rc0'] * e4 + ns['Rcc0'] * g * dl
            - ns['Rccc0'] * g ** 3 / 6
            - ns['Sc0'] * dl + ns['Scc0'] * g * g * half
            - ns['Tc0'] * g + ns['U0']) / ns['Gp']
print(f'  display-form e12 = {float(E12_disp):+.12f}')
print(f'  D-form      e12 = {float(E12_closed):+.12f}')
print(f'  |diff| = {abs(E12_disp - E12_closed):.2e}')
print(f'  prec130 D-form vs prec62 D-form |diff| = {abs(E12_130 - E12_closed):.2e}')

print()
print('=== cross-validation vs K2771 (independent routes) ===')
# K2771 published prec130 constants (e11 kit, all-digit verified) and the
# recorded e12 observation +235.7400 (prec130 4-point flat e12_j).
# Hardcoded for comparison.
K2771 = {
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
    'e12obs': 235.7400,
}
print('-- my prec130 constants vs K2771 published constants (prefix match):')
allok = True
MODNAME = {'gamma': 'GAMMA', 'delta': 'DELTA'}
for name, val in K2771.items():
    if name == 'e12obs':
        continue
    mine = str(ns130[MODNAME.get(name, name)])
    okk = mine[:len(val)] == val
    allok = allok and okk
    print(f'  {name:6s}: {"PASS" if okk else "FAIL"}  (my prec130: {mine[:60]}...)')
print(f'  constants cross-validation: {"PASS" if allok else "FAIL"}')
print('-- my prec130 closed-form e12 vs recorded observation +235.7400(4pt flat):')
dd = abs(float(E12_130) - K2771['e12obs'])
print(f'  mine (prec130 D-form): {float(E12_130):+.10f}')
print(f'  recorded (K2771)    : {K2771["e12obs"]:+.4f}')
print(f'  |diff| = {dd:.2e}  -> {"PASS" if dd < 5e-4 else "FAIL"}')
print('-- my prec130 closed-form e11 vs K2771 published e11:')
e11n = ns130['D'](K2771['E11'])
dd11 = abs(ns130['E11'] - e11n)
print(f'  |diff| = {float(dd11):.3e}  (must be < 1e-51: 56-digit truncation tail)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
for name in ('GAMMA', 'DELTA', 'E4', 'E5', 'E6', 'E7', 'E8', 'E9', 'E10',
             'E11', 'E12'):
    v130 = ns130[name]
    v62 = ns62[name]
    print(f'  {name:6s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2771 table)')

ok = (abs(E12_disp - E12_closed) < ns['D'](10) ** -55
      and abs(E12_130 - E12_closed) < ns['D'](10) ** -55
      and abs(float(R89 / ns130['Gp']) - float(E12_closed)) < 1e-6
      and abs(float(R9b / ns130['Gp']) - float(E12_closed)) < 1e-6
      and abs(float(e12j_at(ns130, 10 ** 8)) - float(E12_closed)) < 1e-4
      and allok
      and dd < 5e-4
      and abs(ns130['E11'] - e11n) < ns130['D'](10) ** -51)
print('DBG-EQ12:', 'PASS' if ok else 'FAIL')
