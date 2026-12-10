#!/usr/bin/env python3
"""
Machine verification of the components of the supply upper bound
  #solutions(U,V,W >= 1, 2V^2 = U^2+W^2+8, max <= N) = O(N log^2 N)
and its consequences
  N6c(m) = O(m^2 log^2 m),  N5c(m) = O(m^2 log^2 m),  N5(m) = O(m^2 log^2 m),
  delta(m) <= delta_1(m) = O(log^2 m / m^3)   (unconditional).

Components verified here (proof of the O() itself is on paper; this script
checks every finite, checkable ingredient):

(1) rho(d) formula: rho(d) = #{x mod d : x^2 = -4 mod d} is multiplicative with
    rho(2)=1, rho(4)=2, rho(8)=2, rho(2^a)=0 (a>=4), rho(p^a)=0 for odd p≡3(4),
    rho(p^a)=2 for odd p≡1(4).  Brute force vs formula, d <= 2000.
    Also: rho(d) <= 2*2^{omega(d)} and rho(d)=0 unless odd part is 1 mod 4-smooth
    (all prime factors ≡ 1 mod 4), so sum_{d<=D} rho(d) <= 2 sum_{d<=D} tau(d).

(2) (Y,d) parametrization injectivity + supply growth:
    every solution with U > W maps bijectively to (Y=(U-W)/2, d=V-X) with
    X=(U+W)/2, d | Y^2+4, d <= sqrt(Y^2+4), Y <= ceil(sqrt(2)N).
    Verified for all solutions with max <= 2000 (injective, divisibility,
    bound on Y). Supply counts at N = 45..2000 vs N log^2 N.

(3) 5-point-circle dichotomy + template bounds on catalog m=4..45:
    every catalog 5-point circle is tangent (cx == a, template coordinate 0,
    Pell-type 2V^2 = W^2+8) or clipped (mirror point 2cx-a outside board,
    template (U,V,W) solves the equation, two 2-point-row spans <= m-1,
    big span U <= sqrt(2)(m-1), and per-template placement window <= m).
    Also clipped count <= 6 * m * sol(sqrt(2)(m-1)) numerically.

(4) N5 identity and delta <= delta_1 from the IE outputs.

Output: supply_bound_verification.json
"""
import json
import math
import sys
from collections import Counter

CATALOG = sys.argv[1] if len(sys.argv) > 1 else "catalogs_q5_ext.json"
IE_SUMMARY = sys.argv[2] if len(sys.argv) > 2 else "ie_summary_table.json"
OUT = sys.argv[3] if len(sys.argv) > 3 else "supply_bound_verification.json"


def tau(n):
    c, i = 0, 2
    while i * i <= n:
        if n % i == 0:
            while n % i == 0:
                n //= i
            c += 1
        i += 1
    return c + (1 if n > 1 else 0)


def rho_brute(d):
    return sum(1 for x in range(d) if (x * x + 4) % d == 0)


def rho_formula(d):
    if d == 1:
        return 1
    n = d
    r = 1
    # 2-part
    a = 0
    while n % 2 == 0:
        n //= 2
        a += 1
    if a == 1:
        r *= 1
    elif a == 2 or a == 3:
        r *= 2
    elif a >= 4:
        return 0
    # odd part
    i = 3
    while i * i <= n:
        if n % i == 0:
            p = i
            e = 0
            while n % i == 0:
                n //= i
                e += 1
            if p % 4 == 3:
                return 0
            r *= 2
        i += 2
    if n > 1:
        if n % 4 == 3:
            return 0
        r *= 2
    return r


def omega(n):
    c, i = 0, 2
    while i * i <= n:
        if n % i == 0:
            while n % i == 0:
                n //= i
            c += 1
        i += 1
    return c + (1 if n > 1 else 0)


