#!/usr/bin/env python3
# bonferroni_check.py — machine verification of the Bonferroni theorem for
# the ALL-FULL level Sigma = 24 (q=7, 4 x m).  Reads one JSON line per m
# from orders_allfull.js on stdin and checks, in EXACT arithmetic
# (fractions.Fraction for all rational comparisons):
#
#  [1] data checks, per m in the input:
#        N == N_TABLE[m] (published IE counts),
#        S[1] == (m-3) * V1cf(m)  with  V1cf(m) = C(m-2,4)^4
#                                        + 8*C(m-2,4)^3*C(m-2,5),
#        dropped_orders == 0.
#  [2] closed-form identity, m = 7..25 (exact Fraction identity, so the
#      formula also covers the uncomputed cells m = 20..25; the catalog
#      characterization the theorem needs is machine-verified for
#      m = 7..25 by catalog_check.py/.js):
#        S_1 / T == (m-3) * (a^4 + 8*a^3*b),
#        a = 30/(m(m-1)),  b = 6(m-6)/(m(m-1)),  T = C(m,6)^4.
#      (This is the exact normalization C(m-2,4)/C(m,6) = 30/(m(m-1)),
#       C(m-2,5)/C(m,6) = 6(m-6)/(m(m-1)).)
#  [3] first-order Bonferroni, per m in the input:  T - S_1 <= N <= T.
#  [4] second-order upper bound, per m:            N <= T - S_1 + S_2.
#  [5] third-order lower bound, per m:   T - S_1 + S_2 - S_3 <= N.
#  [5b] proved S_2 upper bound, per m:
#        S_2 <= C(m-3,2) * 2517 * (6/m)^12 * T
#      (proof in README: a pair of catalog circles shares <= 2 points, so a
#       tuple violating both covers >= 12 of the >= 14 union points; union
#       bound over the covered subsets W, |W| >= 12, of P(S covers W) with
#       per-row coverage C(m-w,6-w)/C(m,6) <= (6/m)^w and
#       sum_{w>=12} C(16,w) = 2517.)
#  [6] adjacent-ratio table (informational): N(m+1)/N(m) versus the
#      limit ratio ((m+1)/(m-5))^4 and the first-order prediction
#      (1-s1(m+1))/(1-s1(m)) with s1(m) = (m-3)(a^4+8a^3*b).
#
# Prints one PASS/FAIL line per check, then OVERALL PASS/FAIL.
#   python3 bonferroni_check.py < orders_all.jsonl
import sys, json
from fractions import Fraction
from math import comb

N_TABLE = {
    7: 1, 8: 42055, 9: 13168790, 10: 931544571, 11: 29504907548,
    12: 557013901121, 13: 7293503915070, 14: 72503724824297,
    15: 580273785151647, 16: 3893976591084570,
    17: 22565741816094424, 18: 115467136113758835,
    19: 530787099713037432,
    20: 2222301771651513197,
}

def V1cf(m):
    return comb(m - 2, 4) ** 4 + 8 * comb(m - 2, 4) ** 3 * comb(m - 2, 5)

def s1_exact(m):
    # exact Fraction S_1/T with S_1 = (m-3)*V1cf(m), T = C(m,6)^4
    a = Fraction(30, m * (m - 1))
    b = Fraction(6 * (m - 6), m * (m - 1))
    return (m - 3) * (a ** 4 + 8 * a ** 3 * b)

def main():
    data = {}
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        d = json.loads(line)
        data[d["m"]] = d
    ok_all = True
    n_pass = 0

    def check(cond, label):
        nonlocal ok_all, n_pass
        if cond:
            n_pass += 1
            print(f"PASS {label}")
        else:
            ok_all = False
            print(f"FAIL {label}")

    ms = sorted(data.keys())
    check(ms == sorted(N_TABLE.keys()),
          f"[0] input covers N_TABLE range (got {ms})")

    for m in ms:
        d = data[m]
        N = int(d["N"]); S = [int(x) for x in d["S"]]
        T = int(d["total_tuples"])
        check(N == N_TABLE[m], f"[1] m={m} N == N_TABLE ({N})")
        check(S[1] == (m - 3) * V1cf(m),
              f"[1] m={m} S1 == (m-3)*V1cf ({S[1]})")
        check(d["dropped_orders"] == 0, f"[1] m={m} dropped_orders == 0")

    for m in range(7, 26):
        lhs = Fraction((m - 3) * V1cf(m), comb(m, 6) ** 4)
        check(lhs == s1_exact(m), f"[2] m={m} S1/T == (m-3)(a^4+8a^3b)")

    for m in ms:
        d = data[m]
        N = int(d["N"]); S = [int(x) for x in d["S"]]
        T = int(d["total_tuples"])
        check(T - S[1] <= N <= T, f"[3] m={m} T-S1 <= N <= T")
        check(N <= T - S[1] + S[2], f"[4] m={m} N <= T-S1+S2")
        check(T - S[1] + S[2] - S[3] <= N, f"[5] m={m} T-S1+S2-S3 <= N")
        s2_bound = comb(m - 3, 2) * 2517 * Fraction(6, m) ** 12 * T
        check(S[2] <= s2_bound,
              f"[5b] m={m} S2 <= C(m-3,2)*2517*(6/m)^12*T")

    print("[6] adjacent ratios: m  N(m+1)/N(m)  ((m+1)/(m-5))^4  "
          "first-order pred  rel.dev")
    for m in ms[:-1]:
        d, e = data[m], data[m + 1]
        obs = Fraction(int(e["N"]), int(d["N"]))
        lim = Fraction((m + 1) ** 4, (m - 5) ** 4)
        pred = (1 - s1_exact(m + 1)) / (1 - s1_exact(m))
        dev = abs(Fraction(obs) / lim - 1)
        print(f"    m={m}: {float(obs):.6f}  {float(lim):.6f}  "
              f"{float(pred):.6f}  {float(dev):.2e}")
    print(f"TOTAL {n_pass} PASS")
    print("OVERALL PASS" if ok_all else "OVERALL FAIL")
    sys.exit(0 if ok_all else 1)

main()
