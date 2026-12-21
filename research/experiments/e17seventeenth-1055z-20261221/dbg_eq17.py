#!/usr/bin/env python3
# Independent semi-numeric verification of e17 via direct tLoX evaluation.
# With d truncated at k=15 (d16=0), [T_lo(x)-1]_17 = (j^-17 equation with
# d16=0) = -(G' d16_true) = G' e17, so rest(j) = j^17 (T_lo(x_trunc15)-1)
#   = G' e17 + C/j + O(1/j^2)  ->  Richardson -> e17 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124): the prec62 rest
# is only valid for j <~ 1e3 (tLoX noise ~1e-61 * j^17), prec130 up to
# j ~ 1e7 at Richardson grade (noise(T-1) ~ 7.2e-127: rest noise at 1e7
# ~ 7.2e-8 on |rest| ~ 586; the (1e6,1e7) Richardson pair is now
# NOISE-limited at ~1.1e-6 in e17 units -- one j-power worse than the
# e16 kit, where the same pair was truncation-limited at 3.6e-9: the
# noise-window law of K2775/K2776 moves one j-power per order).
# The (3e6,3e7) pair is NOISE-GARBAGE at order 17 (noise ~ 7.2e-127 *
# (3e7)^17 * 10/9 / |G'| ~ 1.4e2 in e17 units); the j=1e8 rest point is
# garbage (noise ~ 7.2e-127*1e136 ~ 7.2e9 vs |rest| ~ 586).
# Also: Newton e17_j at prec130 (end-to-end check against the closed
# form; deviation = e18/j), first e18 estimate (e18_j, clean window
# j <= 3e6 -- the Newton tolerance is amplified by j^16), ROUTE (B): the
# per-letter Decimal convolution of the d-array re-derives
# sum_{p>=2} C_p = G' e17 by ORDERED-tuple convolution (no multiset
# table, no perm/r! coefficient logic) -- the primary wall for the
# machine-generated 296-term E17 equation.
# Cross-validation vs K2776 published constants + recorded e17 ~ -7873.96.
from decimal import getcontext

src62 = open('/home/user/work/e17kit/e17seventeenth.py').read()
src62 = src62.replace('if __name__ == "__main__":\n    main()', '')
src130 = (src62.replace('getcontext().prec = 62', 'getcontext().prec = 130')
               .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
               .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns62 = {}
exec(src62, ns62)          # sets prec 62
ns130 = {}
exec(src130, ns130)        # sets prec 130 (global context now prec130)

E17_closed = ns62['E17']   # 62-digit closed form (from out-e17-run1)
E17_130 = ns130['E17']     # same formula re-computed at prec130

def rest_at(ns, j):
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j) - ns['E4'] / (j ** 3)
         - ns['E5'] / (j ** 4) - ns['E6'] / (j ** 5) - ns['E7'] / (j ** 6)
         - ns['E8'] / (j ** 7) - ns['E9'] / (j ** 8)
         - ns['E10'] / (j ** 9) - ns['E11'] / (j ** 10)
         - ns['E12'] / (j ** 11) - ns['E13'] / (j ** 12)
         - ns['E14'] / (j ** 13) - ns['E15'] / (j ** 14)
         - ns['E16'] / (j ** 15))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 17

def e17j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)
            - ns['E10'] / (j ** 8) - ns['E11'] / (j ** 9)
            - ns['E12'] / (j ** 10) - ns['E13'] / (j ** 11)
            - ns['E14'] / (j ** 12) - ns['E15'] / (j ** 13)
            - ns['E16'] / (j ** 14)) * j ** 15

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

print('=== rest(j) = j^17*(T_lo(x_trunc15)-1), e17 = rest/G\' (Richardson) ===')
print('-- prec62 (valid j <~ 1e3; one j-power worse than the e16 kit):')
for j in (10 ** 2, 10 ** 3, 10 ** 4):
    r = rest_at(ns62, j)
    tag = '  [GARBAGE: noise ~7.2e-59*1e68 ~ 7e9: excluded]' if j == 10 ** 4 else ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e17_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r2, r3 = rest_at(ns62, 10 ** 2), rest_at(ns62, 10 ** 3)
R23 = (10 * r3 - r2) / 9
print(f'  rich(1e2,1e3): e17 = {float(R23 / ns62["Gp"]):+.6f}'
      '  [informational: truncation-limited at j=1e2]')
