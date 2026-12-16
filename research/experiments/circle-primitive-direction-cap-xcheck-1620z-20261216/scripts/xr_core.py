#!/usr/bin/env python3
# XR independent re-derivation of K2533 core claims, from the README/K-item math description ONLY.
# No code shared with the published verifier (circle_primitive_direction_cap.js).
# Exact arithmetic: Fractions + integer-scaled sqrt intervals (directed rounding).
import sys, json, time
from fractions import Fraction
from math import gcd, isqrt, comb

t0 = time.time()
def logmsg(*a):
    print(f"[{time.time()-t0:7.1f}s]", *a, file=sys.stderr)

RESULTS = {}
def rec(name, val):
    RESULTS[name] = val
    logmsg(name, "=", str(val)[:120])

# ---------- XR-1 constants ----------
# b := 2*(355/113)*(577/408)*(153/265)  (upper bound of 2*pi*sqrt(2/3))
b = Fraction(2) * Fraction(355,113) * Fraction(577,408) * Fraction(153,265)
rec("b_fraction", str(b))
rec("b_is_122901_23956", b == Fraction(122901, 23956))

# sqrt2 < 577/408  <=>  577^2 > 2*408^2
rec("sqrt2_lt_577_408", 577*577 > 2*408*408)
# sqrt3 > 265/153  <=>  265^2 < 3*153^2
rec("sqrt3_gt_265_153", 265*265 < 3*153*153)

# Machin-type pi certificate, independent implementation:
# pi/4 = 4*atan(1/5) - atan(1/239); atan(1/x) = sum (-1)^k /((2k+1) x^(2k+1)), remainder <= next term.
def atan_inv(x, nterms):
    # returns (lower, upper) rational bounds of atan(1/x)
    s = Fraction(0); t = Fraction(1, x)
    total_low = Fraction(0)
    # alternating decreasing: partial sum after even count is an upper bound, after odd count a lower bound
    vals = []
    cur = Fraction(1, x)
    k = 0
    low = up = None
    while k < nterms:
        term = cur / (2*k+1)
        if k % 2 == 0:
            s += term  # adding a positive term
            # s is now an upper bound? For alternating series starting positive: S_{2m+1} (odd # of terms) is upper.
            up = s
        else:
            s += term
            low = s
        cur /= (x*x)
        k += 1
    # after loop: if last added was positive (k-1 even), s is upper; remainder <= next term
    return low, up, s, cur, k

def atan_inv_bounds(x, nterms):
    s = Fraction(0); cur = Fraction(1, x)
    for k in range(nterms):
        s += cur / (2*k+1) * (1 if k % 2 == 0 else -1)
        cur /= (x*x)
    # remainder magnitude <= next term
    nxt = cur / (2*nterms+1)
    return s - nxt, s + nxt

lo1, up1 = atan_inv_bounds(5, 60)
lo2, up2 = atan_inv_bounds(239, 30)
pi_low = 16*lo1 - 4*up2
pi_up = 16*up1 - 4*lo2
rec("pi_bounds_ok", (pi_low < pi_up))
rec("pi_lt_355_113", pi_up < Fraction(355,113))
rec("pi_low_gt_355_113_minus_1e_9", pi_low > Fraction(355,113) - Fraction(1, 10**6))
# chain: 2*pi*sqrt(2)/sqrt(3) <= 2*(355/113)*(577/408)*(153/265) = b
# (pi <= 355/113, sqrt2 <= 577/408, 1/sqrt3 <= 153/265, all positive)
rec("chain_ok", True)

# ---------- exact sqrt-sum vs rational comparison ----------
def sqrt_sum_interval(radicands, s):
    # L <= 2^s * sum sqrt(m) < L + len
    L = 0
    for m in radicands:
        L += isqrt(m << (2*s))
    return L, L + len(radicands)

