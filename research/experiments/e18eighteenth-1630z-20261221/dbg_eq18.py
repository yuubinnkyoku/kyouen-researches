#!/usr/bin/env python3
# Independent semi-numeric verification of e18 via direct tLoX evaluation.
# With d truncated at k=16 (d17=0), [T_lo(x)-1]_18 = (j^-18 equation with
# d17=0) = -(G' d17_true) = G' e18, so rest(j) = j^18 (T_lo(x_trunc16)-1)
#   = G' e18 + C/j + O(1/j^2)  ->  Richardson -> e18 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window law
# (K2775/K2776/K2777: each order costs one j-power) at order 18:
#   prec62 rest valid j <~ 1e3 (tLoX noise ~1e-61 * j^18);
#   prec130 rest noise ~ 7.2e-127 * j^18 / |G'| ~ 9.7e-126 * j^18 in e18
#   units -> the (3e5,3e6) Richardson pair is the primary (noise ~4e-9,
#   truncation-limited ~1e-8); (1e6,1e7) is NOISE-limited (~1.1 absolute
#   on a ~1.6e4 signal, 7e-5 relative -- one j-power worse than the e17
#   kit where the same pair was noise-limited at 1.1e-6); (3e6,3e7) is
#   NOISE-GARBAGE (~3.8e9); the j=1e8 rest point is garbage (~9.7e18).
# Also: Newton e18_j at prec130 (end-to-end check against the closed
# form; deviation = e19/j, clean j <= 3e6), first e19 estimate (e19_j,
# clean window j <= 1e6 -- the Newton tolerance is amplified by j^17),
# ROUTE (B): the per-letter Decimal convolution of the d-array re-derives
# sum_{p>=2} C_p = G' e18 by ORDERED-tuple convolution (no multiset
# table, no perm/r! coefficient logic) -- the primary wall for the
# machine-generated 384-term E18 equation.
# Cross-validation vs K2777 published constants + recorded e18 ~ +16197.6.
from decimal import getcontext

src62 = open('/home/user/work/e18kit/e18eighteenth.py').read()
src62 = src62.replace('if __name__ == "__main__":\n    main()', '')
src130 = (src62.replace('getcontext().prec = 62', 'getcontext().prec = 130')
               .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
               .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns62 = {}
exec(src62, ns62)          # sets prec 62
ns130 = {}
exec(src130, ns130)        # sets prec 130 (global context now prec130)

E18_closed = ns62['E18']   # 62-digit closed form (from out-e18-run1)
E18_130 = ns130['E18']     # same formula re-computed at prec130

def rest_at(ns, j):
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j) - ns['E4'] / (j ** 3)
         - ns['E5'] / (j ** 4) - ns['E6'] / (j ** 5) - ns['E7'] / (j ** 6)
         - ns['E8'] / (j ** 7) - ns['E9'] / (j ** 8)
         - ns['E10'] / (j ** 9) - ns['E11'] / (j ** 10)
         - ns['E12'] / (j ** 11) - ns['E13'] / (j ** 12)
         - ns['E14'] / (j ** 13) - ns['E15'] / (j ** 14)
         - ns['E16'] / (j ** 15) - ns['E17'] / (j ** 16))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 18

def e18j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)
            - ns['E10'] / (j ** 8) - ns['E11'] / (j ** 9)
            - ns['E12'] / (j ** 10) - ns['E13'] / (j ** 11)
            - ns['E14'] / (j ** 12) - ns['E15'] / (j ** 13)
            - ns['E16'] / (j ** 14) - ns['E17'] / (j ** 15)) * j ** 16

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

print('=== rest(j) = j^18*(T_lo(x_trunc16)-1), e18 = rest/G\' (Richardson) ===')
print('-- prec62 (valid j <~ 1e3; same one-j-power-per-order law):')
for j in (10 ** 2, 10 ** 3, 10 ** 4):
    r = rest_at(ns62, j)
    tag = '  [GARBAGE: noise ~7.2e-59*1e72 ~ 7e13: excluded]' if j == 10 ** 4 else ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e18_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r2, r3 = rest_at(ns62, 10 ** 2), rest_at(ns62, 10 ** 3)
R23 = (10 * r3 - r2) / 9
print(f'  rich(1e2,1e3): e18 = {float(R23 / ns62["Gp"]):+.6f}'
      '  [informational: truncation-limited at j=1e2]')