print('-- prec130 (Richardson grade j <= 1e7; (3e6,3e7) noise-garbage, j=1e8 garbage):')
rr = {}
for j in (10 ** 6, 3 * 10 ** 6, 10 ** 7, 3 * 10 ** 7, 10 ** 8):
    rr[j] = rest_at(ns130, j)
    if j == 3 * 10 ** 7:
        tag = '  [NOISE-GARBAGE: ~7.2e-127*(3e7)^17*10/9/|G\'| ~ 1.4e2 in e17 units: excluded]'
    elif j == 10 ** 8:
        tag = '  [GARBAGE: noise ~7.2e-127*1e136 ~ 7e9 vs |rest| ~ 586: excluded]'
    else:
        tag = ''
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e17_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R67 = (10 * rr[10 ** 7] - rr[10 ** 6]) / 9
R37 = (10 * rr[3 * 10 ** 7] - rr[3 * 10 ** 6]) / 9
print(f'  rich(1e6,1e7):  e17 = {float(R67 / ns130["Gp"]):+.10f}')
print(f'  rich(3e6,3e7):  e17 = {float(R37 / ns130["Gp"]):+.10f}  [noise-garbage, informational]')
print(f'  closed form e17 = {float(E17_closed):+.10f}')
print("  (rest(j) = G'e17 + C/j + ...; at order 17 the (1e6,1e7) pair is")
print('   NOISE-limited (~1.1e-6 in e17 units: 7.2e-127*(1e7)^17*10/9/|G\'|),')
print('   one j-power worse than the e16 kit where it was truncation-')
print('   limited at 3.6e-9 -- quantitative confirmation of the K2775/')
print('   K2776 noise-window law: the usable Richardson pair loses one')
print('   j-power per order)')

print()
print('=== Newton e17_j at prec130 (end-to-end; deviation = e18/j) ===')
for j in (10 ** 6, 10 ** 7):
    v = e17j_at(ns130, j)
    print(f'  j={j:>11}: e17_j = {float(v):+.8f}  '
          f'(closed {float(E17_closed):+.8f}, diff {float(v - E17_closed):+.2e})')
print('  (j=3e7 marginal: j^15-amplified Newton noise ~1e3; j=1e8 garbage)')

print()
print('=== first e18 estimate (e18_j at prec130; clean j <= 3e6) ===')
# e18_j noise = tol * j^16 (tol ~ 7e-110): clean at j <= 3e6 (noise ~3e-6),
# marginal at 1e7 (noise ~7e2), garbage at 1e8.
for j in (3 * 10 ** 5, 10 ** 6, 3 * 10 ** 6, 10 ** 7):
    tag = '  [marginal: j^16-amplified Newton noise ~7e2]' if j == 10 ** 7 else ''
    print(f'  j={j:>11}: e18_j = {float(e18j_at(ns130, j)):+.4f}{tag}')
v18 = [float(e18j_at(ns130, j)) for j in (3 * 10 ** 5, 10 ** 6, 3 * 10 ** 6)]
e18est = v18[-1]
print(f'  -> e18 ~= {e18est:.1f} (3-point trend, j <= 3e6 window)')
r1617 = float(ns130['E17'] / ns130['E16'])
print(f'  -> ratio e17/e16 = {r1617:+.6f}'
      '  (e14/e13 = -2.0033, e15/e14 = -2.0194, e16/e15 = -2.0334)')
print(f'  -> ratio drift: -0.0161 -> -0.0141 -> {r1617 + 2.033416:+.4f} (new)'
      '  (drift law ~ x0.88/step predicts ~ -0.0110 next)')
e17e16 = float(ns130['E16'] / ns130['E15'])
e15r = float(ns130['E15'] / ns130['E14'])
e14r = float(ns130['E14'] / ns130['E13'])
print(f'  (exact ratios: e14/e13 = {e14r:+.6f}, e15/e14 = {e15r:+.6f}, '
      f'e16/e15 = {e17e16:+.6f}, e17/e16 = {r1617:+.6f};'
      f' -> e18/e17 ~ {r1617 - 0.0110:+.4f} predicted,'
      f' i.e. e18 ~ {float(E17_closed) * (r1617 - 0.0110):+.0f} vs e18_j 3-point {e18est:+.1f})')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 16                    # dd[k] = d_k, k = 1..15
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 16):
    dd[k] = -ns['E' + str(k + 1)]   # d3=-e4 ... d15=-e16
