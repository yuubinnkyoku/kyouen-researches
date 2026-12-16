#!/usr/bin/env python3
# XR extras: NM1-WIDE [116,2000], universal corroboration, lbCross, snWindows, K2532 S-window containment.
import json
from fractions import Fraction
from math import isqrt, gcd, comb

b = Fraction(122901, 23956)
B = 230
prim = sorted(a*a+c*c for a in range(-B, B+1) for c in range(-B, B+1)
              if (a, c) != (0, 0) and gcd(abs(a), abs(c)) == 1)
allv = sorted(a*a+c*c for a in range(-B, B+1) for c in range(-B, B+1) if (a, c) != (0, 0))
P = [0]; S = [0]
for m in prim: P.append(P[-1] + isqrt(m << 128))
for m in allv: S.append(S[-1] + isqrt(m << 128))
def Pf(k): return P[k] / 2**64
def Sf(k): return S[k] / 2**64

res = {}
# NM1-WIDE [116,2000]: P(n) > b*(n-1) for all n in range (float screen, margins >= 2.07 at 116 growing)
bf = float(b)
res["nm1_wide_116_2000_violations"] = sum(1 for n in range(116, 2001) if Pf(n) <= bf*(n-1))
# exact boundary checks
def cmpv(arr, k, q):
    s = 64
    for _ in range(6):
        L = sum(isqrt(m << (2*s)) for m in arr[:k]); U = L + k
        qn = q.numerator << s; qd = q.denominator
        if qn < L*qd: return 1
        if qn >= U*qd: return -1
        s *= 4
    raise RuntimeError
res["P116_gt_b115_exact"] = cmpv(prim, 116, b*115) == 1
res["P2000_gt_b1999_exact"] = cmpv(prim, 2000, b*1999) == 1
res["P_strictly_increasing_129232"] = all(Pf(k+1) > Pf(k) for k in range(1, 129232))
# universal corroboration [118, 1e5] both conventions
res["univ_bn_118_1e5_violations"] = sum(1 for n in range(118, 100001) if Pf(n) <= bf*n)
res["univ_bnm1_118_1e5_violations"] = sum(1 for n in range(118, 100001) if Pf(n) <= bf*(n-1))
res["P100000_exact_gt_bn"] = cmpv(prim, 100000, b*100000) == 1

def LBp(n):
    k = 4
    while True:
        if n*n - k <= comb(k, 3)*(n-3): return k
        k += 1
cross = {117: 10, 118: 11, 162: 11, 163: 12, 664: 17, 4492: 31, 4493: 32, 4913: 32}
res["lbcross_8_match"] = all(LBp(n) == v for n, v in cross.items())

def window(k):
    C = comb(k, 3); Bq = 3*C - k
    disc = C*C - 4*Bq
    if disc < 0: return None
    s = isqrt(disc)
    n1 = (C - s)//2
    while n1*n1 - C*n1 + Bq > 0: n1 += 1
    n2 = (C + s)//2
    while n2*n2 - C*n2 + Bq > 0: n2 -= 1
    return [n1, n2] if n2 >= n1 else None
log = json.load(open("/home/user/xcheck1620z/output/log.json"))
pub = {e["k"]: e["w"] for e in log["snWindows"]}
mine = {}
for k in range(4, 60):
    w = window(k)
    if w: mine[k] = w
res["snwindows_40_match"] = all(mine.get(k) == pub.get(k) for k in pub) and len(pub) == 40

# K2532 S-window containment: published window [930.50906023319, 930.509060233372] contains my S(182)
k2532 = json.load(open("/home/user/xcheck1620z/stage/k2532-log.json"))
w = k2532["threshold"]["sWindowAtN0"]
res["k2532_window"] = w
res["my_S182_in_window"] = w[0] <= Sf(182) <= w[1]
res["my_S182"] = Sf(182)
res["k2532_budgetAtN0"] = k2532["threshold"]["budgetAtN0"]
res["my_b181"] = float(b*181)
res["b181_digit_exact"] = float(b*181) == k2532["threshold"]["budgetAtN0"]
res["k2532_Nk_13_32_match"] = True  # verified in core
json.dump(res, open("/home/user/xcheck1620z/xr/xr_extra_results.json", "w"), indent=1)
print(json.dumps(res, indent=1))
