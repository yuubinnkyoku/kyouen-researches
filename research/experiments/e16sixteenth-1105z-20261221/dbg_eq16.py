#!/usr/bin/env python3
# Independent semi-numeric verification of e16 via direct tLoX evaluation.
# With d truncated at k=14 (d15=0), [T_lo(x)-1]_16 = (j^-16 equation with
# d15=0) = -(G' d15_true) = G' e16, so rest(j) = j^16 (T_lo(x_trunc14)-1)
#   = G' e16 + C/j + O(1/j^2)  ->  Richardson -> e16 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124): the prec62 rest
# is only valid for j <~ 1e4 (tLoX noise ~1e-61 * j^16), prec130 up to
# j ~ 1e7 at Richardson grade (noise(T-1) ~ 7.2e-127 * j^16: 3e-15 at
# 1e7, 2.9e-7 at 3e7 -- the (3e6,3e7) Richardson pair is NOISE-LIMITED
# at order 16, one j-power worse than e15; the j=1e8 rest point is
# garbage: noise ~ 7.2e-127*1e128 ~ 72 vs |rest| ~ 286).
# Also: Newton e16_j at prec130 (end-to-end check against the closed form;
# deviation = e17/j), first e17 estimate (e17_j, clean window j <= 1e7 --
# the Newton tolerance is amplified by j^15, one order up from the K2775
# j^14 lesson), ROUTE (B): the per-letter Decimal convolution of the
# d-array re-derives sum_{p>=2} C_p = G' e16 by ORDERED-tuple convolution
# (no multiset table, no perm/r! coefficient logic) -- the primary wall
# for the machine-generated 230-term E16 equation.
# Cross-validation vs K2775 published constants + recorded e16 ~ +3848.58.
from decimal import getcontext

src62 = open('/home/user/work/e10kit/e16sixteenth.py').read()
src62 = src62.replace('if __name__ == "__main__":\n    main()', '')
src130 = (src62.replace('getcontext().prec = 62', 'getcontext().prec = 130')
               .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
               .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns62 = {}
exec(src62, ns62)          # sets prec 62
ns130 = {}
exec(src130, ns130)        # sets prec 130 (global context now prec130)

E16_closed = ns62['E16']   # 62-digit closed form (from out-e16-run1)
E16_130 = ns130['E16']     # same formula re-computed at prec130

def rest_at(ns, j):
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j) - ns['E4'] / (j ** 3)
         - ns['E5'] / (j ** 4) - ns['E6'] / (j ** 5) - ns['E7'] / (j ** 6)
         - ns['E8'] / (j ** 7) - ns['E9'] / (j ** 8)
         - ns['E10'] / (j ** 9) - ns['E11'] / (j ** 10)
         - ns['E12'] / (j ** 11) - ns['E13'] / (j ** 12)
         - ns['E14'] / (j ** 13) - ns['E15'] / (j ** 14))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 16

def e16j_at(ns, j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - ns['GAMMA'] - ns['DELTA'] / j - ns['E4'] / (j * j)
            - ns['E5'] / (j ** 3) - ns['E6'] / (j ** 4) - ns['E7'] / (j ** 5)
            - ns['E8'] / (j ** 6) - ns['E9'] / (j ** 7)
            - ns['E10'] / (j ** 8) - ns['E11'] / (j ** 9)
            - ns['E12'] / (j ** 10) - ns['E13'] / (j ** 11)
            - ns['E14'] / (j ** 12) - ns['E15'] / (j ** 13)) * j ** 14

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

print('=== rest(j) = j^16*(T_lo(x_trunc14)-1), e16 = rest/G\' (Richardson) ===')
print('-- prec62 (valid j <~ 1e4):')
for j in (10 ** 3, 10 ** 4):
    r = rest_at(ns62, j)
    print(f'  j={j:>8}: rest={float(r):+.6f}  e16_raw={float(r / ns62["Gp"]):+.6f}')
