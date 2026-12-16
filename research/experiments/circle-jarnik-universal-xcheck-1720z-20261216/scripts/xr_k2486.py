#!/usr/bin/env python3
# xr_k2486.py — XR (independent reimplementation) for K2486 circle-jarnik-universal xcheck.
# Target: research/experiments/circle-jarnik-universal-0245z-20261216/ (1720z lane).
# Written from the README/script-header definitions only; no code shared with the
# published circle_jarnik_universal.js. Python fractions.Fraction, integer arithmetic.
# Reads the target kit's output/log.json (byte-verified copy in this kit's output/,
# or next to this script, or in CWD) for table comparison only.
import json, os, sys
from fractions import Fraction as F

PASS = []; FAIL = []
def rep(name, ok, detail=''):
    (PASS if ok else FAIL).append((name, detail))
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  :: ' + str(detail)))

_here = os.path.dirname(os.path.abspath(__file__))
_log_path = None
for _cand in [os.path.join(_here, '..', 'output', 'log.json'),
              os.path.join(_here, 'output', 'log.json'),
              os.path.join(_here, 'log.json'),
              'log.json']:
    if os.path.exists(_cand):
        _log_path = os.path.normpath(_cand); break
if _log_path is None:
    sys.exit('log.json not found: place the target kit output/log.json in this kit\'s output/ or in CWD')
log = json.load(open(_log_path))

# ---------- exact rational constants ----------
PI_U = F(22, 7); S2_U = F(17, 12); S_U = F(17, 24); JOR_U = F(11, 7)
N0 = 4913; T0 = 17
d = F(1323, 1000); LAM = F(102, 7)
A = F(22,7)*d*d + LAM/d
B = 2*F(22,7)*d*S_U
C = F(22,7)*S_U*S_U

# ---------- rigorous pi bounds: Machin-like, exact Fractions ----------
def atan_frac(x, K):
    # returns (lo, hi) rigorous bounds of atan(x) for 0 < x < 1,
    # alternating series with strictly decreasing terms:
    # partial sums ending with a '+' term are upper bounds, with '-' are lower.
    s = F(0); p = x  # x^(2k+1), starting at x^1
    lo = hi = None
    for k in range(K):
        term = p / (2*k + 1)
        s = s + term if k % 2 == 0 else s - term
        if k % 2 == 0: hi = s
        else: lo = s
        p = p * x * x
    return lo, hi

PI_LO, PI_HI = 16*atan_frac(F(1,5), 60)[0] - 4*atan_frac(F(1,239), 40)[1], \
               16*atan_frac(F(1,5), 60)[1] - 4*atan_frac(F(1,239), 40)[0]

# ---------- independent integer cube root (bisection) ----------
def icbrt(m):
    if m < 0: raise ValueError
    if m == 0: return 0
    lo, hi = 0, 1
    while hi*hi*hi <= m: hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid*mid*mid <= m: lo = mid
        else: hi = mid
    return lo

# ---------- constants block ----------
rep('17^3 = 4913', 17**3 == N0)
rep('sqrt2 <= 17/12 (289 >= 288)', S2_U*S2_U >= 2)
rep('sqrt2/2 <= 17/24 (578 >= 576)', S_U*S_U >= F(1,2))
rep('pi <= 22/7 (own Machin, rigorous)', PI_HI <= PI_U, f'pi in [{float(PI_LO):.15f}, {float(PI_HI):.15f}]')
rep('pi/2 <= 11/7 iff pi <= 22/7', JOR_U == PI_U / 2)
rep('uppers tight: 17/12 < 1.42, 22/7 < 3.143', S2_U < F(142,100) and PI_U < F(3143,1000))
rep('(11/7)(17/12) = 187/84', JOR_U*S2_U == F(187,84))
rep('case A: (22/7)(17/12) = 187/42 <= 187/21', PI_U*S2_U == F(187,42) and F(187,42) <= F(187,21))
rep('4*(187/84) = 187/21', 4*F(187,84) == F(187,21))
rep('4*(17/12) = 17/3', 4*S2_U == F(17,3))
rep('187/21 + 17/3 = 102/7', F(187,21) + F(17,3) == LAM)

