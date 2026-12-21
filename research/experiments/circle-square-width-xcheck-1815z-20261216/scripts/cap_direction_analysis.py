#!/usr/bin/env python3
# cap_direction_analysis.py — quantify the P_hi vs P_lo cap-direction issue in
# K2538's K_P^{(4)} table and up-set rows.
#
# Soundness fact (elementary):
#   m = maxCircle(n) satisfies P_true(m) <= budget  (P x SQUARE chain)
#   For k with P_lo(k) > budget:  P_true(k) >= P_lo(k) > budget  =>  m < k
#   Hence  maxCircle(n) <= K_lo(n) := max{k: P_lo(k) <= budget}   [CERTIFIED]
#   K_hi(n) := max{k: P_hi(k) <= budget}  satisfies K_hi <= K_true <= K_lo,
#   and "maxCircle <= K_hi" is NOT certified by this argument.
# The published K_P^{(4)} uses P_hi (kit convention: P_hi = P_lo + m units).
import math, json
from math import gcd, isqrt

S12 = 10**12
def flo12(m2): return isqrt(m2 * S12 * S12)      # floor(sqrt(m2)*1e12)
def flo24(m2): return isqrt(m2 * 10**48)          # floor(sqrt(m2)*1e24)
def is_sq(m2):
    r = isqrt(m2); return r*r == m2

R = 40
prim = []
for a in range(-R, R+1):
    a2 = a*a
    for b in range(-R, R+1):
        m2 = a2 + b*b
        if m2 == 0 or m2 > R*R: continue
        if gcd(abs(a), abs(b)) == 1:
            prim.append((m2, a, b))
prim.sort(key=lambda t: (t[0], t[1], t[2]))

Plo = [0]; PhiKit = [0]; PhiTight = [0]; Plo24 = [0]; Phi24 = [0]
s = 0; sk = 0; st = 0; s24 = 0; h24 = 0
nsq = 0
for (m2, a, b) in prim:
    lo = flo12(m2); l24 = flo24(m2)
    s += lo; s24 += l24
    if not is_sq(m2):
        nsq += 1
        st = s + nsq          # tight: add 1 only per non-square
        h24 += 1
    else:
        st = s + nsq
    sk = s + (len(Plo))        # kit: add 1 per term unconditionally
    Plo.append(s); PhiKit.append(sk); PhiTight.append(st)
    Plo24.append(s24); Phi24.append(s24 + h24)

def cap(arr, den, num, n, scale=S12):
    # max k with arr[k]*den <= num*(n-1)*scale
    rhs = num * (n-1) * scale
    lo, hi = 0, len(arr)-1
    while lo < hi:
        mid = (lo+hi+1)//2
        if arr[mid]*den <= rhs: lo = mid
        else: hi = mid-1
    return lo

KP4_kit  = lambda n: cap(PhiKit, 1, 4, n)
KP4_tight= lambda n: cap(PhiTight, 1, 4, n)
KP4_lo   = lambda n: cap(Plo, 1, 4, n)
KP4_lo24 = lambda n: cap(Plo24, 1, 4, n, 10**24)

# 1) where do the conventions differ on [17,10000]?
diff_kit_lo = []
diff_kit_tight = []
diff_lo_12_24 = []
for n in range(17, 10001):
    a, b, c, d = KP4_kit(n), KP4_tight(n), KP4_lo(n), KP4_lo24(n)
    if a != c: diff_kit_lo.append((n, a, c))
    if a != b: diff_kit_tight.append((n, a, b))
    if c != d: diff_lo_12_24.append((n, c, d))
print("== KP4 convention differences on n in [17,10000] ==")
print("kit(P_hi=Plo+m) vs lo(P_lo):        ", len(diff_kit_lo), diff_kit_lo[:10])
print("kit vs tight(P_hi=Plo+#nonsq):       ", len(diff_kit_tight), diff_kit_tight[:10])
print("lo@1e-12 vs lo@1e-24:               ", len(diff_lo_12_24), diff_lo_12_24[:10])