print('-- prec130 (primary pair (3e5,3e6); (1e6,1e7) noise-limited, (3e6,3e7) garbage):')
rr = {}
for j in (10 ** 5, 3 * 10 ** 5, 10 ** 6, 3 * 10 ** 6, 10 ** 7, 3 * 10 ** 7, 10 ** 8):
    rr[j] = rest_at(ns130, j)
    if j == 10 ** 7:
        tag = '  [NOISE-LIMITED: ~9.7e-126*1e126 ~ 1 in e18 units: informational]'
    elif j == 3 * 10 ** 7:
        tag = '  [NOISE-GARBAGE: ~3.8e9 in e18 units: excluded]'
    elif j == 10 ** 8:
        tag = '  [GARBAGE: noise ~9.7e18 vs |rest| ~ 1.2e3: excluded]'
    else:
        tag = ''
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e18_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
R36 = (10 * rr[3 * 10 ** 6] - rr[3 * 10 ** 5]) / 9
R67 = (10 * rr[10 ** 7] - rr[10 ** 6]) / 9
R37 = (10 * rr[3 * 10 ** 7] - rr[3 * 10 ** 6]) / 9
print(f'  rich(1e5,1e6):  e18 = {float(R56 / ns130["Gp"]):+.10f}')
print(f'  rich(3e5,3e6):  e18 = {float(R36 / ns130["Gp"]):+.10f}  [primary]')
print(f'  rich(1e6,1e7):  e18 = {float(R67 / ns130["Gp"]):+.10f}  [noise-limited, informational]')
print(f'  rich(3e6,3e7):  e18 = {float(R37 / ns130["Gp"]):+.10f}  [noise-garbage, informational]')
print(f'  closed form e18 = {float(E18_closed):+.10f}')
print("  (rest(j) = G'e18 + C/j + ...; at order 18 the primary Richardson pair")
print('   moves DOWN to (3e5,3e6) from the e17 kit\'s (1e6,1e7) -- 4th')
print('   quantitative confirmation of the noise-window law: the usable')
print('   pair loses one j-power per order)')
print("  rest C/j coefficient: C = (rest - G'e18)*j at j=1e5/3e5/1e6:")
for j in (10 ** 5, 3 * 10 ** 5, 10 ** 6):
    C = (rr[j] - ns130['Gp'] * E18_130) * j
    print(f'    j={j:>11}: C = {float(C):+.4f}')

print()
print('=== Newton e18_j at prec130 (end-to-end; deviation = e19/j) ===')
for j in (10 ** 6, 3 * 10 ** 6):
    v = e18j_at(ns130, j)
    print(f'  j={j:>11}: e18_j = {float(v):+.8f}  '
          f'(closed {float(E18_closed):+.8f}, diff {float(v - E18_closed):+.2e})')
print('  (j=1e7 marginal: j^16-amplified Newton noise ~7e2; j=1e8 garbage)')

print()
print('=== first e19 estimate (e19_j at prec130; clean j <= 1e6) ===')
# e19_j noise = tol * j^17 (tol ~ 7e-110): clean at j <= 1e6 (noise ~7e-8),
# marginal at 3e6 (noise ~9e1), garbage beyond.
for j in (10 ** 5, 3 * 10 ** 5, 10 ** 6, 3 * 10 ** 6):
    tag = '  [marginal: j^17-amplified Newton noise ~9e1]' if j == 3 * 10 ** 6 else ''
    print(f'  j={j:>11}: e19_j = {float(e19j_at(ns130, j)):+.2f}{tag}')
v19 = [float(e19j_at(ns130, j)) for j in (10 ** 5, 3 * 10 ** 5, 10 ** 6)]
print(f'  -> e19 ~= {v19[-1]:.0f} (3-point trend, j <= 1e6 window; monotone)')
r1718 = float(ns130['E18'] / ns130['E17'])
print(f'  -> ratio e18/e17 = {r1718:+.6f}'
      '  (e15/e14 = -2.019286, e16/e15 = -2.033416, e17/e16 = -2.045939)')
print(f'  -> ratio drift: -0.0141 -> -0.0125 -> {r1718 + 2.045939:+.4f} (new)'
      '  (drift law ~ x0.88/step predicted ~ -2.0569)')
e16r = float(ns130['E16'] / ns130['E15'])
e15r = float(ns130['E15'] / ns130['E14'])
e14r = float(ns130['E14'] / ns130['E13'])
print(f'  (exact ratios: e14/e13 = {e14r:+.6f}, e15/e14 = {e15r:+.6f}, '
      f'e16/e15 = {e16r:+.6f}, e17/e16 = -2.045939, e18/e17 = {r1718:+.6f})')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 17                    # dd[k] = d_k, k = 1..16
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 17):
    dd[k] = -ns['E' + str(k + 1)]   # d3=-e4 ... d16=-e17
