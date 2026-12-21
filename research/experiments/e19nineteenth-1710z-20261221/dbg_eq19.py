#!/usr/bin/env python3
# Independent semi-numeric verification of e19 via direct tLoX evaluation.
# With d truncated at k=17 (d18=0), [T_lo(x)-1]_19 = (j^-19 equation with
# d18=0) = -(G' d18_true) = G' e19, so rest(j) = j^19 (T_lo(x_trunc17)-1)
#   = G' e19 + C/j + O(1/j^2)  ->  Richardson -> e19 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window law
# (K2775..K2788: each order costs one j-power) at order 19:
#   prec62 rest valid j <~ 300 (tLoX noise ~1e-61 * j^19);
#   prec130 rest noise ~ 7.2e-127 * j^19 / |G'| ~ 9.7e-126 * j^19 in e19
#   units -> the (1e5,1e6) Richardson pair is the primary (noise ~1e-11,
#   truncation-limited ~1e-7); (3e5,3e6) is NOISE-limited (~0.1 absolute
#   on a ~3.3e4 signal, 3e-6 relative -- one j-power worse than the e18
#   kit where the same pair was primary); (1e6,1e7) is NOISE-GARBAGE
#   (~1e8); (3e6,3e7) and j=1e8 are pure garbage.  5th quantitative
#   confirmation of the one-j-power-per-order law.
# Also: Newton e19_j at prec130 (end-to-end check against the closed
# form; deviation = e20/j, clean j <= 1e6), first e20 estimate (e20_j,
# clean window j <= 1e5 -- the Newton tolerance is amplified by j^18),
# ROUTE (B): the per-letter Decimal convolution of the d-array re-derives
# sum_{p>=2} C_p = G' e19 by ORDERED-tuple convolution (no multiset
# table, no perm/r! coefficient logic) -- the primary wall for the
# machine-generated 489-term E19 equation.
# Cross-validation vs K2788 published constants + recorded e19 ~ -33483
# (K2789 3rd independent estimate -33482.85).
from decimal import getcontext

src62 = open('/home/user/work/e19kit/e19nineteenth.py').read()
src62 = src62.replace('if __name__ == "__main__":\n    main()', '')
src130 = (src62.replace('getcontext().prec = 62', 'getcontext().prec = 130')
               .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
               .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns62 = {}
exec(src62, ns62)          # sets prec 62
ns130 = {}
exec(src130, ns130)        # sets prec 130 (global context now prec130)

E19_closed = ns62['E19']   # 62-digit closed form (from out-e19-run1)
E19_130 = ns130['E19']     # same formula re-computed at prec130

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
         - ns['E18'] / (j ** 17))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 19

def e19j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)
            - ns['E10'] / (j ** 8) - ns['E11'] / (j ** 9)
            - ns['E12'] / (j ** 10) - ns['E13'] / (j ** 11)
            - ns['E14'] / (j ** 12) - ns['E15'] / (j ** 13)
            - ns['E16'] / (j ** 14) - ns['E17'] / (j ** 15)
            - ns['E18'] / (j ** 16)) * j ** 17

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

print('=== rest(j) = j^19*(T_lo(x_trunc17)-1), e19 = rest/G\' (Richardson) ===')
print('-- prec62 (valid j <~ 300; one-j-power-per-order law: e18 was j <~ 1e3):')
for j in (10 ** 2, 10 ** 3, 10 ** 4):
    r = rest_at(ns62, j)
    if j == 10 ** 3:
        tag = '  [MARGINAL: tLoX noise ~7.2e-59*1e57 ~ 7e-2 rest ~ 1 e19-unit: informational]'
    elif j == 10 ** 4:
        tag = '  [GARBAGE: noise ~7.2e-59*1e76 ~ 7e17: excluded]'
    else:
        tag = ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e19_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r2, r3 = rest_at(ns62, 10 ** 2), rest_at(ns62, 10 ** 3)
R23 = (10 * r3 - r2) / 9
print(f'  rich(1e2,1e3): e19 = {float(R23 / ns62["Gp"]):+.6f}'
      '  [informational: truncation-limited at j=1e2]')