# 2) boundary forensics at every n where kit != lo
print("\n== boundary forensics (kit != lo) ==")
for (n, a, c) in diff_kit_lo[:20]:
    k = a + 1  # first k excluded by kit convention
    # high-precision distance of P_true(k) from the budget
    # P_true in [Plo24[k]/1e24, Phi24tight/1e24]
    plo24 = Plo24[k] / 10**24
    budget = 4*(n-1)
    dist = plo24 - budget
    print(f"n={n}: KP4_kit={a} KP4_lo={c}  k*={k}  P_lo24(k*)-budget = {dist:.3e}  (P_true(k*)-budget >= {dist:.3e})")

# 3) chain-domain claim: K_P^{(4)}(n) <= n for n >= 69 — under the SOUND cap K_lo
viol_lo = [n for n in range(69, 5001) if KP4_lo(n) > n]
viol_kit = [n for n in range(69, 5001) if KP4_kit(n) > n]
print("\n== chain domain [69,5000]: cap(n) > n ==")
print("kit convention violations:", len(viol_kit), viol_kit[:10])
print("SOUND K_lo violations:    ", len(viol_lo), viol_lo[:10])

# 4) up-set table under the three conventions
def Lmax(k): return (k*(k-1))//6
def C3(k): return k*(k-1)*(k-2)//6
def LBp(n):
    for k in range(4, 401):
        if n*n - k <= C3(k)*(n-3): return k
    return 401
def LBcap(n, kp):
    for k in range(4, 401):
        if n*n - k <= Lmax(k)*(n-3) + (C3(k)-Lmax(k))*(kp-3): return k
    return 401
def upset(kpfn):
    tab = {}
    for k in range(12, 49):
        found = -1
        for n in range(17, 10001):
            if max(LBp(n), LBcap(n, kpfn(n))) >= k:
                found = n; break
        tab[k] = found
    return tab
pub = {12:133,13:167,14:204,15:246,16:292,17:342,18:396,19:455,20:518,
       21:587,22:659,23:736,24:818,25:906,26:998,27:1096,28:1198,29:1305,
       30:1414,31:1531,32:1654,33:1781,34:1913,35:2051,36:2193,37:2342,
       38:2495,39:2654,40:2819,41:2990,42:3165,43:3346,44:3533,45:3726,
       46:3923,47:4127,48:4338}
tab_kit = upset(KP4_kit)
tab_tight = upset(KP4_tight)
tab_lo = upset(KP4_lo)
print("\n== up-set table (k=12..48) vs published ==")
mm = [(k, tab_kit[k], pub[k]) for k in pub if tab_kit[k] != pub[k]]
print("kit convention vs published mismatches:", mm)
mm2 = [(k, tab_tight[k], pub[k]) for k in pub if tab_tight[k] != pub[k]]
print("tight convention vs published mismatches:", mm2)
mm3 = [(k, tab_lo[k], pub[k]) for k in pub if tab_lo[k] != pub[k]]
print("SOUND K_lo convention vs published mismatches:", mm3)

# 5) same analysis for the Barbier-budget K_P (K2534/K2535) — 1720z found
#    stability there; verify with our own numbers on [17,10000]
Bn, Bd = 204835, 46104
KPB_kit = lambda n: cap(PhiKit, Bd, Bn, n)
KPB_lo = lambda n: cap(Plo, Bd, Bn, n)
diffB = [n for n in range(17, 10001) if KPB_kit(n) != KPB_lo(n)]
print("\n== Barbier K_P: kit vs lo on [17,10000]:", len(diffB), diffB[:10])

# 6) S-based K (K2532 cross pins K(664)=433, K(4913)=1648): direction note only
print("\nsummary written to cap-direction-results.json")
json.dump({
  "diff_kit_lo_first20": diff_kit_lo[:20], "n_diff_kit_lo": len(diff_kit_lo),
  "n_diff_kit_tight": len(diff_kit_tight), "n_diff_lo_12_24": len(diff_lo_12_24),
  "chain_domain_viol_kit": viol_kit[:10], "chain_domain_viol_lo": viol_lo[:10],
  "upset_mismatch_kit": mm, "upset_mismatch_tight": mm2, "upset_mismatch_lo": mm3,
  "barbier_n_diff": len(diffB),
}, open("cap-direction-results.json", "w"), indent=1)