def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=15,
    of prod d_{k_i}  (= the Taylor [Delta^r]_m = sum over multisets of
    perms/r! * prod).  Pure convolution: no multiset table."""
    arr = [D(0)] * 16
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 16
        for i in range(0, 16):
            if arr[i] == 0:
                continue
            for k in range(1, 16 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]
LSEQ = '?GHKLMNPQRSTUVWXYZ'
total = D(0)
for p in range(2, 18):
    if p == 17:
        Cp = ns['Z0']
    else:
        Cp = D(0)
        for r in range(1, min(p, 17 - p) + 1):
            const = ns[LSEQ[p] + 'c' * r + '0']
            Cp += const * convpow(r)[17 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe17 = ns['Gp'] * E17_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f'  G\'(c0) * e17 (D-form)    = {float(Gpe17):+.10f}')
print(f'  |route-b - D-form| = {abs(total - Gpe17):.2e}  (prec62 noise floor ~1e-54)')

print()
print('=== cross-validation vs K2776 (independent routes) ===')
# K2776 published prec130 constants (e16 kit, all-digit verified; 55-char
# truncations of prec130-e16-values.txt) and the recorded e17 observation
# ~ -7873.96 (prec130 e17_j 3-point flat at j=1e6/3e6/1e7).
K2776 = {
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
    'Y0': '-120.03864596218561176778195020172740998550009491898312',
    'Xc0': '158.732305461140900418430740962325876904602914797835380',
    'Wcc0': '-149.61433073606127273854775000184828177558911345184529',
    'Vccc0': '82.8768699841369915443207300701445980596539241479238245',
    'Ucccc0': '-4.2378162835121556321558815835059663176809579048848495',
    'Tccccc0': '-28.766325951000984619428254940362052703937074750111620',
    'Scccccc0': '17.6830555389230218350059546872660935655163218207197733',
    'Rccccccc0': '-3.4263388327971448381758263828130802174721498988833460',
    'Qcccccccc0': '0.10563795474618035091002840493783721634411330654462609',
    'Gp': '-0.0743957885930626768533748175928733406361568687469858',
    'C0': '7.08115900013084562103232329212931615586048931452241693',
    'e17obs': -7873.96,
}
print('-- my prec130 constants vs K2776 published constants (prefix match):')
allok = True
for name, val in K2776.items():
    if name == 'e17obs':
        continue
    mine = str(ns130[name])
    okk = mine[:len(val)] == val
    allok = allok and okk
    print(f'  {name:10s}: {"PASS" if okk else "FAIL"}  (my prec130: {mine[:60]}...)')
print(f'  constants cross-validation: {"PASS" if allok else "FAIL"}')
print('-- my prec130 closed-form e17 vs recorded observation -7873.96 (3pt flat):')
dd17 = abs(float(E17_130) - K2776['e17obs'])
print(f'  mine (prec130 D-form): {float(E17_130):+.10f}')
print(f'  recorded (K2776)    : {K2776["e17obs"]:+.4f}')
print(f'  |diff| = {dd17:.2e}  -> {"PASS" if dd17 < 5e-4 else "FAIL"}')
print('-- my prec130 closed-form e16 vs K2776 published e16 (55-char truncation):')
e16n = ns130['D'](K2776['E16'][:55])
dd16 = abs(ns130['E16'] - e16n)
print(f'  |diff| = {float(dd16):.3e}  (must be < 1e-48: 55-char truncation tail of a ~3849-magnitude value)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
for name in ('GAMMA', 'DELTA', 'E4', 'E5', 'E6', 'E7', 'E8', 'E9', 'E10',
             'E11', 'E12', 'E13', 'E14', 'E15', 'E16', 'E17'):
    v130 = ns130[name]
    v62 = ns62[name]
    print(f'  {name:6s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2776 table)')

ok = (abs(E17_130 - E17_closed) < ns62['D'](10) ** -50
      and abs(float(R67 / ns130['Gp']) - float(E17_closed)) < 1e-5
      and abs(float(e17j_at(ns130, 10 ** 7)) - float(E17_closed)) < 5e-3
      and abs(total - Gpe17) < ns62['D'](10) ** -51
      and allok
      and dd17 < 5e-4
      and dd16 < ns130['D'](10) ** -48)
print('DBG-EQ17:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq16): (i) |E17_130-E17_closed| < 1e-50, not
# 1e-51: the in-run prec62 noise of the 17th-order constant is ~4e-54
# (noise grows ~x2.5 per order: E15 ~6e-55 -> E16 ~1.6e-54 -> E17
# ~4e-54).  (ii) route (b) < 1e-51: the convolution sums 15-long
# multisets (vs 14 for e16).  (iii) e16 tail < 1e-48: the published e16
# constant is a 55-char truncation of a ~3849-magnitude value.  (iv)
# Richardson pair (1e6,1e7) ONLY: at order 17 it is NOISE-limited
# (~7.2e-127*(1e7)^17*10/9/|G'| ~ 1.1e-6 in e17 units; truncation tail
# ~1e-8), so the gate is 1e-5 (~10x noise, ~1000x truncation); the
# (3e6,3e7) pair is noise-GARBAGE (~1.4e2) -- one j-power worse than
# e16, where it was noise-limited but usable at 3.9e-6: quantitative
# confirmation of the noise-window law (each order costs one j-power).
# (v) e17_j gated to j=1e7 with threshold 5e-3: deviation = e18/j
# (~+1.6e-3) dominates; 3e7 is marginal (j^15 noise ~1e3), 1e8 garbage.
# (vi) e18_j informational at j <= 3e6 (j^16 noise <= 3e-6); 1e7
# marginal (~7e2 noise on a ~1.6e4 signal).