print('-- prec130 (primary pair (1e5,1e6); (3e5,3e6) noise-limited, (1e6,1e7) garbage):')
rr = {}
for j in (10 ** 5, 3 * 10 ** 5, 10 ** 6, 3 * 10 ** 6, 10 ** 7, 3 * 10 ** 7, 10 ** 8):
    rr[j] = rest_at(ns130, j)
    if j == 3 * 10 ** 6:
        tag = '  [NOISE-LIMITED: ~9.7e-126*1.2e123 ~ 0.1 in e19 units: informational]'
    elif j == 10 ** 7:
        tag = '  [NOISE-GARBAGE: ~1e8 in e19 units: excluded]'
    elif j == 3 * 10 ** 7:
        tag = '  [NOISE-GARBAGE: ~3.5e12 in e19 units: excluded]'
    elif j == 10 ** 8:
        tag = '  [GARBAGE: noise ~9.7e19 vs |rest| ~ 2.5e3: excluded]'
    else:
        tag = ''
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e19_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
R36 = (10 * rr[3 * 10 ** 6] - rr[3 * 10 ** 5]) / 9
R67 = (10 * rr[10 ** 7] - rr[10 ** 6]) / 9
R37 = (10 * rr[3 * 10 ** 7] - rr[3 * 10 ** 6]) / 9
print(f'  rich(1e5,1e6):  e19 = {float(R56 / ns130["Gp"]):+.10f}  [primary]')
print(f'  rich(3e5,3e6):  e19 = {float(R36 / ns130["Gp"]):+.10f}  [noise-limited, informational]')
print(f'  rich(1e6,1e7):  e19 = {float(R67 / ns130["Gp"]):+.10f}  [noise-garbage, informational]')
print(f'  rich(3e6,3e7):  e19 = {float(R37 / ns130["Gp"]):+.10f}  [noise-garbage, informational]')
print(f'  closed form e19 = {float(E19_closed):+.10f}')
print("  (rest(j) = G'e19 + C/j + ...; at order 19 the primary Richardson pair")
print('   moves DOWN to (1e5,1e6) from the e18 kit\'s (3e5,3e6) -- 5th')
print('   quantitative confirmation of the noise-window law: the usable')
print('   pair loses one j-power per order)')
print("  rest C/j coefficient: C = (rest - G'e19)*j at j=1e5/3e5/1e6:")
for j in (10 ** 5, 3 * 10 ** 5, 10 ** 6):
    C = (rr[j] - ns130['Gp'] * E19_130) * j
    print(f'    j={j:>11}: C = {float(C):+.4f}')

print()
print('=== Newton e19_j at prec130 (end-to-end; deviation = e20/j) ===')
for j in (10 ** 6, 3 * 10 ** 6):
    v = e19j_at(ns130, j)
    tag = '  [marginal: j^17-amplified Newton noise ~9e1]' if j == 3 * 10 ** 6 else ''
    print(f'  j={j:>11}: e19_j = {float(v):+.8f}  '
          f'(closed {float(E19_closed):+.8f}, diff {float(v - E19_closed):+.2e}){tag}')
print('  (j=1e7 marginal: j^17-amplified Newton noise ~7e3; j=1e8 garbage)')

