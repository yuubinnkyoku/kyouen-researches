#!/usr/bin/env python3
# XR for K2534 (circle-barbier-pcap-1625z): independent re-derivation from README math only.
# Exactness: prefix P[k] = sum isqrt(m<<128) = sum floor(sqrt(m)*2^64), so
#   P[k]/2^64 <= sum sqrt(m) < (P[k]+k)/2^64  -> interval width k*2^-64 (negligible vs margins ~1).
# gt() compares this interval against an exact Fraction, escalating scale only if needed.
import json, sys, time
from fractions import Fraction
from math import isqrt, gcd

t0 = time.time()
def logmsg(*a): print(f"[{time.time()-t0:7.1f}s]", *a, file=sys.stderr)
R = {}
def rec(k, v): R.setdefault(k, []).append(v); logmsg(k, "=", str(v)[:130])

B = Fraction(355, 113) * Fraction(577, 408)
rec("B_equals_204835_46104", B == Fraction(204835, 46104))
b_old = Fraction(122901, 23956)
rec("B_lt_b_old", B < b_old)

# prim box 235: contains ALL primitive vectors with m <= 235^2 = 55225;
# count(m<=55225) ~ 1.91*55225 ~ 105.5k > 1e5  -> prim[:100000] is the global 100k smallest.
# all box 60: contains ALL vectors with m <= 3600; count ~ 11.3k > 1700.
BM_P, BM_A = 235, 60
prim = sorted(a*a+c*c for a in range(-BM_P, BM_P+1) for c in range(-BM_P, BM_P+1)
              if (a, c) != (0, 0) and gcd(abs(a), abs(c)) == 1)
allv = sorted(a*a+c*c for a in range(-BM_A, BM_A+1) for c in range(-BM_A, BM_A+1) if (a, c) != (0, 0))
assert prim[99999] <= BM_P*BM_P, "box coverage for 1e5"
assert len(allv) > 1700
rec("prim_len", len(prim)); rec("all_len", len(allv))

P = [0]; S = [0]
for m in prim: P.append(P[-1] + isqrt(m << 128))
for m in allv: S.append(S[-1] + isqrt(m << 128))
def Pf(k): return P[k] / 2**64
def Sf(k): return S[k] / 2**64

def gt(pref, k, q, esc=3):
    """true iff sum sqrt(m) over first k > q (exact)."""
    s = 64
    for _ in range(esc):
        L = pref[k] if s == 64 else sum(isqrt(m << (2*s)) for m in (prim if pref is P else allv)[:k])
        U = L + k
        qn = q.numerator << s; qd = q.denominator
        if L * qd > qn: return True
        if U * qd <= qn: return False
        s *= 4
    raise RuntimeError(f"undecided gt k={k}")

# K2532 shells / K2534 prim_vecs cross-checks
rec("shell2820", sum(1 for x in allv if x <= 900) == 2820)
rec("shells299", len(set(x for x in allv if x <= 900)) == 299)
rec("prim3064", sum(1 for x in prim if x <= 1600) == 3064)

# thresholds (exact)
n0 = next(n for n in range(3, 200) if gt(P, n, B*(n-1)))
rec("n0_barbier_nm1", (n0, n0 == 89))
rec("P88_le_B87", not gt(P, 88, B*87))
n1 = next(n for n in range(3, 200) if gt(P, n, B*n))
rec("n1_barbier_bn", (n1, n1 == 91))
rec("margin_89_float", Pf(89) - float(B*88))
rec("margin_88_float", float(B*87) - Pf(88))

# transition table 85..93 vs published strings
pub = json.load(open("/home/user/xcheck1620z/k2534/log.json"))
tbl = pub.get("table_85_93") or pub.get("meta", {}).get("table_85_93")
for e in tbl:
    n = e["n"]
    rec("tbl_P", (n, f"{Pf(n):.9f}", e["P_lo"], f"{Pf(n):.9f}" == e["P_lo"] or abs(Pf(n)-float(e["P_lo"])) < 2e-9))
    bfl = (B*(n-1)) * 10**9
    bfloor = f"{bfl.numerator // bfl.denominator / 10**9:.9f}"
    rec("tbl_B", (n, bfloor, e["budget_B_n1"], bfloor == e["budget_B_n1"]))
    rec("tbl_pass", (n, gt(P, n, B*(n-1)), e["pass"], gt(P, n, B*(n-1)) == e["pass"]))
rec("table_85_93_all_match", all(v[-1] is True for v in (R["tbl_P"] + R["tbl_B"] + R["tbl_pass"])))

# full range [89,2000] + universal corroboration [89,1e5], exact
rec("range_89_2000_viol", sum(1 for n in range(89, 2001) if not gt(P, n, B*(n-1))))
rec("univ_89_1e5_viol", sum(1 for n in range(89, 100001) if not gt(P, n, B*(n-1))))
rec("tail_P2000_over_2000", Pf(2000)/2000)
rec("tail_gt_B", Pf(2000)/2000 > float(B))
rec("tail_gt_4.4429", Pf(2000)/2000 > 4.4429)
rec("P2000_exact", gt(P, 2000, B*1999))

# K_P table: max{k: P(k) <= B(n-1)}
def KP(n, budget, pref):
    k = 0
    while k+1 < len(pref) and not gt(pref, k+1, budget*(n-1)):
        k += 1
    return k
for n, want in [(90, 89), (100, 95), (116, 105), (136, 116), (181, 141), (664, 335)]:
    got = KP(n, B, P)
    rec(f"KP_{n}", (got, want, got == want))
rec("KP664_oldP", (KP(664, b_old, P), KP(664, b_old, P) == 369))
rec("K664_oldS", (KP(664, b_old, S), KP(664, b_old, S) == 433))
rec("K4913_oldS", (KP(4913, b_old, S), KP(4913, b_old, S) == 1648))

# S x Barbier threshold 135
n0s = next(n for n in range(3, 300) if gt(S, n, B*(n-1)))
rec("S_barbier_thresh", (n0s, n0s == 135))
rec("S134_le_B133", not gt(S, 134, B*133))

# K2533 cross (b_old x P): 116 / 118 / margins
rec("k2533_n0_116", next(n for n in range(3, 200) if gt(P, n, b_old*(n-1))) == 116)
rec("k2533_n1_118", next(n for n in range(3, 200) if gt(P, n, b_old*n)) == 118)
rec("k2533_margin116", Pf(116) - float(b_old*115))
rec("k2533_honesty115", float(b_old*114) - Pf(115))
# K2532 cross (b_old x S): 182 / 184 / S(182)
rec("k2532_n0_182", next(n for n in range(3, 300) if gt(S, n, b_old*(n-1))) == 182)
rec("k2532_n1_184", next(n for n in range(3, 300) if gt(S, n, b_old*n)) == 184)
rec("S182", Sf(182))

json.dump(R, open("/home/user/xcheck1620z/xr/xr_barbier_results.json", "w"), indent=1)
print(json.dumps(R, indent=1))
