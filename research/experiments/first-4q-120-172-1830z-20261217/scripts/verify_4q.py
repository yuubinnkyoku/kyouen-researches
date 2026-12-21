#!/usr/bin/env python3
"""Independent verification of first(Q) for 4|Q band targets (fast lane 1830z).

Vantage: pure Python, no code shared with the JS enumerator/scanner.
For each target Q with winner circle g (|g|^2 = M, minSpan5 from the chunked
enumeration) and the scan's minM:
  V1  denominator exactness: gcd(gx mod Q, gy mod Q, Q) == 1
  V2  on-circle check (Fraction arithmetic): every point of the winning
      5-subset satisfies |z - g/Q|^2 == |g|^2/Q^2 exactly
  V3  class analysis: reps of M grouped mod Q; the class with w0 = g mod Q
      must have ncut5 == first(Q) (brute-force combinations over the FULL
      unbounded class); every other primitive class of M with >=5 points
      must have ncut5 >= first(Q) (completeness probe)
  V5  span recomputation: minSpan5 of the winning subset recomputed
  V6  minM loophole determination: ncut5min over primitive classes of the
      scan's minM (>=5 points); loophole iff ncut5min(minM) > first(Q);
      when the winner M == minM the winner class must attain the min
  V7  witness M audit: M odd and all odd prime factors of M are 1 mod 4
      (FIRSTHIT family, K2560); denominator 4|Q witness-odd observation
Usage: verify_4q.py results.json
"""
import json
import sys
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt


def reps(M):
    r = isqrt(M)
    out = []
    for x in range(-r, r + 1):
        y2 = M - x * x
        if y2 < 0:
            continue
        y = isqrt(y2)
        if y * y == y2:
            out.append((x, y))
            if y != 0:
                out.append((x, -y))
    return sorted(set(out))


def ncut5_of(pts):
    best = None
    for T in combinations(range(len(pts)), 5):
        tx = [pts[i][0] for i in T]
        ty = [pts[i][1] for i in T]
        sp = max(max(tx) - min(tx), max(ty) - min(ty))
        if best is None or sp < best:
            best = sp
    return None if best is None else best + 1


def class_table(M, Q):
    groups = {}
    for z in reps(M):
        groups.setdefault((z[0] % Q, z[1] % Q), []).append(z)
    return groups