print()
print('=== first e20 estimate (e20_j at prec130) ===')
# e20_j noise = gj-noise (~7e-110) * j^18: clean at j <= 1e5 (noise ~7e-20),
# 1e6 marginal (noise ~7e-2), 3e6 garbage (~9e3).  Deviation = e21/j.
# NOTE: K2788 recorded "単調減で e20 < 0 予想" -- but its own e19_j 3-point
# trend (-33482.15/-33482.61/-33482.77) approaches e19 = -33482.843 from
# ABOVE, i.e. e19_j - e19 = e20/j > 0  =>  e20 > 0.  Corrigendum candidate;
# this measurement settles it.
for j in (10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    tag = '  [marginal: j^18-amplified Newton noise ~7e-2]' if j == 10 ** 6 else ''
    print(f'  j={j:>11}: e20_j = {float(e20j_at(ns130, j)):+.2f}{tag}')
v20 = [float(e20j_at(ns130, j)) for j in (10 ** 4, 3 * 10 ** 4, 10 ** 5)]
print(f'  -> e20 ~= {v20[-1]:.0f} (3-point trend, j <= 1e5 window)')
R20 = (ns130['D'](10) * e20j_at(ns130, 10 ** 5) - e20j_at(ns130, 10 ** 4)) / 9
print(f'  -> rich(1e4,1e5): e20 = {float(R20):+.1f}  [kills e21/j; informational]')
print(f'  -> sign of e20: {"POSITIVE" if v20[-1] > 0 else "negative"}'
      '  (K2788 predicted e20 < 0 from the monotone decrease -- sign slip:'
      ' e19_j approaches e19 from ABOVE, so e20/j > 0)')
r1819 = float(ns130['E19'] / ns130['E18'])
print(f'  -> ratio e19/e18 = {r1819:+.6f}'
      '  (e15/e14 = -2.019286, e16/e15 = -2.033416, e17/e16 = -2.045939,'
      ' e18/e17 = -2.057113)')
print(f'  -> ratio drift: -0.0141 -> -0.0125 -> -0.0112 -> {r1819 + 2.057113:+.4f} (new)'
      '  (drift law ~ x0.88/step predicted ~ -2.0670)')
e17r = float(ns130['E18'] / ns130['E17'])
e16r = float(ns130['E17'] / ns130['E16'])
print(f'  (exact ratios: e17/e16 = {e16r:+.6f}, e18/e17 = {e17r:+.6f}, '
      f'e19/e18 = {r1819:+.6f})')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 18                    # dd[k] = d_k, k = 1..17
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 18):
    dd[k] = -ns['E' + str(k + 1)]   # d3=-e4 ... d17=-e18
