#!/usr/bin/env python3
# xr_k2535.py — independent re-derivation of K2535 (curve-type split counting bound)
# Third-party xcheck, 1720z long-lane. No code shared with the published JS kit.
# Exact integer / Fraction arithmetic throughout.

import sys, json
from fractions import Fraction
from math import gcd, isqrt

def log(*a): print(*a, file=sys.stderr)

R = {}  # results

# ============ XR-CONST: constants ============
def atan_partial(x, K, end):
    s = Fraction(0); hi = None; lo = None
    for k in range(K + 1):
        s += Fraction((-1) ** k, (2 * k + 1) * x ** (2 * k + 1))
        if k % 2 == 0: hi = s
        else: lo = s
    return hi, lo

KK = 40
hi5, lo5 = atan_partial(5, KK, None)
hi239, lo239 = atan_partial(239, KK, None)
pi_hi = 16 * hi5 - 4 * lo239      # ends + on atan5, - on atan239 -> overestimate
pi_lo = 16 * lo5 - 4 * hi239      # underestimate
F355 = Fraction(355, 113)
F577 = Fraction(577, 408)
B = Fraction(204835, 46104)
chk_pi_hi = pi_hi <= F355
chk_pi_lo = pi_lo >= Fraction(31415926535, 10 ** 10)
chk_B_prod = (B == F355 * F577)
chk_sqrt2 = (577 ** 2 == 2 * 408 ** 2 + 1)  # 577/408 > sqrt(2)
# pi*sqrt(2) <= pi_hi*(577/408) <= (355/113)*(577/408) = B
chk_B_ge_pisqrt2 = (pi_hi * F577 <= B)
R['XR-CONST'] = {
    'pi_le_355_113': chk_pi_hi, 'pi_lo_ok': chk_pi_lo,
    'B_eq_product': chk_B_prod, 'sqrt2_bound': chk_sqrt2,
    'B_ge_pi_sqrt2': chk_B_ge_pisqrt2,
    'pi_hi': float(pi_hi), 'B': float(B),
    'pass': chk_pi_hi and chk_pi_lo and chk_B_prod and chk_sqrt2 and chk_B_ge_pisqrt2,
}
log('XR-CONST done', R['XR-CONST']['pass'])

# ============ XR-PRIM: primitive vectors, both orientations, |v| <= 35 ============
RP, AMAX = 35, 1225
pv = []
for x in range(-RP, RP + 1):
    for y in range(-RP, RP + 1):
        if x == 0 and y == 0: continue
        a = x * x + y * y
        if a > AMAX: continue
        if gcd(abs(x), abs(y)) != 1: continue
        pv.append((a, x, y))
pv.sort()
n_prim = len(pv)
mu = [0] * (RP + 1); mu[1] = 1
for i in range(1, RP + 1):
    for j in range(2 * i, RP + 1, i): mu[j] -= mu[i]
def count_all(M):
    c = 0; r = isqrt(M)
    for x in range(-r, r + 1):
        for y in range(-r, r + 1):
            if x == 0 and y == 0: continue
            if x * x + y * y <= M: c += 1
    return c