def class_ncut5(gz, Q):
    r = gz[0]
    w0 = ((-r[0]) % Q, (-r[1]) % Q)
    pts = [((z[0] + w0[0]) // Q, (z[1] + w0[1]) // Q) for z in gz[1]]
    return ncut5_of(pts)


def prim_classes_min_ncut5(M, Q):
    """min ncut5 over primitive classes of M with >=5 reps (None if none)."""
    groups = class_table(M, Q)
    best = None
    ncls = 0
    for r, gz in groups.items():
        if len(gz) < 5:
            continue
        if gcd(gcd(r[0], r[1]), Q) != 1:
            continue
        ncls += 1
        n5 = class_ncut5((r, gz), Q)
        if n5 is not None and (best is None or n5 < best):
            best = n5
    return best, ncls


def factor_odd_1mod4(M):
    """Return (isOdd, allPrimeFactors1mod4, factors dict)."""
    factors = {}
    m = M
    d = 2
    if m % d == 0:
        factors[2] = 1
        m //= 2
    d = 3
    while d * d <= m:
        while m % d == 0:
            factors[d] = factors.get(d, 0) + 1
            m //= d
        d += 2
    if m > 1:
        factors[m] = factors.get(m, 0) + 1
    is_odd = 2 not in factors
    all1mod4 = all(p % 4 == 1 for p in factors)
    return is_odd, all1mod4, factors


def main():
    results_path = sys.argv[1]
    # results.json: [{Q, s, minSpan5, first, g:[gx,gy], M, subset, minM}]
    results = json.load(open(results_path))

    all_ok = True
    out = {"targets": [], "allPass": None}
    for rec in results:
        Q = rec["Q"]
        g = tuple(rec["g"])
        M = rec["M"]
        first = rec["first"]
        ms5 = rec["minSpan5"]
        subset = [tuple(p) for p in rec["subset"]]
        minM = rec["minM"]
        checks = {}

        # V1 denominator exact
        checks["v1_denomExact"] = gcd(gcd(g[0] % Q, g[1] % Q), Q) == 1

        # V2 on-circle (Fraction)
        cx, cy = Fraction(g[0], Q), Fraction(g[1], Q)
        R2 = Fraction(g[0] * g[0] + g[1] * g[1], Q * Q)
        ok2 = True
        for (x, y) in subset:
            dx, dy = x - cx, y - cy
            if dx * dx + dy * dy != R2:
                ok2 = False
                break
        checks["v2_onCircleFraction"] = ok2

        # V5 span of winning subset
        tx = [p[0] for p in subset]
        ty = [p[1] for p in subset]
        checks["v5_subsetSpan"] = max(max(tx) - min(tx), max(ty) - min(ty))
        checks["v5_spanMatches"] = checks["v5_subsetSpan"] == ms5
        checks["v5_firstIsSpanPlus1"] = first == ms5 + 1

        # V3 class analysis (winner M)
        groups = class_table(M, Q)
        w0 = (g[0] % Q, g[1] % Q)
        r_cls = ((-w0[0]) % Q, (-w0[1]) % Q)
        win_class = groups.get(r_cls, [])
        checks["v3_winClassSize"] = len(win_class)
        checks["v3_winClassNcut5"] = class_ncut5((r_cls, win_class), Q) if len(win_class) >= 5 else None
        checks["v3_winClassEqFirst"] = checks["v3_winClassNcut5"] == first
        others_min = None
        n_other_ge5 = 0
        for r, gz in groups.items():
            if r == r_cls or len(gz) < 5:
                continue
            if gcd(gcd(r[0], r[1]), Q) != 1:
                continue
            n_other_ge5 += 1
            n5 = class_ncut5((r, gz), Q)
            if n5 is not None and (others_min is None or n5 < others_min):
                others_min = n5
        checks["v3_otherPrimClassesGE5"] = n_other_ge5
        checks["v3_otherMinNcut5"] = others_min
        checks["v3_othersGeFirst"] = others_min is None or others_min >= first

        # V6 minM loophole determination
        m5min, ncls_minM = prim_classes_min_ncut5(minM, Q)
        checks["v6_minM"] = minM
        checks["v6_minMprimClassesGE5"] = ncls_minM
        checks["v6_ncut5minAtMinM"] = m5min
        checks["v6_loophole"] = (m5min is not None and m5min > first)
        checks["v6_consistent"] = m5min is not None and m5min >= first
        if M == minM:
            checks["v6_winnerIsMinM"] = True
            checks["v6_winnerAttainsMinMmin"] = (m5min == first)

        # V7 witness M audit
        is_odd, all1mod4, factors = factor_odd_1mod4(M)
        checks["v7_witnessMOdd"] = is_odd
        checks["v7_witnessAllPrime1mod4"] = all1mod4
        checks["v7_factors"] = "*".join(f"{p}^{e}" for p, e in sorted(factors.items()))

        pass_keys = [
            "v1_denomExact", "v2_onCircleFraction", "v5_spanMatches",
            "v5_firstIsSpanPlus1", "v3_winClassEqFirst", "v3_othersGeFirst",
            "v6_consistent", "v7_witnessMOdd", "v7_witnessAllPrime1mod4",
        ]
        if "v6_winnerIsMinM" in checks:
            pass_keys.append("v6_winnerAttainsMinMmin")
        ok = all(checks[k] for k in pass_keys if k in checks)
        checks["pass"] = ok
        all_ok = all_ok and ok
        out["targets"].append({"Q": Q, "first": first, "checks": checks})
        print(f"Q={Q} first={first} pass={ok} "
              f"winClassNcut5={checks['v3_winClassNcut5']} "
              f"othersMin={checks['v3_otherMinNcut5']} "
              f"minM={minM} ncut5minAtMinM={m5min} "
              f"loophole={checks['v6_loophole']} "
              f"factors={checks['v7_factors']}")

    out["allPass"] = all_ok
    print("ALL PASS:", all_ok)
    with open("outputs/verify-4q.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")


if __name__ == "__main__":
    main()