def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=17,
    of prod d_{k_i}  (= the Taylor [Delta^r]_m = sum over multisets of
    perms/r! * prod).  Pure convolution: no multiset table."""
    arr = [D(0)] * 18
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 18
        for i in range(0, 18):
            if arr[i] == 0:
                continue
            for k in range(1, 18 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]
LSEQ = '?GHKLMNPQRSTUVWXYZJE'
total = D(0)
for p in range(2, 20):
    if p == 19:
        Cp = ns['E0']
    else:
        Cp = D(0)
        for r in range(1, min(p, 19 - p) + 1):
            const = ns[LSEQ[p] + 'c' * r + '0']
            Cp += const * convpow(r)[19 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe19 = ns['Gp'] * E19_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e19 (D-form)     = {float(Gpe19):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe19):.2e}  (prec62 noise floor ~1e-52)')

print()
print('=== cross-validation vs K2788 (independent routes) ===')
# K2788 published prec130 constants (e18 kit, all-digit verified; 55-char
# truncations of prec130-e18-values.txt) and the recorded e19 observation
# ~ -33483 (prec130 e19_j 3-point trend; K2789 3rd estimate -33482.85).
K2788 = {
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
    'J0': '-255.87481778699913400554946554508196363968728161257399',
    'Zc0': '405.94692655015795066536584486176785562249032328223123',
    'Ycc0': '-489.11694658074113877394347578192884756816062063114016',
    'Xccc0': '406.61669379060516627510321124136800627670327141225522',
    'Wcccc0': '-175.12900401090959238002858380519690343151900252882620',
    'Vccccc0': '-38.038632724447314259268229736555671146946728091675081',
    'Ucccccc0': '94.646086311094485386328778857525507991503642737767253',
    'Tccccccc0': '-45.908372895875155649390486880304743207318155144266898',
    'Scccccccc0': '7.58119651556507731372524684794398859321887176355070494',
    'Rccccccccc0': '-0.20071610634324307918336933585621392807015314107369505',
    'Gp': '-0.0743957885930626768533748175928733406361568687469858',
    'C0': '7.08115900013084562103232329212931615586048931452241693',
    'e19obs': -33483.0,
}
print('-- my prec130 constants vs K2788 published constants (prefix match):')
allok = True
for name, val in K2788.items():
    if name == 'e19obs':
        continue
    mine = str(ns130[name])
    okk = mine[:len(val)] == val
    allok = allok and okk
    print(f'  {name:12s}: {"PASS" if okk else "FAIL"}  (my prec130: {mine[:60]}...)')
print(f'  constants cross-validation: {"PASS" if allok else "FAIL"}')
print('-- my prec130 closed-form e19 vs recorded observation -33483 (3pt trend):')
dd19 = abs(float(E19_130) - K2788['e19obs'])
print(f'  mine (prec130 D-form): {float(E19_130):+.10f}')
print(f'  recorded (K2788)     : {K2788["e19obs"]:+.1f}')
print(f'  |diff| = {dd19:.2e}  -> {"PASS" if dd19 < 0.5 else "FAIL"}')
print('-- my prec130 closed-form e19 vs K2789 3rd independent estimate -33482.85:')
e19_3rd = ns130['D']('-33482.85')
print(f'  |diff| = {float(abs(E19_130 - e19_3rd)):.4f}  (the D-corrected C18'
      ' inversion; independent of the j^-19 equation)')
print('-- my prec130 closed-form e18 vs K2788 published e18 (55-char truncation):')
e18n = ns130['D'](K2788['E18'][:55])
dd18 = abs(ns130['E18'] - e18n)
print(f'  |diff| = {float(dd18):.3e}  (must be < 1e-44: 55-char truncation tail of a ~1.6e4-magnitude value)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
for name in ('GAMMA', 'DELTA', 'E4', 'E5', 'E6', 'E7', 'E8', 'E9', 'E10',
             'E11', 'E12', 'E13', 'E14', 'E15', 'E16', 'E17', 'E18', 'E19'):
    v130 = ns130[name]
    v62 = ns62[name]
    print(f'  {name:6s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2788 table)')

ok = (abs(E19_130 - E19_closed) < ns62['D'](10) ** -48
      and abs(float(R56 / ns130['Gp']) - float(E19_closed)) < 1e-5
      and abs(float(e19j_at(ns130, 10 ** 6)) - float(E19_closed)) < 0.15
      and abs(total - Gpe19) < ns62['D'](10) ** -49
      and allok
      and dd19 < 0.5
      and dd18 < ns130['D'](10) ** -44)
print('DBG-EQ19:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq18): (i) |E19_130-E19_closed| < 1e-48, not
# 1e-49: the in-run prec62 noise of the 19th-order constant is ~1.6e-53
# (noise grows ~x2.3 per order: E17 ~3.1e-54 -> E18 ~7.1e-54 -> E19 ~1.6e-53).
# (ii) route (b) < 1e-49: the convolution sums 17-long multisets (vs 16
# for e18; e18 measured |route-b - D-form| = 1.15e-58, gate loose).  (iii)
# e18 tail < 1e-44: the published e18 constant is a 55-char truncation of
# a ~1.6e4-magnitude value (49 decimals; e18 kit measured 1.7e-50 for e17).
# (iv) Richardson primary moves to (1e5,1e6) with gate 1e-5: noise ~1e-11,
# truncation tail ~ D_19/(10*j^2*|G'|) ~ 3e-7 (D_18 ~ 1.15e4 from the e18
# kit's rich(1e5,1e6) deviation 1.55e-6, D grows ~x2.07/order); the
# (3e5,3e6) pair is NOISE-limited at ~0.1 ABSOLUTE (3e-6 relative) -- the
# 5th one-j-power-per-order confirmation; (1e6,1e7) is noise-garbage (~1e8).
# (v) e19_j gated to j=1e6 with threshold 0.15: deviation = e20/j (~+0.07)
# dominates; 3e6 is marginal (j^17 noise ~9e1).  (vi) e20_j informational
# at j <= 1e5 (j^18 noise <= 7e-20), 1e6 marginal (~7e-2); settles the
# K2788 "e20 < 0" sign slip (e19_j approaches e19 from above => e20 > 0).
