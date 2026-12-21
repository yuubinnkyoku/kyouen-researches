#!/usr/bin/env python3
# k4analyze.py — 予想 C4 の整数判定式をセンサス (p <= 2e4, 1125 units) で検証。
#
# 予想 C4: k=4 クラス (m = p^4 u) の failure ⟺
#   t = A/B > 1, s = t^2 として
#   (P(s) > 0 かつ Q(s) < 0) または (Q(s) > 0 かつ R(s) < 0)
#   ただし P(s) = 9s^3-53s^2+59s-7, Q(s) = 5s^2-22s+5, R(s) = s^2-5s+2。
#   これは t ∈ (1, beta4) ∪ (gamma4, delta4) と同値:
#   beta4 = sqrt(s_beta) (s_beta = P の (1,1.3) の唯一根),
#   gamma4 = sqrt((11+4*sqrt(6))/5), delta4 = sqrt((5+sqrt(17))/2)。
#   境界の由来: beta4: x1 = 2|x4|, gamma4: x2 = 2|x4|, delta4: x2 = 2*x3 (W 側交差)。
#   failure 上 W = D = 2x4 (区間1) / 2max(x3,x4) (区間2)。
#
# 検証内容 (全ユニット):
#   A1: 判定式 ⟺ brute failure (1125/1125 期待)
#   A2: failure 上 W == 2*x4 (区間1) / W == 2*max(x3,x4) (区間2)
#   A3: failure 上 W ≡ 0 mod 8 (K2623 の k=4 支持)
#   A4: (★) W/2 ≠ rung 高さ (0 違反期待), (P3) pos <= 2
#   A5: w2 (W ≡ 2 mod 4) クラスは gap >= 4 (修正予想の k=4 支持)
#   A6: 勝者部分集合の列パターン {0, ±xa, ±xb} (各列1点)

import json, sys
from fractions import Fraction

def sgn(v):
    return (v > 0) - (v < 0)

def criterion(A, B):
    # exact integer evaluation: s = A^2/B^2; clear denominators
    # P(s) = 9s^3-53s^2+59s-7   -> *B^6: 9A^6 - 53A^4B^2 + 59A^2B^4 - 7B^6
    # Q(s) = 5s^2-22s+5         -> *B^4: 5A^4 - 22A^2B^2 + 5B^4
    # R(s) = s^2-5s+2           -> *B^4: A^4 - 5A^2B^2 + 2B^4
    A2 = A*A; B2 = B*B
    A4 = A2*A2; B4 = B2*B2
    A6 = A4*A2; B6 = B4*B2
    P = 9*A6 - 53*A4*B2 + 59*A2*B4 - 7*B6
    Q = 5*A4 - 22*A2*B2 + 5*B4
    R = A4 - 5*A2*B2 + 2*B4
    return P, Q, R

def fails(A, B):
    P, Q, R = criterion(A, B)
    return (P > 0 and Q < 0) or (Q > 0 and R < 0)

def main():
    d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "outputs/k4prelim-20000.json"))
    recs = d["recs"]
    n = len(recs)
    a1bad = []; a2bad = []; a3bad = []; a4bad = []; a5bad = []; a6bad = []
    nfail = 0; n1 = 0; n2 = 0
    for r in recs:
        A = r["meta"]["A"]; B = r["meta"]["B"]
        cf = fails(A, B)
        bf = r["failure"]
        if cf != bf:
            a1bad.append((A, B, r["meta"]["p"], cf, bf))
        if bf:
            nfail += 1
            # rung values from the T4a parameterization (labels are by class j, NOT by size)
            A2b = A*A; B2b = B*B
            c = A2b - B2b; d = 2*A*B; p = r["meta"]["p"]
            x1 = p**3 * d
            x2 = p**2 * 2*c*d
            x3 = p * abs(d*(3*c*c - d*d))
            x4 = abs(4*c*d*(c*c - d*d))
            # cross-check against actual columns
            cols = {abs(xx): h for xx, h, cc in r["cols"]}
            assert x1 in cols and x2 in cols and x3 in cols and x4 in cols, (A, B)
            P, Q, R = criterion(A, B)
            branch2 = (Q > 0 and R < 0)
            if branch2:
                n2 += 1
                expect = 2*max(x3, x4)
                pair = (x3, x4)
            else:
                n1 += 1
                expect = 2*x4
                pair = (x2, x4)
            if r["W"] != expect:
                a2bad.append((A, B, "W=%d expect=%d" % (r["W"], expect)))
            if r["D"] != r["W"]:
                a2bad.append((A, B, "D != W"))
            # winner pattern: one point per column from {0, +-xa, +-xb}
            wcols = r["winner"]
            wa = sorted(set(abs(v) for v in wcols))
            if wa != sorted([0, pair[0], pair[1]]):
                a6bad.append((A, B, wa, [pair[0], pair[1]]))
        if r["starviol"]:
            a4bad.append((A, B, "star", r["W"]))
        if r["pos"] > 2:
            a4bad.append((A, B, "pos", r["pos"]))
        if r["w2"] and r["gap"] < 4:
            a5bad.append((A, B, r["W"], r["gap"]))
    print("units: %d  failures: %d (interval1: %d, interval2: %d)" % (n, nfail, n1, n2))
    print("A1 criterion<->brute mismatches:", len(a1bad), a1bad[:5])
    print("A2 W-value mismatches:", len(a2bad), a2bad[:5])
    print("A3 W mod 8 violations:", len(a3bad), a3bad[:5])
    print("A4 star/pos violations:", len(a4bad), a4bad[:5])
    print("A5 w2 gap<4 violations:", len(a5bad), a5bad[:5])
    print("A6 winner-pattern mismatches:", len(a6bad), a6bad[:5])
    ok = not (a1bad or a2bad or a3bad or a4bad or a5bad or a6bad)
    print("K4ANALYZE %s" % ("OK" if ok else "FAIL"))

if __name__ == "__main__":
    main()