# ---------- coefficients ----------
rep('A = 25490845979/1543500000', A == F(25490845979, 1543500000), A)
rep('B = 11781/2000', B == F(11781, 2000), B)
rep('C = 3179/2016', C == F(3179, 2016), C)
rep('A ~ 16.5150', abs(float(A) - 16.5150) < 5e-5, f'{float(A):.6f}')
rep('B = 5.8905 exact', float(B) == 5.8905, f'{float(B)}')
rep('C ~ 1.5769', abs(float(C) - 1.5769) < 5e-5, f'{float(C):.6f}')

# ---------- C8 identity and the main polynomial ----------
ok_c8 = all(F(22,7)*(d*t + S_U)**2 + LAM*t*t/d == A*t*t + B*t + C
            for t in [17, 18, 20, 25, 40])
rep('C8 identity (22/7)(dt+17/24)^2+(102/7)t^2/d == At^2+Bt+C at t=17,18,20,25,40', ok_c8)
P17 = F(17)**3 - A*F(17)**2 - B*17 - C
Pp17 = 3*F(17)**2 - 2*A*17 - B
Pdd17 = 3*17 - A
rep('P(17) = 14840828861/385875000 > 0', P17 == F(14840828861, 385875000) and P17 > 0, P17)
rep("P'(17) = 115608437491/385875000 > 0", Pp17 == F(115608437491, 385875000) and Pp17 > 0, Pp17)
rep('3*17 - A = 53227654021/1543500000 > 0', Pdd17 == F(53227654021, 1543500000) and Pdd17 > 0, Pdd17)
ok_pt = all(F(t)**3 - A*t*t - B*t - C > 0 for t in range(17, 500))
rep('P(t) > 0 for all integer t in [17,500)', ok_pt)