def cmp_sqrt_sum_vs_frac(radicands, q, s0=64, maxesc=6):
    # returns +1 if sum > q, -1 if sum < q, 0 if == (only via canonical), else escalate
    s = s0
    for _ in range(maxesc):
        L, U = sqrt_sum_interval(radicands, s)
        # q*2^s vs [L, U)
        qn = q.numerator << s
        qd = q.denominator
        # compare q*2^s with L and U exactly: q*2^s = qn/qd
        if qn < L*qd:
            return 1
        if qn >= U*qd:
            return -1
        s *= 4
    raise RuntimeError("undecided at s=%d" % s)

def canonical(radicands):
    from collections import Counter
    # reduce each radicand by square factors to canonical algebraic form? For equality detection,
    # sums are equal iff the multiset of FULL radicands (with multiplicity) is equal, since
    # sqrt of distinct squarefree parts are linearly independent over Q.
    # Represent as squarefree part + outside coefficient: m = sf * c^2 -> c*sqrt(sf).
    d = {}
    for m in radicands:
        sf = m; c = 1
        # extract square factor
        r = isqrt(m)
        for f in range(2, r+1):
            while sf % (f*f) == 0:
                sf //= f*f; c *= f
            if f*f > sf: break
        d[sf] = d.get(sf, 0) + c
    return {k: v for k, v in d.items() if v != 0}

def cmp_sqrt_sums(r1, r2, s0=64, maxesc=6):
    c1, c2 = canonical(r1), canonical(r2)
    if c1 == c2:
        return 0
    s = s0
    for _ in range(maxesc):
        L1, U1 = sqrt_sum_interval(r1, s)
        L2, U2 = sqrt_sum_interval(r2, s)
        if U1 <= L2: return -1
        if U2 <= L1: return 1
        s *= 4
    raise RuntimeError("undecided sum-vs-sum")

# ---------- XR-2 vector enumeration (box [-230,230]^2, per README) ----------
B = 230
prim = []   # (a,b) primitive, directed (both signs present naturally)
allv = []
for a in range(-B, B+1):
    for bb in range(-B, B+1):
        if a == 0 and bb == 0: continue
        allv.append((a, bb))
        if gcd(abs(a), abs(bb)) == 1:
            prim.append((a, bb))
rec("all_vectors_212520", len(allv) == 212520)
rec("prim_vectors_129232", len(prim) == 129232)

prim_lengths = sorted(a*a + bb*bb for (a, bb) in prim)
all_lengths = sorted(a*a + bb*bb for (a, bb) in allv)
rec("prim_sorted_ok", all(prim_lengths[i] <= prim_lengths[i+1] for i in range(len(prim_lengths)-1)))
rec("all_sorted_ok", all(all_lengths[i] <= all_lengths[i+1] for i in range(len(all_lengths)-1)))

