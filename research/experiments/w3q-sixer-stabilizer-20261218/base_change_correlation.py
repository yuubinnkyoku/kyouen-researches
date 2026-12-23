"""Base-change autocorrelation of configuration point counts (K3073).

For S in the 10 natural W(E6)-sets and d >= 1, let X_S(C^d) = pi_S(C^d) = #S(F_{q^d})
for a surface with Frobenius class C over F_q.  Compute

  M_d(S;q) = E[X_S(C^d)]      = sum_C |C| P_C(q) pi_S(C^d) / (51840 q^4),
  A_d(S;q) = E[X_S(C) X_S(C^d)] = sum_C |C| P_C(q) pi_S(C) pi_S(C^d) / (51840 q^4),

where pi_S(C^d) = sum_{m|d} m c_m(C) (cycle type of g^d).  At d=1 these are the
K3070 mean/second moments.  We compute exact u=1/q coefficients for d=2..12,
Haar limits / covariances / correlations, power-map class invariance, and verify
at 24 q values and q=2 orbit weights.

Key structural facts:
  * all W(E6) character values are integers (all classes rational);
  * class orders divide 360; for gcd(d,30)=1 the power map C -> C^d fixes all 25
    classes (so A_d = E[X_S^2], M_d = E[X_S], corr = 1 for all 10 schemes);
  * for d=5 the only non-fixed classes are the order-5/10 classes C15,C25;
    pi_S(C15)=pi_S(C25)=0 for tri45,int135,flags135, so A_5 = E[X_S^2] there,
    yet Cov(X_S(C),X_S(C^5)) is NEGATIVE because the lag-5 mean is larger.

Writes output/base_change_correlation.json.
"""
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840
QS = [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 37,
      41, 43, 49, 64, 128]
