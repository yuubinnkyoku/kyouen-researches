#!/usr/bin/env python3
"""checks_q7.py — arithmetic verification stack for the q=7 4xm all-full
transfer-matrix counts.

Layers:
 [0] published-value calibration: DP values m=7..19 vs the published
     N(m,24) table (K1701 m=7..16 + addendum m=17 + K1711(bonferroni) m=18,19).
 [1] independent-implementation calibration: DP values m=7..12 vs the
     exact-int sparse-dict Python DP (dp_check_q7.py, no CRT), and m=7,8 vs
     raw-geometry brute force (wall_q7_dp.js brute).
 [2] T and S_1 recomputed from first principles (math.comb) and cross-checked
     against the K1711(bonferroni) README tables (T, T-S_1 for m=20..25,
     two-sided window for m=19, V_1 for m=7..9).
 [3] exact identity S_1/T == (m-3)(a^4 + 8 a^3 b), a=30/(m(m-1)),
     b=6(m-6)/(m(m-1)) (Fraction, m=7..30).
 [4] Bonferroni sandwich: T-S_1 <= N <= T-S_1+S2bound for m=20..30, with the
     proved S_2 upper bound C(m-3,2)*2517*(6/m)^12*T (exact Fraction floor).
 [5] adjacent-ratio test vs the K1711(bonferroni) first-order theory
     N(m+1)/N(m) = ((m+1)/(m-5))^4 * (1 + s1(m) - s1(m+1) + O(m^-10)):
     report observed vs predicted deviations for m=19..29.
 [6] second-order structure: gap(m) := N - (T-S_1) = S_2 - S_3 + ... must
     track the proved S_2 upper bound's growth. Check gap(m)/gap(m-1) <
     s2bound(m)/s2bound(m-1) (S_2-dominance) and report the observed ratio
     against the exact bound ratio and the pure m^14 scaling, m=20..30
     (m=19 gap uses the published orders S_2).

Usage: python3 checks_q7.py <dp.jsonl calibration> <dp.jsonl new>  (or defaults)
"""
import json
import sys
from fractions import Fraction
from math import comb, floor

PUBLISHED = {  # N(m,24), sources in README
    7: 1, 8: 42055, 9: 13168790, 10: 931544571, 11: 29504907548,
    12: 557013901121, 13: 7293503915070, 14: 72503724824297,
    15: 580273785151647, 16: 3893976591084570, 17: 22565741816094424,
    18: 115467136113758835, 19: 530787099713037432,
}
README_T = {20: 2257018264373760000, 21: 8670561364418236416,
            22: 30992599837999853361, 23: 103842149055515582481,
            24: 328192471089036902656, 25: 983726214648100000000}
README_T_MINUS_S1 = {20: 2222140351800672000, 21: 8568995542521417216,
                     22: 30714109351961157486, 23: 103118487130771029981,
                     24: 326400657274245931531, 25: 979478976716356828250}
README_M19 = {"T_minus_S1": 530718688212971776, "upper": 530787340866921276}
README_V1 = {7: 1625, 8: 212625, 9: 8703625}
PUBLISHED_S2_19 = 68652653949500  # orders S_2 at m=19 (K1711 bonferroni)

PY_DP = {7: 1, 8: 42055, 9: 13168790, 10: 931544571, 11: 29504907548,
         12: 557013901121}  # dp_check_q7.py exact-int sparse dict
BRUTE = {7: 1, 8: 42055}     # wall_q7_dp.js brute (raw geometry catalog)


def T(m):
    return comb(m, 6) ** 4


def V1(m):
    return comb(m - 2, 4) ** 4 + 8 * comb(m - 2, 4) ** 3 * comb(m - 2, 5)


def S1(m):
    return (m - 3) * V1(m)


def s1(m):
    a = Fraction(30, m * (m - 1))
    b = Fraction(6 * (m - 6), m * (m - 1))
    return (m - 3) * (a ** 4 + 8 * a ** 3 * b)


def s2_bound(m):
    # proved: S_2 <= C(m-3,2) * 2517 * (6/m)^12 * T   (K1711 bonferroni)
    return floor(Fraction(comb(m - 3, 2) * 2517 * 6 ** 12, m ** 12) * T(m))


def load(path):
    out = {}
    with open(path) as f:
        for line in f:
            if line.strip():
                r = json.loads(line)
                out[r["m"]] = int(r["n_m24"])
    return out