# ---------- spot verification with integer D (independent bisection cube root) ----------
def spot_bound(n):
    D = icbrt((51*n) // 22) + 1
    bound = PI_U*(F(D) + S_U)**2 + LAM*F(n, D)
    return D, bound, F(n) - bound

D1, b1, s1 = spot_bound(4913)
rep('spot n=4913: integer-D bound < n, slack ~ 33.9',
    b1 < 4913 and 33.85 < float(s1) < 33.95, f'D={D1} slack={float(s1):.3f}')

ns = list(range(4913, 5101)) + [6000, 8000, 10000, 20000, 49130, 100000, 1000000]
worst = None
ok_spot = True
for n in ns:
    _, b, s = spot_bound(n)
    if b >= n: ok_spot = False; break
    if worst is None or s < worst[1]: worst = (n, s)
rep('SPOT 195 values ([4913,5100] + 7 samples): bound < n all; tightest n=4913 slack~33.9',
    ok_spot and len(ns) == 195 and worst[0] == 4913, f'tightest n={worst[0]} slack={float(worst[1]):.3f}')
rep('SPOT tightest is n=4913 slack~33.9', worst[0] == 4913 and 33.85 < float(worst[1]) < 33.95)

# ---------- s_n machinery (independent implementation) ----------
def comb3(k): return k*(k-1)*(k-2)//6

def mcap(n):
    if n <= 132 or n % 2 == 0 or n >= N0: return n
    return n + 1

ok_regime = all(mcap(n) == (n if (n <= 132 or n % 2 == 0 or n >= 4913) else n+1)
                for n in list(range(1, 300)) + [4911, 4912, 4913, 4914, 60000])
rep('mcap regime (n<=132 | even | n>=4913 -> n; odd 133..4911 -> n+1)', ok_regime)

def lbWithCap(n, M):
    k = 4
    while True:
        if n*n - k <= comb3(k)*(M-3): return k
        k += 1

def lbUniv(n): return lbWithCap(n, mcap(n))
def lbExact(n): return lbWithCap(n, n)
def lbSafe(n): return lbWithCap(n, n+1)

def thresholds(lbFn, lo, hi, ks, step=1):
    # up-set threshold: min n in [lo,hi] with lb(n') >= k for all n' in [n,hi]
    vals = [(n, lbFn(n)) for n in range(lo, hi+1, step)]
    out = {}
    for k in ks:
        last = -1
        for i, (n, v) in enumerate(vals):
            if v < k: last = i
        if last < len(vals) - 1: out[k] = vals[last+1][0]
    return out

pub_un = {int(k): v for k, v in log['sn_universal_thresholds_nge_k'].items()}
pub_ex = {int(k): v for k, v in log['sn_exact_thresholds_nge_k_nge4913'].items()}
pub_sf = {int(k): v for k, v in log['sn_safe_odd_thresholds_nge_k_odd_133_4911'].items()}

mine_un = thresholds(lbUniv, 17, 60000, sorted(pub_un))
rep('universal table k=8..73 (66 rows) matches published log', mine_un == pub_un,
    f'{len(mine_un)} rows, k={min(mine_un)}..{max(mine_un)}')
mono_un = all(mine_un[k] <= mine_un[k+1] for k in range(min(mine_un), max(mine_un)))
rep('universal thresholds non-decreasing in k', mono_un)

k2482 = {7: 17, 8: 32, 9: 53, 10: 82, 11: 118, 12: 164, 13: 218, 14: 284}
mine_k2482 = thresholds(lbUniv, 17, 60000, sorted(k2482))
rep('K2482 cross: k=7..14 -> 17/32/53/82/118/164/218/284', mine_k2482 == k2482,
    ' '.join(str(mine_k2482[k]) for k in sorted(mine_k2482)))

mine_ex = thresholds(lbExact, N0, 60000, sorted(pub_ex))
rep('exact table k=30..73 (44 rows) matches published log', mine_ex == pub_ex,
    f'{len(mine_ex)} rows, k={min(mine_ex)}..{max(mine_ex)}')

mine_sf = thresholds(lbSafe, 133, 4911, sorted(pub_sf), step=2)
rep('safe odd table k=10..32 (23 rows) matches published log', mine_sf == pub_sf,
    f'{len(mine_sf)} rows, k={min(mine_sf)}..{max(mine_sf)}')

prev = -1; mono_ex = True
for n in range(N0, 60001):
    L = lbExact(n)
    if L < prev: mono_ex = False; break
    prev = L
rep("LB'(4913) = 32 and LB'(n) non-decreasing on [4913,60000]",
    lbExact(N0) == 32 and mono_ex)
rep("LB''(133) = 11", lbSafe(133) == 11)
same = all(lbExact(n) == lbUniv(n) for n in range(N0, 6001))
rep('lbExact = lbUniv for all n in [4913,6000] (regime identity)', same)
upset_ok = True
for k in [10, 20, 32, 50, 70]:
    t = mine_un.get(k)
    if t is None: continue
    for n in range(t, 60001):
        if lbUniv(n) < k: upset_ok = False; break
    if not upset_ok: break
rep('up-set direct verification for k in {10,20,32,50,70} (universal)', upset_ok)

open_count = sum(1 for n in range(17, 4914)
                 if not (n <= 132 or n % 2 == 0 or n >= 4913))
rep("LB''(4911) = LB'(4913) = 32 (regime continuity)",
    lbSafe(4911) == 32 and lbExact(4913) == 32 and lbSafe(4911) == lbExact(4913))
rep('open set = odd [133,4911], count 2390',
    open_count == 2390 and (4911-133)//2 + 1 == 2390, f'count={open_count}')

for n in [4913, 10000, 20000, 60000]:
    v = float(lbExact(n)) / (6*n)**(1/3)
    rep(f'ASYM LB\'(n)/(6n)^(1/3) at {n}', 1.0 < v < 1.1, f'{v:.13f}')

print()
print(f'XR: {len(PASS)} PASS, {len(FAIL)} FAIL')
sys.exit(1 if FAIL else 0)