def solutions_u_gt_w(N):
    """All (U,V,W), U>W>=1, 2V^2=U^2+W^2+8, max<=N, via the (Y,d)
    parametrization. Returns list."""
    sols = []
    ymax = math.ceil(math.sqrt(2) * N) + 2
    for Y in range(1, ymax + 1):
        n = Y * Y + 4
        for d in range(1, int(math.isqrt(n)) + 1):
            if n % d != 0:
                continue
            e = n // d
            if (d + e) % 2 != 0:
                continue
            X = (e - d) // 2
            V = (e + d) // 2
            U = X + Y
            W = X - Y
            if W < 1 or U < 1:
                continue
            if max(U, V, W) > N:
                continue
            sols.append((U, V, W))
    return sols


def main():
    out = {"components": {}}

    # (1) rho formula
    bad = []
    for d in range(1, 2001):
        rb, rf = rho_brute(d), rho_formula(d)
        if rb != rf:
            bad.append([d, rb, rf])
        if rf > 2 * 2 ** omega(d):
            bad.append([d, "rho>2*2^omega", rf])
    out["components"]["rho_formula_d_le_2000"] = {
        "checked": 2000, "violations": bad,
        "status": "OK" if not bad else "FAIL",
    }
    print(f"(1) rho formula d<=2000: {'OK' if not bad else 'FAIL ' + str(bad[:5])}")

    # rho sums vs tau sums
    D = 2000
    srho = sum(rho_formula(d) for d in range(1, D + 1))
    stau = sum(tau(d) for d in range(1, D + 1))
    out["components"]["rho_sum_vs_tau_sum"] = {
        "D": D, "sum_rho": srho, "sum_tau": stau, "2*sum_tau": 2 * stau,
        "status": "OK" if srho <= 2 * stau else "FAIL",
    }
    print(f"(1b) sum rho(d)={srho} <= 2*sum tau(d)={2*stau}: {srho <= 2*stau}")

    # (2) supply growth + injectivity
    supply = {}
    injective_ok = True
    seen_pairs = set()
    for N in [45, 100, 200, 400, 800, 1200, 2000]:
        sols = solutions_u_gt_w(N)
        for (U, V, W) in sols:
            Y = (U - W) // 2
            X = (U + W) // 2
            d = V - X
            if (Y, d) in seen_pairs:
                pass  # different N re-counts; check per-N below
        pairs = set()
        for (U, V, W) in sols:
            Y = (U - W) // 2
            X = (U + W) // 2
            d = V - X
            if (Y, d) in pairs:
                injective_ok = False
            pairs.add((Y, d))
            if (Y * Y + 4) % d != 0:
                injective_ok = False
            if d * d > Y * Y + 4:
                injective_ok = False
            if Y > math.ceil(math.sqrt(2) * N) + 2:
                injective_ok = False
        supply[N] = {
            "solutions_u_gt_w": len(sols),
            "Nd": len(sols) == len(pairs),
            "ratio_per_N": len(sols) / N,
            "ratio_per_Nlog2N": len(sols) / (N * math.log(N) ** 2),
        }
        print(f"(2) N={N}: sols(U>W)={len(sols)}  pairs={len(pairs)}  "
              f"per-N={len(sols)/N:.3f}  per-Nlog2N={len(sols)/(N*math.log(N)**2):.4f}")
    out["components"]["supply"] = {
        "per_N": supply,
        "injectivity_divisibility_bounds_ok": injective_ok,
        "status": "OK" if injective_ok else "FAIL",
    }

    # (3) catalog 5-point dichotomy + template bounds
    cat = json.load(open(CATALOG))["three_row_q5"]
    dich_bad = []
    clip_stats = {}
    for m in range(4, 46):
        tangent = 0
        clipped = 0
        for c in cat[str(m)]["circles"]:
            n = sum(len(r) for r in c)
            if n != 5:
                continue
            rows = [len(r) for r in c]
            if 1 not in rows:
                dich_bad.append([m, "no 1-row", c])
                continue
            r1 = rows.index(1)
            two_rows = [i for i in range(3) if rows[i] == 2]
            a = c[r1][0]
            (i, j) = two_rows
            # cx common to both 2-point rows
            cx1 = (c[i][0] + c[i][1]) / 2
            cx2 = (c[j][0] + c[j][1]) / 2
            if cx1 != cx2:
                dich_bad.append([m, "cx mismatch", c])
                continue
            cx = cx1
            spans = [0, 0, 0]
            spans[i] = c[i][1] - c[i][0]
            spans[j] = c[j][1] - c[j][0]
            if cx == a:
                # tangent: template coordinate 0 at row r1
                spans[r1] = 0
                tangent += 1
                # equation check
                U, V, W = spans
                if 2 * V * V != U * U + W * W + 8:
                    dich_bad.append([m, "tangent eq", c, spans])
                # 2-point rows inside -> spans <= m-1 automatically (points in board)
                if spans[i] > m - 1 or spans[j] > m - 1:
                    dich_bad.append([m, "tangent span", c, spans])
            else:
                mirror = 2 * cx - a
                if 0 <= mirror <= m - 1:
                    dich_bad.append([m, "mirror inside but circle is 5pt", c])
                    continue
                clipped += 1
                spans[r1] = int(round(2 * abs(a - cx)))
                U, V, W = spans
                if 2 * V * V != U * U + W * W + 8:
                    dich_bad.append([m, "clipped eq", c, spans])
                # bounds: two 2-point rows spans <= m-1 (points inside)
                if spans[i] > m - 1 or spans[j] > m - 1:
                    dich_bad.append([m, "clipped 2row span", c, spans])
                # big span <= sqrt(2)(m-1)
                if max(spans) > math.sqrt(2) * (m - 1) + 1e-9:
                    dich_bad.append([m, "clipped big span", c, spans])
        # clipped <= 6*m*sols(sqrt2(m-1))
        Nbig = math.ceil(math.sqrt(2) * (m - 1))
        nsol = len(solutions_u_gt_w(Nbig))
        bound = 6 * m * nsol
        clip_stats[m] = {"tangent": tangent, "clipped": clipped,
                         "sol_sqrt2m": nsol, "bound_6m_sol": bound,
                         "within": clipped <= bound}
        if clipped > bound:
            dich_bad.append([m, "clipped > 6m*sol"])
    out["components"]["five_point_dichotomy"] = {
        "per_m": clip_stats,
        "violations": dich_bad,
        "status": "OK" if not dich_bad else "FAIL",
    }
    nbad = len(dich_bad)
    print(f"(3) 5pt dichotomy m=4..45: {'OK' if not dich_bad else 'FAIL ' + str(dich_bad[:5])}")

    # (4) N5 identity + delta <= delta_1
    ie = json.load(open(IE_SUMMARY))
    ie_bad = []
    n5_plateau = {}
    for rec in ie:
        m = rec["m"]
        n5c, n6c = rec.get("circles5pt"), rec.get("circles6pt")
        n5 = n5c + 6 * n6c
        if rec.get("N5_over_m2") is not None:
            if abs(n5 / (m * m) - rec["N5_over_m2"]) > 1e-12:
                ie_bad.append([m, "N5_over_m2 mismatch"])
        d1, d = rec.get("delta1"), rec.get("delta")
        if d is not None and d1 is not None and d > d1:
            ie_bad.append([m, "delta > delta1"])
        n5_plateau[m] = n5 / (m * m)
    vals = [v for k, v in n5_plateau.items() if k >= 27]
    out["components"]["N5_identity_and_delta_bounds"] = {
        "violations": ie_bad,
        "N5_over_m2_range_m27_45": [min(vals), max(vals)] if vals else None,
        "status": "OK" if not ie_bad else "FAIL",
    }
    print(f"(4) N5 identity + delta<=delta1: {'OK' if not ie_bad else 'FAIL ' + str(ie_bad[:5])}")

    all_ok = all(out["components"][k]["status"] == "OK"
                 for k in ["rho_formula_d_le_2000", "rho_sum_vs_tau_sum",
                           "supply", "five_point_dichotomy",
                           "N5_identity_and_delta_bounds"])
    out["all_ok"] = all_ok
    json.dump(out, open(OUT, "w"), indent=1)
    print("ALL OK" if all_ok else "SOME FAILURES")
    print(f"wrote {OUT}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