def main():
    cal = load(sys.argv[1]) if len(sys.argv) > 1 else load("output/dp_calibration_7_19.jsonl")
    new = load(sys.argv[2]) if len(sys.argv) > 2 else load("output/dp_new_20_30.jsonl")
    results = []
    fails = 0

    def check(name, cond, detail=""):
        nonlocal fails
        results.append((name, bool(cond), detail))
        if not cond:
            fails += 1

    # [0] published calibration
    for m in range(7, 20):
        check(f"[0] published m={m}", cal.get(m) == PUBLISHED[m],
              f"dp={cal.get(m)} pub={PUBLISHED[m]}")
    # [1] independent implementations
    for m, v in PY_DP.items():
        check(f"[1] python-dp m={m}", cal.get(m) == v, f"dp={cal.get(m)} py={v}")
    for m, v in BRUTE.items():
        check(f"[1] brute m={m}", cal.get(m) == v, f"dp={cal.get(m)} brute={v}")
    # [2] T / S_1 first principles vs README
    for m in range(20, 26):
        check(f"[2] README T m={m}", T(m) == README_T[m], f"{T(m)} vs {README_T[m]}")
        check(f"[2] README T-S1 m={m}", T(m) - S1(m) == README_T_MINUS_S1[m],
              f"{T(m)-S1(m)} vs {README_T_MINUS_S1[m]}")
    check("[2] README m=19 T-S1", T(19) - S1(19) == README_M19["T_minus_S1"])
    check("[2] README m=19 upper", T(19) - S1(19) + s2_bound(19) >= README_M19["upper"]
          and T(19) - S1(19) + PUBLISHED_S2_19 == README_M19["upper"])
    for m in (7, 8, 9):
        check(f"[2] README V1 m={m}", V1(m) == README_V1[m], f"{V1(m)}")
    # [3] exact identity
    for m in range(7, 31):
        check(f"[3] s1 identity m={m}", s1(m) == Fraction(S1(m), T(m)))
    # [4] sandwich for new cells
    for m in range(20, 31):
        lo = T(m) - S1(m)
        hi = lo + s2_bound(m)
        n = new[m]
        check(f"[4] sandwich m={m}", lo <= n <= hi,
              f"lo={lo} n={n} hi={hi} rel_width={float(Fraction(hi-lo, n)):.3e}")
    # [5] adjacent ratios
    ratio_rows = []
    for m in range(19, 30):
        nm, nm1 = (new.get(m) or cal.get(m)), new[m + 1]
        obs = Fraction(nm1, nm)
        lim = Fraction((m + 1) ** 4, (m - 5) ** 4)
        pred = lim * (1 + s1(m) - s1(m + 1))
        dev_obs = obs / lim - 1
        dev_pred = s1(m) - s1(m + 1)
        ratio_rows.append((m, float(obs), float(lim), float(dev_obs), float(dev_pred),
                           float(dev_obs) / float(dev_pred) if dev_pred else None))
    # [6] second-order structure: gap tracks the proved S_2 bound
    decay_rows = []
    prev_gap = PUBLISHED_S2_19
    for m in range(20, 31):
        gap = new[m] - (T(m) - S1(m))
        ratio = Fraction(gap, prev_gap)
        bound_ratio = Fraction(s2_bound(m), s2_bound(m - 1))
        m14 = Fraction(m ** 14, (m - 1) ** 14)
        check(f"[6] gap<bndratio m={m}", ratio < bound_ratio,
              f"ratio={float(ratio):.4f} bound={float(bound_ratio):.4f}")
        decay_rows.append((m, gap, float(ratio), float(bound_ratio), float(m14),
                           float(ratio / bound_ratio)))
        prev_gap = gap

    print("=== checks ===")
    for name, ok, detail in results:
        print(("PASS " if ok else "FAIL ") + name + ("  " + detail if (detail and not ok) else ""))
    print(f"total={len(results)} failures={fails}")
    print("\n=== [5] adjacent ratios (obs vs first-order theory) ===")
    print("m->m+1  observed      limit((m+1)/(m-5))^4  dev_obs     dev_pred(s1 diff)  obs/pred")
    for m, o, l, do, dp_, r in ratio_rows:
        print(f"{m}->{m+1}  {o:.6f}  {l:.6f}  {do:.3e}  {dp_:.3e}  {r if r else 0:.4f}")
    print("\n=== [6] gap = S_2 - S_3 + ... vs proved S_2 bound growth ===")
    print("m   gap=N-(T-S1)            ratio      bnd_ratio   m^14       ratio/bnd")
    for m, gap, r, br, m14, rb in decay_rows:
        print(f"{m}  {gap:<26} {r:.4f}  {br:.4f}  {m14:.4f}  {rb:.4f}")
    print("\n=== deficiency table (new cells) ===")
    print("m   T=C(m,6)^4                    N(m,24)                        (T-N)/S1   S1/T")
    for m in range(20, 31):
        t, n = T(m), new[m]
        print(f"{m}  {t:<30} {n:<30} {float(Fraction(t-n, S1(m))):.4f}  {float(s1(m)):.3e}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