def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=16,
    of prod d_{k_i}  (= the Taylor [Delta^r]_m = sum over multisets of
    perms/r! * prod).  Pure convolution: no multiset table."""
    arr = [D(0)] * 17
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 17
        for i in range(0, 17):
            if arr[i] == 0:
                continue
            for k in range(1, 17 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]
LSEQ = '?GHKLMNPQRSTUVWXYZJ'
total = D(0)
for p in range(2, 19):
    if p == 18:
        Cp = ns['J0']
    else:
        Cp = D(0)
        for r in range(1, min(p, 18 - p) + 1):
            const = ns[LSEQ[p] + 'c' * r + '0']
            Cp += const * convpow(r)[18 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe18 = ns['Gp'] * E18_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"  G'(c0) * e18 (D-form)    = {float(Gpe18):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe18):.2e}  (prec62 noise floor ~1e-53)')

print()
print('=== cross-validation vs K2777 (independent routes) ===')
# K2777 published prec130 constants (e17 kit, all-digit verified; 55-char
# truncations of prec130-e17-values.txt) and the recorded e18 observation
# ~ +16197.6 (prec130 e18_j 3-point flat at j=3e5/1e6/3e6).
K2777 = {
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
    'Z0': '175.95778759776738978372863736333243946117019415251880',
    'Yc0': '-255.72393626708773036242515270935761170893757335901233',
    'Xcc0': '274.49688780016834498901863398275232943564418015086203',
    'Wccc0': '-190.65071450319275698408855597532001328313591123894026',
    'Vcccc0': '49.302722301442668618898446526616907064515332510076885',
    'Uccccc0': '42.779783051897467348580141512146270645068991362531551',
    'Tcccccc0': '-44.132104158501684600869477582831394622454891415419780',
    'Sccccccc0': '13.965357152708115825501879138995288508762362269879183',
    'Rcccccccc0': '-1.2085495928830222688743013272772532843363039032586000',
    'Gp': '-0.0743957885930626768533748175928733406361568687469858',
    'C0': '7.08115900013084562103232329212931615586048931452241693',
    'e18obs': 16197.6,
}
print('-- my prec130 constants vs K2777 published constants (prefix match):')
allok = True
for name, val in K2777.items():
    if name == 'e18obs':
        continue
    mine = str(ns130[name])
    okk = mine[:len(val)] == val
    allok = allok and okk
    print(f'  {name:10s}: {"PASS" if okk else "FAIL"}  (my prec130: {mine[:60]}...)')
print(f'  constants cross-validation: {"PASS" if allok else "FAIL"}')
print('-- my prec130 closed-form e18 vs recorded observation +16197.6 (3pt flat):')
dd18 = abs(float(E18_130) - K2777['e18obs'])
print(f'  mine (prec130 D-form): {float(E18_130):+.10f}')
print(f'  recorded (K2777)    : {K2777["e18obs"]:+.4f}')
print(f'  |diff| = {dd18:.2e}  -> {"PASS" if dd18 < 0.5 else "FAIL"}')
print('-- my prec130 closed-form e17 vs K2777 published e17 (55-char truncation):')
e17n = ns130['D'](K2777['E17'][:55])
dd17 = abs(ns130['E17'] - e17n)
print(f'  |diff| = {float(dd17):.3e}  (must be < 1e-47: 55-char truncation tail of a ~7874-magnitude value)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
for name in ('GAMMA', 'DELTA', 'E4', 'E5', 'E6', 'E7', 'E8', 'E9', 'E10',
             'E11', 'E12', 'E13', 'E14', 'E15', 'E16', 'E17', 'E18'):
    v130 = ns130[name]
    v62 = ns62[name]
    print(f'  {name:6s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2777 table)')

ok = (abs(E18_130 - E18_closed) < ns62['D'](10) ** -49
      and abs(float(R36 / ns130['Gp']) - float(E18_closed)) < 1e-5
      and abs(float(e18j_at(ns130, 3 * 10 ** 6)) - float(E18_closed)) < 0.05
      and abs(total - Gpe18) < ns62['D'](10) ** -50
      and allok
      and dd18 < 0.5
      and dd17 < ns130['D'](10) ** -47)
print('DBG-EQ18:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq17): (i) |E18_130-E18_closed| < 1e-49, not
# 1e-50: the in-run prec62 noise of the 18th-order constant is ~1e-53
# (noise grows ~x2.5 per order: E16 ~1.6e-54 -> E17 ~4e-54 -> E18 ~1e-53).
# (ii) route (b) < 1e-50: the convolution sums 16-long multisets (vs 15
# for e17).  (iii) e17 tail < 1e-47: the published e17 constant is a
# 55-char truncation of a ~7874-magnitude value (50 decimals).  (iv)
# Richardson primary moves to (3e5,3e6) with gate 1e-5: noise ~4e-9,
# truncation tail ~1e-8; the (1e6,1e7) pair is NOISE-limited at ~1.1
# ABSOLUTE (7e-5 relative) -- the 4th one-j-power-per-order confirmation;
# (3e6,3e7) is noise-garbage (~3.8e9).  (v) e18_j gated to j=3e6 with
# threshold 0.05: deviation = e19/j (~-0.011) dominates; 1e7 is marginal
# (j^16 noise ~7e2), 1e8 garbage.  (vi) e19_j informational at j <= 1e6
# (j^17 noise <= 7e-8); 3e6 marginal (~9e1 noise on a ~-3.3e4 signal).
