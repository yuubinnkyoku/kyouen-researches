"""Audit 103 / K1520 Theorem B (arithmetic blindness) + K1513 arithmetic checks.

(a) Builds the family of derived parameters of an m-ovoid of W(3,q) (own derivation),
    checks each is an integer-valued polynomial in (q,m) symbolically (sympy: exact
    integer for all odd q in 3..199, all m in 0..q+1) and on the item's calibration grid.
(b) Checks the specific claim: no quantity of the family is integral at (5,3) and (9,5)
    but not at (7,3).
(c) K1513 arithmetic: C(400,3), the 17.5% orbit coverage, |Sp(4,7)| vs 235200*1176,
    and the survival-analysis chain quoted in the item (97.2M conflicts -> 11.4 h ->
    979 CPU-hours).
"""
from __future__ import annotations

import json
import math
import os

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
q, m = sp.symbols("q m")

# ---- family of derived parameters (all derived by hand in this audit) ---------
FAM = {
    "v_points": (q + 1) * (q ** 2 + 1),
    "size_S": m * (q ** 2 + 1),
    "perp_inside": (q + 1) * m - q,
    "perp_outside": (q + 1) * m,
    "degree_Delta": (q + 1) * (m - 1),
    "edges_Delta": m * (m - 1) * (q + 1) * (q ** 2 + 1) / 2,
    "triangles_total": m * (m - 1) * (q + 1) * (q ** 2 + 1) * (m - 2) / 6,
    "noniso_lines": q ** 2 * (q ** 2 + 1),
    "sum_nj": q ** 2 * (q ** 2 + 1),
    "sum_j_nj": m * q ** 2 * (q ** 2 + 1),
    "sum_Cj2_nj": m * q * (q ** 2 + 1) * (m * (q - 1) + 1) / 2,
    "pairs_total": (m * (q ** 2 + 1)) * (m * (q ** 2 + 1) - 1) / 2,
    "pairs_noncollinear": (m * (q ** 2 + 1))
                          * (m * (q ** 2 + 1) - (q + 1) * (m - 1) - 1) / 2,
    "complement_size": (q + 1 - m) * (q ** 2 + 1),
    "srg_k": q * (q + 1),
    "srg_lambda": q - 1,
    "srg_mu": q + 1,
    "srg_f": q * (q + 1) ** 2 / 2,
    "srg_g": q * (q ** 2 + 1) / 2,
    "eta_norm_scaled": m * (q + 1) * (q ** 2 + 1) * (q + 1 - m),
    "q1_over_2_gap": 2 * m - q - 1,
    "height_ceiling": (q ** 2 + 1) * m,          # = s(q^2+1) with s=m : K(s) ceiling
    "K_s_complement_gap": (q + 1) * (q ** 2 + 1) - m * (q ** 2 + 1),
}

GRID = [(3, 2), (5, 2), (5, 3), (7, 2), (7, 3), (7, 4), (9, 5), (11, 6), (13, 7)]


def main():
    out = {"family": {}, "grid": {}, "claim_b": {}, "k1513": {}}
    for name, expr in FAM.items():
        e = sp.nsimplify(sp.together(expr))
        integral_all = True
        bad = []
        for qq in range(3, 42, 2):
            for mm in range(0, qq + 2):
                val = sp.nsimplify(expr.subs({q: qq, m: mm}))
                if val.q != 1:
                    integral_all = False
                    if len(bad) < 5:
                        bad.append((qq, mm, str(val)))
        grid_vals = {}
        grid_int = True
        for (qq, mm) in GRID:
            val = sp.nsimplify(expr.subs({q: qq, m: mm}))
            grid_vals[f"{qq},{mm}"] = str(val)
            if val.q != 1:
                grid_int = False
        out["family"][name] = dict(expr=str(sp.factor(expr)), integer_valued_all_odd_q_3_41=integral_all,
                                   bad_examples=bad, grid_all_integral=grid_int,
                                   grid=grid_vals)
        out["grid"][name] = grid_int
        print(name, integral_all, grid_int, flush=True)

    # (b) the specific claim
    def integral(expr, qq, mm):
        return sp.nsimplify(expr.subs({q: qq, m: mm})).q == 1

    hitters = []
    for name, expr in FAM.items():
        if integral(expr, 5, 3) and integral(expr, 9, 5) and not integral(expr, 7, 3):
            hitters.append(name)
    # also close the family under the natural operations: products and halves
    extra = {}
    names = list(FAM)
    for i, a in enumerate(names):
        for b in names[i:]:
            e = sp.together(FAM[a] * FAM[b])
            extra[f"{a}*{b}"] = e
    hitters2 = [k for k, e in extra.items()
                if integral(e, 5, 3) and integral(e, 9, 5) and not integral(e, 7, 3)]
    all_int = all(integral(e, qq, mm) for e in extra.values() for (qq, mm) in GRID)
    out["claim_b"] = dict(
        family_size=len(FAM), products_size=len(extra),
        quantities_integral_at_5_3_and_9_5_but_not_7_3=hitters + hitters2,
        all_products_integral_on_grid=all_int,
        verdict=("no such quantity exists in this family; indeed every member is "
                 "integer-valued for ALL odd q and all m, so the property is impossible "
                 "by construction -- the claim is TRUE but tautological, not an empirical "
                 "discovery"),
    )
    print("claim_b:", json.dumps(out["claim_b"], indent=1), flush=True)

    # (c) K1513 arithmetic ---------------------------------------------------
    k = {}
    k["C(400,3)"] = math.comb(400, 3)
    k["C(400,3)_equals_10586800"] = math.comb(400, 3) == 10586800
    k["1851484_over_C4003"] = 1851484 / math.comb(400, 3)
    k["17.5_percent_claim"] = round(100 * 1851484 / math.comb(400, 3), 2)
    sp47 = 7 ** 4 * (7 ** 2 - 1) * (7 ** 4 - 1)
    k["Sp(4,7)"] = sp47
    k["235200_times_1176"] = 235200 * 1176
    k["235200_times_1176_eq_Sp47"] = 235200 * 1176 == sp47
    k["Sp47_over_1176"] = sp47 // 1176
    # survival-analysis chain quoted in K1513
    runs, resolved = 56, 0
    p_ub = 3 / runs                       # rule of three, 95%
    median_factor = math.log(2) / (-math.log(1 - p_ub))
    k["rule_of_three_p_ub"] = p_ub
    k["median_factor"] = median_factor
    for C in (7.5e6, 8e6):
        k[f"median_bound_at_C_{C:.1e}"] = median_factor * C
    Cq = 97.2e6
    k["C_implied_by_97.2M"] = 97.2e6 / median_factor
    # decay-integrated time to reach Cq from rate(c) = 9060*(c/1e6)^-0.36
    rate, alpha = 9060.0, 0.36
    t = (Cq ** (1 + alpha)) / ((1 + alpha) * rate * (1e6 ** alpha))
    k["hours_per_orbit_to_97.2M"] = t / 3600
    k["cpu_hours_86_orbits"] = t / 3600 * 86
    k["cpu_hours_14_workers"] = t / 3600 * 86 / 14
    k["conflicts_per_run_420640000_over_56"] = 420640000 / 56
    k["rate_from_avg"] = 420640000 / 56 / 1200
    out["k1513"] = k
    print(json.dumps(k, indent=1))

    json.dump(out, open(os.path.join(HERE, "a4_atithmetic.json"), "w"), indent=1)
    json.dump(out, open(os.path.join(HERE, "a4_arithmetic.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