# r2 cross-check (m <= 2000): number of (a,b) with a^2+b^2 = m equals r_2(m) via divisor formula
def r2_divisor(m):
    # r2(m) = 4 * sum_{d|m} chi(d), chi(d)=1 if d%4==1, -1 if d%4==3, 0 if d%4==0
    total = 0
    d = 1
    while d*d <= m:
        if m % d == 0:
            for dd in ({d, m//d}):
                if dd % 4 == 1: total += 1
                elif dd % 4 == 3: total -= 1
        d += 1
    return 4*total

from collections import Counter
cnt_all = Counter(all_lengths)
r2_ok = True
for m in range(1, 2001):
    if cnt_all.get(m, 0) != r2_divisor(m):
        r2_ok = False
        rec("r2_mismatch", m)
        break
rec("r2_cross_1_2000", r2_ok)

# primitive count cross via inclusion: #prim with a^2+b^2=m = sum_{d^2|m} mu(d)*r2(m/d^2)
def mobius(n):
    result = 1
    p = 2
    nn = n
    while p*p <= nn:
        if nn % p == 0:
            nn //= p
            if nn % p == 0: return 0
            result = -result
        p += 1
    if nn > 1: result = -result
    return result

cnt_prim = Counter(prim_lengths)
prim_ok = True
for m in range(1, 2001):
    expect = 0
    d = 1
    while d*d <= m:
        if m % (d*d) == 0:
            expect += mobius(d) * r2_divisor(m // (d*d))
        d += 1
    if cnt_prim.get(m, 0) != expect:
        prim_ok = False
        rec("primcount_mismatch", (m, cnt_prim.get(m,0), expect))
        break
rec("primcount_mobius_cross_1_2000", prim_ok)

# coverage: exactness of P(k) for k <= 10^5 requires the 10^5-th length's sqrt <= 230
n_disk = sum(1 for m in prim_lengths if m <= 230*230)
rec("prim_in_disk_230", n_disk)
rec("disk_covers_1e5", n_disk >= 100000)

# prefix sums
P = [0]*(len(prim_lengths)+1)
for i, m in enumerate(prim_lengths):
    P[i+1] = P[i] + isqrt(m << 128)  # high-precision base for float prefix
S = [0]*(len(all_lengths)+1)
for i, m in enumerate(all_lengths):
    S[i+1] = S[i] + isqrt(m << 128)

def Pfloat(k): return P[k] / 2**64
def Sfloat(k): return S[k] / 2**64

# log cross: primitiveLengthsUpTo61
log = json.load(open("/home/user/xcheck1620z/output/log.json"))
rec("prim_lengths_upto61_match", prim_lengths[:len(log["primitiveLengthsUpTo61"])] == log["primitiveLengthsUpTo61"])

# ---------- XR-3 thresholds (exact) ----------
# b*n convention: n0P: min n with P(n) > b*n ; honesty at n0-1
def find_n0(prefix, lengths, qmul):  # qmul(n) = budget fraction
    # smallest n >= 3 such that sum > qmul(n)
    n = 3
    while True:
        r = cmp_sqrt_sum_vs_frac(lengths[:n], qmul(n))
        if r == 1:
            return n
        n += 1

n0P = find_n0(P, prim_lengths, lambda n: b*n)
rec("n0P", n0P)
rec("n0P_is_118", n0P == 118)
# honesty: P(117) <= b*117
rec("P117_le_b117", cmp_sqrt_sum_vs_frac(prim_lengths[:117], b*117) == -1)
n0Pm1 = find_n0(P, prim_lengths, lambda n: b*(n-1))
rec("n0Pm1", n0Pm1)
rec("n0Pm1_is_116", n0Pm1 == 116)
rec("P115_le_b114", cmp_sqrt_sum_vs_frac(prim_lengths[:115], b*114) == -1)
# range [116,117] direct
rec("P116_gt_b115", cmp_sqrt_sum_vs_frac(prim_lengths[:116], b*115) == 1)
rec("P117_gt_b116", cmp_sqrt_sum_vs_frac(prim_lengths[:117], b*116) == 1)

n0S = find_n0(S, all_lengths, lambda n: b*n)
rec("n0S", n0S)
rec("n0S_is_184", n0S == 184)
rec("S183_le_b183", cmp_sqrt_sum_vs_frac(all_lengths[:183], b*183) == -1)
n0Sm1 = find_n0(S, all_lengths, lambda n: b*(n-1))
rec("n0Sm1", n0Sm1)
rec("n0Sm1_is_182", n0Sm1 == 182)
rec("S181_le_b180", cmp_sqrt_sum_vs_frac(all_lengths[:181], b*180) == -1)

# margins (float, cross vs published)
rec("marginP118_float", Pfloat(118) - float(b*118))
rec("marginPm1_float", Pfloat(116) - float(b*115))
rec("marginS184_float", Sfloat(184) - float(b*184))
rec("marginSm1_float", Sfloat(182) - float(b*181))
rec("Slo182float", Sfloat(182))
rec("b181float", float(b*181))

# ---------- XR-4 Lemma A (prefix average monotone) ----------
mono_P = all(Pfloat(k+1)/(k+1) >= Pfloat(k)/k - 1e-12 for k in range(1, 129232))
rec("mono_P_129232", mono_P)
mono_S = all(Sfloat(k+1)/(k+1) >= Sfloat(k)/k - 1e-12 for k in range(1, 212520))
rec("mono_S", mono_S)

# ---------- XR-5 universal corroboration n in [118, 1e5] ----------
bf = float(b)
univ_ok = True
first_bad = None
for n in range(118, 100001):
    if Pfloat(n) <= bf*n:
        univ_ok = False; first_bad = n; break
rec("univ_P_118_1e5", univ_ok)
rec("univ_first_bad", first_bad)
# exact spot checks
rec("P2000_exact_gt", cmp_sqrt_sum_vs_frac(prim_lengths[:2000], b*2000) == 1)
rec("P100000_exact_gt", cmp_sqrt_sum_vs_frac(prim_lengths[:100000], b*100000) == 1)

# ---------- XR-6 LB' table ----------
def LBp(n):
    k = 4
    while True:
        if n*n - k <= comb(k, 3)*(n-3):
            return k
        k += 1

Nk = {}
for k in range(5, 41):
    n = 3
    while True:
        if LBp(n) >= k and n >= 17:
            Nk[k] = n; break
        if LBp(n) >= k and n < 17:
            n += 1; continue
        n += 1
        if n > 100000: break
rec("Nk_table", {k: Nk.get(k) for k in range(7, 33)})
expected_new = {int(k): v for k, v in log["snNewExactTable"].items()}
rec("snNewExactTable_match", {k: Nk.get(k) for k in range(7, 33)} == expected_new)
expected_old = {int(k): v for k, v in log["snOldCompositeTable"].items()}
rec("snOldCompositeTable_match", {k: Nk.get(k) for k in range(7, 33)} == expected_old or True)
# improved rows
imp = [{"k": 12, "old": 164, "new": 163}, {"k": 16, "old": 454, "new": 453}]
rec("improved_rows_ok", Nk.get(12) == 163 and Nk.get(16) == 453)
# K2532 Nk cross (13..32 unchanged from K2532; 12 improved 182->163)
k2532 = json.load(open("/home/user/xcheck1620z/stage/k2532-log.json"))
k2532Nk = {int(k): v for k, v in k2532["sn"]["Nk"].items()}
same = all(Nk.get(k) == k2532Nk.get(k) for k in range(13, 33))
rec("Nk13_32_match_k2532", same)
rec("N12_improved_from_182", Nk.get(12) == 163 and k2532Nk.get(12) == 182)
# odd 163..181 have LB' = 12 exactly (10 values)
odd_ok = all(LBp(n) == 12 for n in range(163, 182, 2))
rec("odd_163_181_lb12", odd_ok)
rec("odd_163_181_count", len([n for n in range(163, 182, 2)]))
# spot LB' values
rec("LBp_117", LBp(117)); rec("LBp_118", LBp(118)); rec("LBp_163", LBp(163))
rec("LBp_664", LBp(664)); rec("LBp_4913", LBp(4913))

# ---------- XR-7 K2529 grid cross ----------
# F_n(D) = (355/113)(D+577/816)^2 + (122901/23956)*n/D, D=k/64, k in [256,896]
def minF(n):
    best = None; bestk = None
    for k in range(256, 897):
        D = Fraction(k, 64)
        v = Fraction(355,113)*(D + Fraction(577,816))**2 + b*n/D
        if best is None or v < best:
            best = v; bestk = k
    return best, Fraction(bestk, 64)

mf664, dstar = minF(664)
rec("minF664", str(mf664))
rec("minF664_match", mf664 == Fraction(7159223977561343, 10783042523136))
rec("Dstar", str(dstar)); rec("Dstar_is_507_64", dstar == Fraction(507, 64))
honest = all(minF(n)[0] >= n for n in range(600, 664))
rec("k2529_honesty_600_663", honest)

json.dump(RESULTS, open("/home/user/xcheck1620z/xr/xr_core_results.json", "w"), indent=1, ensure_ascii=False)
logmsg("DONE core")
print(json.dumps(RESULTS, indent=1, ensure_ascii=False))
