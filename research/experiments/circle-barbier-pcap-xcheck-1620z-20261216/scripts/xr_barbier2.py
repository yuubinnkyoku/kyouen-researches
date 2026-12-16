#!/usr/bin/env python3
# XR for K2534 supplementary published values: S x Barbier n1=137 + margins,
# new-budget K table (13 values), S_lo(135)/B*134 floats.
import json
from fractions import Fraction
from math import isqrt, gcd

R = {}
def rec(k, v): R[k] = v; print(k, "=", str(v)[:150])

B = Fraction(204835, 46104)
BM_A = 60
allv = sorted(a*a+c*c for a in range(-BM_A, BM_A+1) for c in range(-BM_A, BM_A+1) if (a, c) != (0, 0))
S = [0]
for m in allv: S.append(S[-1] + isqrt(m << 128))
def Sf(k): return S[k] / 2**64
def gt(k, q, s=64):
    L = S[k]; U = L + k
    qn = q.numerator << s; qd = q.denominator
    if L*qd > qn: return True
    if U*qd <= qn: return False
    raise RuntimeError("undecided")

# n0=135 (verified in xr_barbier.py); n1 under b*n convention
n1 = next(n for n in range(3, 300) if gt(n, B*n))
rec("n1_S_barbier_bn", (n1, n1 == 137))
rec("S_lo_135", Sf(135)); rec("B_134", float(B*134))
rec("margin_135", Sf(135) - float(B*134))          # published 0.615894264
rec("margin_below_134", float(B*133) - Sf(134))    # published 1.344339985
rec("S134_le_B133", not gt(134, B*133))

def KPnew(n):
    k = 0
    while k+1 < len(S) and not gt(k+1, B*(n-1)):
        k += 1
    return k
want = {"136":135, "137":136, "138":136, "139":137, "140":138, "141":138,
        "142":139, "143":140, "144":140, "145":141, "181":164, "182":164, "664":393}
got = {n: KPnew(int(n)) for n in want}
rec("K_table_new", got)
rec("K_table_new_match", got == want)

json.dump(R, open("/home/user/xcheck1620z/xr/xr_barbier2_results.json", "w"), indent=1)
print(json.dumps(R, indent=1))