mob = sum(mu[d] * count_all(AMAX // (d * d)) for d in range(1, RP + 1))
R['XR-PRIM'] = {'n_prim': n_prim, 'mobius_cross': mob, 'expected_2344': n_prim == 2344,
                'pass': n_prim == mob == 2344}
log('XR-PRIM done', R['XR-PRIM']['pass'])

# ============ XR-KP: prefix sums, two precisions ============
# script-precision: scale 1e12, hi = (isqrt(a*1e24)+1)/1e12   (reproduces the kit exactly)
# true-precision:   scale 1e24, interval [isqrt(a*1e48)/1e24, +k/1e24]
S1 = 10 ** 12
floors12 = [0] * (n_prim + 1)
for i, (a, x, y) in enumerate(pv):
    floors12[i + 1] = floors12[i] + isqrt(a * S1 * S1) + 1   # P_hi (upper bounds)
S2 = 10 ** 24
floors24 = [0] * (n_prim + 1)
for i, (a, x, y) in enumerate(pv):
    floors24[i + 1] = floors24[i] + isqrt(a * S2 * S2)          # lower bounds of true sum

def P_hi12(k):  # the kit's upper-bound prefix
    return Fraction(floors12[k], S1)

def cmp_true(k, q, escalate=True):
    """Compare true P(k)=sum sqrt(a_i) with Fraction q. Returns -1 (<), 1 (>), 0 (ambiguous-give-up)."""
    num = q.numerator; den = q.denominator
    lo = floors24[k] * den; hi = (floors24[k] + k) * den; qs = num * S2
    if hi < qs: return -1
    if lo > qs: return 1
    if not escalate: return 0
    # escalate: recompute at scale 1e36
    S3 = 10 ** 36
    f = 0
    for i in range(k): f += isqrt(pv[i][0] * S3 * S3)
    lo3 = f * den; hi3 = (f + k) * den; qs3 = num * S3
    if hi3 < qs3: return -1
    if lo3 > qs3: return 1
    return 0  # unresolved even at 1e-36 (would need algebraic equality; report)

def KP_script(n):
    """exact reproduction of the kit's KcapP: max{k : P_hi12(k) <= B*(n-1)}"""
    q = B * (n - 1)
    if P_hi12(1) > q: return 0
    lo, hi = 1, n_prim
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if P_hi12(mid) <= q: lo = mid
        else: hi = mid - 1
    return lo

def KP_true(n):
    """max{k : trueP(k) <= B*(n-1)} via interval comparison with escalation"""
    q = B * (n - 1)
    if cmp_true(1, q) == 1: return 0
    lo, hi = 1, n_prim
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if cmp_true(mid, q) <= 0: lo = mid
        else: hi = mid - 1
    return lo

NMAX = 10000
kps = [0] * (NMAX + 1)
kpt = [0] * (NMAX + 1)
min_margin = None  # smallest |trueP(k)-B(n-1)| at the two boundary comparisons, as float
unresolved = []
for n in range(17, NMAX + 1):
    kps[n] = KP_script(n)
    kpt[n] = KP_true(n)
    if kps[n] != kpt[n]:
        unresolved.append({'n': n, 'kp_script': kps[n], 'kp_true': kpt[n]})
# robustness margin at every n: distance of B(n-1) from trueP at kp boundary
# (report the minimum over n of min gap at k=kps[n] and k=kps[n]+1)
def true_gap(k, q):
    """signed gap q - trueP(k) as Fraction-safe float via interval; None if ambiguous"""
    num = q.numerator; den = q.denominator
    lo = floors24[k] * den; hi = (floors24[k] + k) * den; qs = num * S2
    if hi < qs: return (qs - hi) / (den * S2)
    if lo > qs: return (qs - lo) / (den * S2)
    return None
worst = None
for n in range(17, NMAX + 1):
    q = B * (n - 1)
    for k in (kps[n], kps[n] + 1):
        g = true_gap(k, q)
        if g is not None:
            ag = abs(g)
            if worst is None or ag < worst[0]: worst = (ag, n, k)
R['XR-KP'] = {
    'kp_script_eq_kp_true_all_n_17_10000': (len(unresolved) == 0),
    'discrepancies': unresolved[:20],
    'K_P_90': kps[90], 'K_P_140': kps[140], 'K_P_664': kps[664], 'K_P_2000': kps[2000],
    'spot_ok': kps[90] == 89 and kps[140] == 119 and kps[664] == 335 and kps[2000] == 698,
    'kp_le_n_minus_1_for_n_ge_89_up_to_10000': all(kpt[n] <= n - 1 for n in range(89, NMAX + 1)),
    'min_boundary_gap': worst,
    'pass': (len(unresolved) == 0 and kps[90] == 89 and kps[140] == 119
             and kps[664] == 335 and kps[2000] == 698
             and all(kpt[n] <= n - 1 for n in range(89, NMAX + 1))),
}
log('XR-KP done', R['XR-KP']['pass'], 'worst gap', worst)

# ============ XR-PP: R'', LB'', LB', up-set tables ============
def Ck3(k): return k * (k - 1) * (k - 2) // 6
def Lmax(k): return (k * (k - 1)) // 6
def Rpp(n, k, capC):
    L = Lmax(k); C3 = Ck3(k)
    return L * (n - 3) + (C3 - L) * (capC - 3)
def LBpp(n, capC):
    n2 = n * n
    for k in range(4, 401):
        if n2 - k <= Rpp(n, k, capC): return k
    return 401
def LBp(n):
    n2 = n * n
    for k in range(4, 401):
        if n2 - k <= Ck3(k) * (n - 3): return k
    return 401

LBpT = [0] * (NMAX + 1)
LBppT = [0] * (NMAX + 1)
LBppSelfT = [0] * (NMAX + 1)
for n in range(17, NMAX + 1):
    LBpT[n] = LBp(n)
    LBppT[n] = LBpp(n, kpt[n])   # true-precision cap (== script cap, verified above)
    LBppSelfT[n] = LBpp(n, n)

def Nk(k, bound):
    for n in range(17, NMAX + 1):
        if bound(n) >= k: return n
    return -1

# new up-set table k=12..48
nk_star = {}
for k in range(12, 49):
    nk_star[k] = Nk(k, lambda n: max(LBpT[n], LBppT[n]))
pub_new = {12: 140, 13: 175, 14: 215, 15: 258, 16: 307, 17: 359, 18: 416, 19: 478, 20: 545,
           21: 615, 22: 692, 23: 774, 24: 860, 25: 952, 26: 1049, 27: 1151, 28: 1257,
           29: 1369, 30: 1486, 31: 1609, 32: 1737, 33: 1870, 34: 2009, 35: 2153, 36: 2304,
           37: 2459, 38: 2621, 39: 2788, 40: 2962, 41: 3140, 42: 3325, 43: 3516, 44: 3711,
           45: 3915, 46: 4123, 47: 4337, 48: 4557}
tab_ok = all(nk_star[k] == v for k, v in pub_new.items())

# K2478 reduction: LB''(n, capC=n) == LB'(n) identity + K2533 published 26 rows
ident_ok = all(Rpp(n, k, n) == Ck3(k) * (n - 3) for n in (100, 163, 500, 1000) for k in (5, 12, 20, 30))
pub_k2533 = {7: 17, 8: 32, 9: 53, 10: 82, 11: 118, 12: 163, 13: 218, 14: 284, 15: 362, 16: 453,
             17: 558, 18: 678, 19: 814, 20: 967, 21: 1138, 22: 1328, 23: 1538, 24: 1769,
             25: 2022, 26: 2298, 27: 2598, 28: 2923, 29: 3274, 30: 3652, 31: 4058, 32: 4493}
cross_ok = True; cross_mism = []
for k, v in pub_k2533.items():
    n = Nk(k, lambda n: LBppSelfT[n])
    if n != v: cross_ok = False; cross_mism.append({'k': k, 'got': n, 'want': v})

# order sync
ord_hi = all(LBppT[n] >= LBpT[n] for n in range(89, NMAX + 1))
ord_lo = all(LBppT[n] <= LBpT[n] for n in range(17, 89))
R['XR-PP'] = {
    'upset_k12_48_all_match': tab_ok, 'Nk_star': nk_star,
    'reduction_identity': ident_ok, 'k2533_cross_26rows': cross_ok, 'cross_mism': cross_mism,
    'lbpp_ge_lbp_n_ge_89': ord_hi, 'lbpp_le_lbp_17_88': ord_lo,
    'pass': tab_ok and ident_ok and cross_ok and ord_hi and ord_lo,
}
log('XR-PP done', R['XR-PP']['pass'])

# ============ XR-EX: the README example row (N_12 = 140) ============
kp140 = kpt[140]
r11 = Rpp(140, 11, kp140)
r12 = Rpp(140, 12, kp140)
lhs11 = 140 ** 2 - 11   # 19589
lhs12 = 140 ** 2 - 12   # 19588
readme_r11 = 19077; readme_r12 = 25718
R['XR-EX'] = {
    'K_P_140': kp140,
    'Rpp_140_11': r11, 'displayed_products_140_11': f'{Lmax(11)}*137 + {Ck3(11)-Lmax(11)}*{kp140-3}',
    'readme_total_140_11': readme_r11, 'readme_arithmetic_erratum': r11 != readme_r11,
    'exclusion_11_holds': r11 < lhs11,
    'Rpp_140_12': r12, 'readme_total_140_12': readme_r12, 'readme_arithmetic_erratum_12': r12 != readme_r12,
    'non_exclusion_12_holds': r12 >= lhs12,
    'LBpp_140': LBppT[140], 'LBp_140': LBpT[140],
    'max_139': max(LBpT[139], LBppT[139]),
    'decision_unchanged': (r11 < lhs11) and (r12 >= lhs12),
    'pass': (r11 != readme_r11) and (r12 != readme_r12) and (r11 < lhs11) and (r12 >= lhs12)
            and LBppT[140] == 12 and max(LBpT[139], LBppT[139]) <= 11,
}
log('XR-EX done', R['XR-EX'])

# ============ XR-ASYMP: asymptotic rows ============
rows = []
for n in (500, 1000, 2000, 5000, 10000):
    lpp, lp = LBppT[n], LBpT[n]
    rows.append({'n': n, 'LBpp': lpp, 'LBp': lp,
                 'ratio': round(lpp / lp, 4),
                 'n49': round(lpp / round(n ** (4 / 9)), 4)})
pub_rows = [(500, 19, 16, 1.1875, 1.1875), (1000, 25, 20, 1.25, 1.1363),
            (2000, 33, 24, 1.375, 1.1379), (5000, 49, 33, 1.4848, 1.1136),
            (10000, 67, 41, 1.6341, 1.1166)]
asy_ok = all(r['n'] == p[0] and r['LBpp'] == p[1] and r['LBp'] == p[2]
             and abs(r['ratio'] - p[3]) <= 5e-4 and abs(r['n49'] - p[4]) <= 5e-4
             for r, p in zip(rows, pub_rows))
R['XR-ASYMP'] = {'rows': rows, 'match_published': asy_ok, 'pass': asy_ok}
log('XR-ASYMP done', R['XR-ASYMP']['pass'])

# ============ XR-CHAIN: validity domain of the 2nd inequality ============
# Sum(L,m) = L*(n-3) + (C-L)*(m-3);  R'' = Lmax*(n-3) + (C-Lmax)*(K_P-3)
# identity: R'' - Sum = (Lmax-L)*(n-m) + (C-Lmax)*(K_P-m)   [exact]
import random
random.seed(1720)
ident_ok = True
for _ in range(20000):
    n = random.randint(4, 300); k = random.randint(4, 60)
    L = random.randint(0, Lmax(k)); m = random.randint(3, 400); KP = random.randint(m, 500)
    C = Ck3(k); Lm = Lmax(k)
    lhs = Lm * (n - 3) + (C - Lm) * (KP - 3)
    s = L * (n - 3) + (C - L) * (m - 3)
    if lhs - s != (Lm - L) * (n - m) + (C - Lm) * (KP - m):
        ident_ok = False; break
# concrete failure at n=4: K_P(4), maxCircle(4)=8 (published census), L=0
kp4 = KP_true(4)
rpp4 = Rpp(4, 4, kp4)
sum4 = 0 * (4 - 3) + (Ck3(4) - 0) * (8 - 3)   # L=0, m=maxCircle(4)=8
R['XR-CHAIN'] = {
    'identity_holds': ident_ok,
    'condition': 'Sum <= R\'\' for all admissible (L,m) iff n >= m; with m <= maxCircle(n) the chain needs maxCircle(n) <= n',
    'n4_K_P': kp4, 'n4_Rpp_4': rpp4, 'n4_Sum_L0_m8': sum4,
    'n4_chain_fails': sum4 > rpp4,
    'pass': ident_ok and sum4 > rpp4,
}
log('XR-CHAIN done', R['XR-CHAIN'])

allpass = all(v.get('pass', False) for v in R.values())
out = {'meta': {'xr': 'xr_k2535.py', 'session': '1720z long-lane xcheck of K2535',
                'generated': __import__('datetime').datetime.utcnow().isoformat() + 'Z'},
       'checks': R, 'allPass': allpass}
with open(sys.argv[1] if len(sys.argv) > 1 else '/home/user/xcheck1720z/xr/xr-results.json', 'w') as f:
    json.dump(out, f, indent=1)
print('allPass=', allpass)
for k, v in R.items():
    print(k, 'PASS' if v.get('pass') else 'FAIL')