DS = list(range(2, 13))


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]
    iso = load("f2_isomorphism_classes.json")
    ctbl = load("w_e6_character_table.json")

    char_int = all(isinstance(x, int) for row in ctbl["character_values"] for x in row)
    import math
    orders = sorted(set(pc[c]["order"] for c in labels))
    exponent = 1
    for o in orders:
        exponent = math.lcm(exponent, o)

    def pi(name, c):
        return sum(1 for x in ct[name][c] if x == 1)

    def pid(name, c, d):
        return sum(m for m in ct[name][c] if d % m == 0)

    def pow_ct(ctd, d):
        out = []
        for L in ctd:
            g = math.gcd(L, d)
            out += [L // g] * g
        return tuple(sorted(out, reverse=True))

    def pmap_fixed_count(d):
        n = 0
        for c in labels:
            e = pc[c]
            if pow_ct(e["cycle_type_27"], d) == tuple(e["cycle_type_27"]):
                n += 1
        return n

    def P(c, q):
        a, b, cc, dd = pc[c]["abcd"]
        return q ** 4 + a * q ** 3 + b * q ** 2 + cc * q + dd

    def coeffs(w):
        vals = [0, 0, 0, 0, 0]
        for c in labels:
            e = pc[c]
            a, b, cc, dd = e["abcd"]
            k = e["size"] * w[c]
            vals[0] += k
            vals[1] += k * a
            vals[2] += k * b
            vals[3] += k * cc
            vals[4] += k * dd
        return [Fraction(v, W) for v in vals]

    def E_direct(w, q):
        tot = sum(pc[c]["size"] * P(c, q) for c in labels)
        num = sum(pc[c]["size"] * P(c, q) * w[c] for c in labels)
        return Fraction(num, tot)

    def haar(w):
        return Fraction(sum(pc[c]["size"] * w[c] for c in labels), W)

    # second moment (d=1) for reference / comparison
    second = {name: coeffs({c: pi(name, c) ** 2 for c in labels})
              for name in schemes}
    mean1 = {name: coeffs({c: pi(name, c) for c in labels})
             for name in schemes}

    per_d = {}
    mismatches = []
    q2_mism = []
    negative = []
    for d in DS:
        pid_all = {name: {c: pid(name, c, d) for c in labels} for name in schemes}
        scheme_data = {}
        for name in schemes:
            mean_d = coeffs(pid_all[name])
            cross = coeffs({c: pi(name, c) * pid_all[name][c] for c in labels})
            for q in QS:
                for w, co, short in (
                        (pid_all[name], mean_d, "mean_d"),
                        ({c: pi(name, c) * pid_all[name][c] for c in labels},
                         cross, "cross")):
                    if E_direct(w, q) != sum(co[k] / q ** k for k in range(5)):
                        mismatches.append([d, name, short, q])
            # q=2 orbit weighted
            for kind, w, co in (
                    ("mean_d", pid_all[name], mean_d),
                    ("cross", {c: pi(name, c) * pid_all[name][c]
                               for c in labels}, cross)):
                v = Fraction(sum(o["size"] * w[o["class"]] for o in iso["orbits"]),
                             iso["n_forms"])
                if v != E_direct(w, 2):
                    q2_mism.append([d, name, kind])
            # Haar moments
            m1 = haar({c: pi(name, c) for c in labels})
            md = haar(pid_all[name])
            A = haar({c: pi(name, c) * pid_all[name][c] for c in labels})
            v1 = haar({c: pi(name, c) ** 2 for c in labels}) - m1 * m1
            vd = haar({c: pid_all[name][c] ** 2 for c in labels}) - md * md
            cov = A - m1 * md
            corr = (float(cov) / float(v1 * vd) ** 0.5) if v1 > 0 and vd > 0 else None
            neg = cov < 0
            if neg:
                negative.append([d, name, corr])
            scheme_data[name] = {
                "mean_d_coeffs": [str(x) for x in mean_d],
                "cross_coeffs": [str(x) for x in cross],
                "haar_mean_d": str(md),
                "haar_cross": str(A),
                "haar_cov": str(cov),
                "haar_corr": corr,
                "cov_negative": bool(neg),
                "cross_equals_second_moment": cross == second[name],
            }
        fixed = pmap_fixed_count(d)
        per_d[str(d)] = {
            "power_map_fixed_classes": fixed,
            "all_classes_fixed": fixed == 25,
            "gcd_d_30": math.gcd(d, 30),
            "schemes": scheme_data,
        }

    # checks
    expected_negative = sorted(
        [(5, "tri45"), (5, "int135"), (5, "pairs351"), (5, "flags135"),
         (9, "lines27"), (9, "int135"), (9, "pairs351"), (9, "flags135"),
         (10, "tri45")])
    got_negative = sorted((dd, n) for dd, n, _ in negative)
    # q=2 finite-q sign of the Haar-negative cases (orbit-size weighted)
    q2_neg = {}
    c2 = {o["rep"]: o["class"] for o in iso["orbits"]}

    def q2_moment(w):
        return Fraction(sum(o["size"] * w[c2[o["rep"]]] for o in iso["orbits"]),
                        iso["n_forms"])

    for dd, name, _ in negative:
        m1 = q2_moment({c: pi(name, c) for c in labels})
        md = q2_moment({c: pid(name, c, dd) for c in labels})
        A = q2_moment({c: pi(name, c) * pid(name, c, dd) for c in labels})
        v1 = q2_moment({c: pi(name, c) ** 2 for c in labels}) - m1 * m1
        vd = q2_moment({c: pid(name, c, dd) ** 2 for c in labels}) - md * md
        cov = A - m1 * md
        q2_neg["%d|%s" % (dd, name)] = {
            "q2_mean_1": str(m1), "q2_mean_d": str(md),
            "q2_cross": str(A), "q2_cov": str(cov),
            "q2_corr": float(cov) / float(v1 * vd) ** 0.5,
            "q2_cov_negative": cov < 0,
        }
    checks = {
        "all_character_values_integers": char_int,
        "exponent_is_360": exponent == 360,
        "gcd_d_30_1_iff_all_classes_fixed": all(
            per_d[str(d)]["all_classes_fixed"] == (math.gcd(d, 30) == 1)
            for d in DS),
        "d7_d11_all_fixed_corr_1": all(
            per_d[str(d)]["all_classes_fixed"]
            and all(per_d[str(d)]["schemes"][n]["haar_corr"] == 1.0
                    for n in schemes) for d in (7, 11)),
        "negative_covariance_cases": got_negative == expected_negative,
        "A5_equals_second_tri_int_flags": all(
            per_d["5"]["schemes"][n]["cross_equals_second_moment"]
            for n in ("tri45", "int135", "flags135")),
        "d5_nonfixed_classes_are_C15_C25": (
            pmap_fixed_count(5) == 23),
        "all_coeff_formula_direct_24q": mismatches == [],
        "q2_orbit_weighted_matches": q2_mism == [],
        "q2_covariance_negative_for_all_Haar_negative_cases": all(
            v["q2_cov_negative"] for v in q2_neg.values()),
    }

    out = {
        "title": "Base-change autocorrelation E[X_S(C) X_S(C^d)] for 10 natural W(E6)-sets",
        "formula": "M_d=E[pi_S(C^d)], A_d=E[pi_S(C)pi_S(C^d)], pi_S(C^d)=sum_{m|d} m c_m",
        "schemes": schemes,
        "d_values": DS,
        "class_orders": orders,
        "exponent": exponent,
        "character_values_all_integers": char_int,
        "per_d": per_d,
        "negative_correlations": negative,
        "q2_negative_cases": q2_neg,
        "second_moment_reference": {n: [str(x) for x in second[n]] for n in schemes},
        "mean_reference": {n: [str(x) for x in mean1[n]] for n in schemes},
        "q_values_checked": QS,
        "mismatches": mismatches,
        "q2_mismatches": q2_mism,
        "checks": checks,
    }
    with open(os.path.join(OUT, "base_change_correlation.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("class orders", orders, "exponent", exponent, "integer chars", char_int)
    print("fixed classes by d:", {d: per_d[str(d)]["power_map_fixed_classes"]
                                  for d in DS})
    print("negative correlation cases:")
    for dd, n, c in negative:
        print("  d=%d %-13s corr=%.4f" % (dd, n, c))
    print("d=5 A==second:", [n for n in schemes
                              if per_d["5"]["schemes"][n]["cross_equals_second_moment"]])
    print("mismatches", len(mismatches), "q2", len(q2_mism))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