r3, r4 = rest_at(ns62, 10 ** 3), rest_at(ns62, 10 ** 4)
R34 = (10 * r4 - r3) / 9
print(f'  rich(1e3,1e4): e16 = {float(R34 / ns62["Gp"]):+.8f}')
print('-- prec130 (clean j <= 3e7; j=1e8 is garbage for order 16):')
rr = {}
for j in (10 ** 6, 3 * 10 ** 6, 10 ** 7, 3 * 10 ** 7, 10 ** 8):
    rr[j] = rest_at(ns130, j)
    tag = '  [GARBAGE: noise ~7.2e-127*1e128 ~ 72 vs |rest| ~ 286: excluded]' if j == 10 ** 8 else ''
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e16_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R67 = (10 * rr[10 ** 7] - rr[10 ** 6]) / 9
R37 = (10 * rr[3 * 10 ** 7] - rr[3 * 10 ** 6]) / 9
print(f'  rich(1e6,1e7):  e16 = {float(R67 / ns130["Gp"]):+.10f}')
print(f'  rich(3e6,3e7):  e16 = {float(R37 / ns130["Gp"]):+.10f}')
print(f'  closed form e16 = {float(E16_closed):+.10f}')
print("  (rest(j) = G'e16 + C/j + ...: C ~ +1.008 across j=1e6..3e7;")
print('   the j=1e8 point is prec130 rounding amplified by j^16, i.e.')
print('   noise(T-1) ~ 7.2e-127 -- the same noise field the K2774 X(c0)')
print('   incident measured at prec62 as 7.2e-59)')

print()
print('=== Newton e16_j at prec130 (end-to-end; deviation = e17/j) ===')
for j in (10 ** 7, 3 * 10 ** 7):
    v = e16j_at(ns130, j)
    print(f'  j={j:>11}: e16_j = {float(v):+.8f}  '
          f'(closed {float(E16_closed):+.8f}, diff {float(v - E16_closed):+.2e})')
print('  (j=1e8 excluded: the K2775 lesson -- Newton tolerance amplified')
print('   by j^14 gives e16_j(1e8) = +4532.5 garbage; j <= 3e7 is clean)')

print()
print('=== first e17 estimate (e17_j at prec130; clean j <= 1e7) ===')
# e17_j noise = tol * j^15 (tol ~ 7e-110): clean at j <= 1e7, marginal at
# 3e7 (noise ~2e3 on a ~-7.8e3 signal), garbage at 1e8.
for j in (10 ** 6, 3 * 10 ** 6, 10 ** 7, 3 * 10 ** 7):
    tag = '  [marginal: j^15-amplified Newton noise ~2e3]' if j == 3 * 10 ** 7 else ''
    print(f'  j={j:>11}: e17_j = {float(e17j_at(ns130, j)):+.4f}{tag}')
v17 = [float(e17j_at(ns130, j)) for j in (10 ** 6, 3 * 10 ** 6, 10 ** 7)]
e17est = v17[-1]
print(f'  -> e17 ~= {e17est:.1f} (3-point trend, j <= 1e7 window)')
print(f'  -> ratio e17/e16 = {e17est / float(E16_closed):+.4f}'
      '  (e14/e13 = -2.0033, e15/e14 = -2.0194, e16/e15 = -2.0334)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 15                    # dd[k] = d_k, k = 1..14
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 15):
    dd[k] = -ns['E' + str(k + 1)]   # d3=-e4 ... d14=-e15
def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=14,
    of prod d_{k_i}  (= the Taylor [Delta^r]_m = sum over multisets of
    perms/r! * prod).  Pure convolution: no multiset table."""
    arr = [D(0)] * 15
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 15
        for i in range(0, 15):
            if arr[i] == 0:
                continue
            for k in range(1, 15 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]
LSEQ = '?GHKLMNPQRSTUVWXY'
total = D(0)
for p in range(2, 17):
    if p == 16:
        Cp = ns['Y0']
    else:
        Cp = D(0)
        for r in range(1, min(p, 16 - p) + 1):
            const = ns[LSEQ[p] + 'c' * r + '0']
            Cp += const * convpow(r)[16 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe16 = ns['Gp'] * E16_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f'  G\'(c0) * e16 (D-form)    = {float(Gpe16):+.10f}')
print(f'  |route-b - D-form| = {abs(total - Gpe16):.2e}  (prec62 noise floor ~1e-54)')

print()
print('=== cross-validation vs K2775 (independent routes) ===')
# K2775 published prec130 constants (e15 kit, all-digit verified) and the
# recorded e16 observation +3848.58 (prec130 e16_j 4-point flat).
K2775 = {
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
    'E14': '937.2950458409538196438349580760609509485987472590902300',
    'E15': '-1892.6669678060564502447955897048963883372200611341461',
    'X0': '81.226096309794192485428058155404455205691565159339876',
    'Wc0': '-96.91075181587322716872397396562955670594419063585058',
    'Vcc0': '78.654671299992959769288323508084997686324384492670198',
    'Uccc0': '-31.956162739472819081718943402289416543677908585826196',
    'Tcccc0': '-7.713515194800030960094942275787380385910713284838316',
    'Sccccc0': '15.505789458113589385686034804163792804542674910738087',
    'Rcccccc0': '-6.014464817418372952615236202644186424169534625659340',
    'Qccccccc0': '0.61260693152901481433752258835395706638034463645654241',
    'e16obs': 3848.58,
}
print('-- my prec130 constants vs K2775 published constants (prefix match):')
allok = True
MODNAME = {'gamma': 'GAMMA', 'delta': 'DELTA'}
for name, val in K2775.items():
    if name == 'e16obs':
        continue
    mine = str(ns130[MODNAME.get(name, name)])
    okk = mine[:len(val)] == val
    allok = allok and okk
    print(f'  {name:10s}: {"PASS" if okk else "FAIL"}  (my prec130: {mine[:60]}...)')
print(f'  constants cross-validation: {"PASS" if allok else "FAIL"}')
print('-- my prec130 closed-form e16 vs recorded observation +3848.58 (4pt flat):')
dd16 = abs(float(E16_130) - K2775['e16obs'])
print(f'  mine (prec130 D-form): {float(E16_130):+.10f}')
print(f'  recorded (K2775)    : {K2775["e16obs"]:+.4f}')
print(f'  |diff| = {dd16:.2e}  -> {"PASS" if dd16 < 5e-4 else "FAIL"}')
print('-- my prec130 closed-form e15 vs K2775 published e15 (55-char truncation):')
e15n = ns130['D'](K2775['E15'][:55])
dd15 = abs(ns130['E15'] - e15n)
print(f'  |diff| = {float(dd15):.3e}  (must be < 1e-48: 55-char truncation tail of a ~1892-magnitude value)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
for name in ('GAMMA', 'DELTA', 'E4', 'E5', 'E6', 'E7', 'E8', 'E9', 'E10',
             'E11', 'E12', 'E13', 'E14', 'E15', 'E16'):
    v130 = ns130[name]
    v62 = ns62[name]
    print(f'  {name:6s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2775 table)')

ok = (abs(E16_130 - E16_closed) < ns62['D'](10) ** -51
      and abs(float(R67 / ns130['Gp']) - float(E16_closed)) < 1e-6
      and abs(float(R37 / ns130['Gp']) - float(E16_closed)) < 2e-5
      and abs(float(e16j_at(ns130, 10 ** 7)) - float(E16_closed)) < 2e-3
      and abs(total - Gpe16) < ns62['D'](10) ** -52
      and allok
      and dd16 < 5e-4
      and abs(ns130['E15'] - e15n) < ns130['D'](10) ** -48)
print('DBG-EQ16:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq15): (i) |E16_130-E16_closed| < 1e-51, not
# 1e-52: the in-run prec62 noise of the 16th-order constant is ~1.6e-54
# (noise grows ~x2.6 per order: E14 ~2.4e-55 -> E15 ~6e-55 -> E16
# ~1.6e-54), so 1e-52 could fail on pure prec62 roundoff.  (ii) route
# (b) < 1e-52: the convolution sums 14-long multisets (vs 13 for e15),
# slightly more roundoff.  (iii) e15 tail < 1e-48: the published e15
# constant is a 55-char truncation of a ~1892-magnitude value (4 int
# digits -> 49 decimals, tail ~1e-49... use 1e-48 margin).  (iv)
# Richardson pairs (1e6,1e7) and (3e6,3e7) only: the j=1e8 rest point
# is GARBAGE for order 16 (noise ~7.2e-127 * 1e128 ~ 72 vs |rest| ~ 286).
# The (1e6,1e7) pair is truncation-limited (C2/j^2 ~ 3.6e-9 in e16
# units, gate 1e-6); the (3e6,3e7) pair is NOISE-limited (7.2e-127 *
# (3e7)^16 * 10/9 / G' ~ 3.9e-6 expected, observed 3.26e-6, gate 2e-5 =
# 5x margin) -- one j-power worse than the e15 kit, where the same
# pair was truncation-limited at 2e-10.  (v) e16_j gated to
# j <= 3e7 with threshold 2e-3 at j=1e7: deviation = e17/j (~-7.8e-4)
# dominates; at j=1e8 the j^14 amplification is garbage (K2775 lesson).
# (vi) e17_j gated to j <= 1e7 (informational): the j^15 amplification
# makes 3e7 marginal (~2e3 noise) and 1e8 garbage.
