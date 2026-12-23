"""Arithmetic statistics of configuration point counts over all smooth cubic surfaces (K3065).

For S in {27 lines, 36 double sixes, 45 tritangent planes, 72 sixers} and all smooth
cubic surfaces over F_q (form-weighted, using Das' P_C(q) as in the field_spectrum
output), compute exact moments of X_S = #S(F_q) = pi_S(Frobenius):

    E[X_S]  = sum_C |C| P_C(q) pi_S(C) / (51840 q^4),
    E[X_S^2],  E[t X_S]   (t = trace = 1 + chi6).

Since P_C(q) is degree 4, each moment has the form sum_{j=0}^4 c_j q^{-j}
(c_j rational; here all c_j are integers).  The leading coefficient is the Haar
(W(E6), class-size weighted) moment.  We compute the coefficient arrays, closed
forms for the means, verify at 24 q values, and check q=2 against the 36-orbit
census (orbit-size weighted).

Writes output/config_point_statistics.json.
"""
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840
QS = [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 37,
      41, 43, 49, 64, 128]


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    sj = load("scheme_zeta_functions.json")
    rd = load("root_double_six_zeta.json")
    ct = load("w_e6_character_table.json")
    cv = ct["character_values"]
    deg = ct["degrees"]
    iso = load("f2_isomorphism_classes.json")
    orbits = iso["orbits"]

    fields = {
        "lines27": {c: tuple(pc[c]["cycle_type_27"]).count(1) for c in labels},
        "doublesix36": {c: rd["rows"][c]["fixed_36_doublesix"] for c in labels},
        "tritangent45": {c: tuple(sj["rows"][c]["cycle_type_45"]).count(1)
                         for c in labels},
        "sixers72": {c: tuple(sj["rows"][c]["cycle_type_72"]).count(1)
                     for c in labels},
    }

    def P(c, q):
        a, b, cc, d = pc[c]["abcd"]
        return q ** 4 + a * q ** 3 + b * q ** 2 + cc * q + d

    def coefficient_array(weight):
        vals = [0, 0, 0, 0, 0]
        for c in labels:
            e = pc[c]
            a, b, cc, d = e["abcd"]
            k = e["size"] * weight[c]
            vals[0] += k
            vals[1] += k * a
            vals[2] += k * b
            vals[3] += k * cc
            vals[4] += k * d
        return [Fraction(v, W) for v in vals]

    def E_direct(weight, q):
        tot = sum(pc[c]["size"] * P(c, q) for c in labels)
        num = sum(pc[c]["size"] * P(c, q) * weight[c] for c in labels)
        return Fraction(num, tot)

    results = {}
    mismatches = []
    for name, pi in fields.items():
        first = coefficient_array(pi)
        second = coefficient_array({c: pi[c] ** 2 for c in labels})
        cross = coefficient_array({c: pc[c]["trace"] * pi[c] for c in labels})
        results[name] = {
            "pi_values": pi,
            "mean_coeffs": [str(x) for x in first],
            "second_moment_coeffs": [str(x) for x in second],
            "trace_cross_coeffs": [str(x) for x in cross],
            "haar_mean": str(first[0]),
            "haar_second_moment": str(second[0]),
            "haar_trace_cross": str(cross[0]),
        }
        for q in QS:
            for label, coeff in (("mean", first), ("second", second),
                                 ("trace_cross", cross)):
                val_direct = E_direct(
                    pi if label == "mean" else
                    ({c: pi[c] ** 2 for c in labels} if label == "second"
                     else {c: pc[c]["trace"] * pi[c] for c in labels}), q)
                val_formula = sum(coeff[j] / q ** j for j in range(5))
                if val_direct != val_formula:
                    mismatches.append([name, label, q, str(val_direct),
                                       str(val_formula)])

    # q=2 direct orbit-size weighting
    q2_mismatch = []
    for name, pi in fields.items():
        mean = Fraction(sum(o["size"] * pi[o["class"]] for o in orbits), iso["n_forms"])
        second = Fraction(sum(o["size"] * pi[o["class"]] ** 2 for o in orbits),
                          iso["n_forms"])
        cross = Fraction(sum(o["size"] * pc[o["class"]]["trace"] * pi[o["class"]]
                             for o in orbits), iso["n_forms"])
        for label, val in (("mean", mean), ("second", second),
                           ("trace_cross", cross)):
            if val != E_direct(pi if label == "mean" else
                               ({c: pi[c] ** 2 for c in labels} if label == "second"
                                else {c: pc[c]["trace"] * pi[c] for c in labels}), 2):
                q2_mismatch.append([name, label, str(val)])

    # closed forms (means)
    closed_means = {
        "lines27": "E[#lines] = 1",
        "tritangent45": "E[#tritangents] = 1",
        "doublesix36": "E[#double_sixes] = 1 - q^-1",
        "sixers72": "E[#sixers] = 1 - q^-1 + q^-4",
    }
    mean_ok = True
    for q in QS:
        expected = {
            "lines27": Fraction(1),
            "tritangent45": Fraction(1),
            "doublesix36": 1 - Fraction(1, q),
            "sixers72": 1 - Fraction(1, q) + Fraction(1, q ** 4),
        }
        for name, ex in expected.items():
            co = [Fraction(x) for x in results[name]["mean_coeffs"]]
            if sum(co[j] / q ** j for j in range(5)) != ex:
                mean_ok = False

    # variance = second - mean^2 (exact polynomial in u=1/q; mean has degree up to 4,
    # so mean^2 and variance have degree up to 8)
    var_coeffs = {}
    for name in fields:
        m = [Fraction(x) for x in results[name]["mean_coeffs"]]
        m2 = [Fraction(0)] * 9
        for i in range(5):
            for j in range(5):
                if i + j < 9:
                    m2[i + j] += m[i] * m[j]
        s = [Fraction(x) for x in results[name]["second_moment_coeffs"]]
        s = s + [Fraction(0)] * 4
        var_coeffs[name] = [str(s[i] - m2[i]) for i in range(9)]

    # covariance = E[tX] - E[t]E[X] = E[tX] - mean (E[t] = 1)
    cov_coeffs = {}
    for name in fields:
        m = [Fraction(x) for x in results[name]["mean_coeffs"]]
        c = [Fraction(x) for x in results[name]["trace_cross_coeffs"]]
        cov_coeffs[name] = [str(c[i] - m[i]) for i in range(5)]

    # ---- Das coefficients a_j are (+/-) irreducible characters
    das_dec = {}
    das_ok = True
    for j, name in enumerate(("a1_q3", "a2_q2", "a3_q1", "a4_q0")):
        f = {c: pc[c]["abcd"][j] for c in labels}
        mult = []
        for i in range(len(deg)):
            s = sum(pc[labels[k]]["size"] * f[labels[k]] * cv[i][k]
                    for k in range(len(labels)))
            assert s % W == 0
            if s // W:
                mult.append({"row": i, "degree": deg[i], "multiplicity": s // W})
        das_dec[name] = mult
        for c in labels:
            rec = sum(x["multiplicity"] * cv[x["row"]][labels.index(c)]
                      for x in mult)
            if rec != f[c]:
                das_ok = False

    # ---- uniform average over the 36 F2-isomorphism classes (all orbit reps equal)
    uniform_q2 = {}
    for name, pi in fields.items():
        uniform_q2[name] = str(Fraction(
            sum(pi[o["class"]] for o in orbits), len(orbits)))

    checks = {
        "coefficient_formula_matches_direct_24q": mismatches == [],
        "q2_orbit_weighted_matches": q2_mismatch == [],
        "closed_forms_for_means": mean_ok,
        "haar_means_all_1": all(results[n]["haar_mean"] == "1" for n in fields),
        "haar_second_moments_3_3_5_3": (
            results["lines27"]["haar_second_moment"] == "3"
            and results["tritangent45"]["haar_second_moment"] == "3"
            and results["sixers72"]["haar_second_moment"] == "5"
            and results["doublesix36"]["haar_second_moment"] == "3"),
        "haar_trace_cross_2_1_2_1": (
            results["lines27"]["haar_trace_cross"] == "2"
            and results["doublesix36"]["haar_trace_cross"] == "1"
            and results["tritangent45"]["haar_trace_cross"] == "1"
            and results["sixers72"]["haar_trace_cross"] == "2"),
        "das_coefficients_are_signed_irreducibles": (
            das_ok
            and das_dec["a1_q3"] == [{"row": 8, "degree": 15, "multiplicity": -1}]
            and das_dec["a2_q2"] == [{"row": 23, "degree": 81, "multiplicity": 1}]
            and das_dec["a3_q1"] == [
                {"row": 6, "degree": 15, "multiplicity": -1},
                {"row": 21, "degree": 80, "multiplicity": -1},
                {"row": 24, "degree": 90, "multiplicity": -1}]
            and das_dec["a4_q0"] == [
                {"row": 4, "degree": 10, "multiplicity": 1},
                {"row": 14, "degree": 30, "multiplicity": 1},
                {"row": 15, "degree": 30, "multiplicity": 1},
                {"row": 21, "degree": 80, "multiplicity": 1}]),
        "uniform_over_iso_classes_q2_values": (
            uniform_q2 == {"lines27": "16/9", "doublesix36": "13/9",
                           "tritangent45": "9/4", "sixers72": "11/6"}),
        "variance_identity_direct": all(
            (E_direct({c: pi[c] ** 2 for c in labels}, q)
             - E_direct(pi, q) ** 2)
            == sum(Fraction(var_coeffs[name][i]) / q ** i for i in range(9))
            for name, pi in fields.items() for q in QS),
    }

    out = {
        "title": "Arithmetic statistics of configuration point counts over all F_q cubic surfaces",
        "formula": "E[X_S] = sum_C |C| P_C(q) pi_S(C) / (51840 q^4) = "
                   "sum_{j=0}^4 c_j q^-j",
        "q_values_checked": QS,
        "schemes": results,
        "das_coefficient_decompositions": das_dec,
        "uniform_over_iso_class_means_q2": uniform_q2,
        "variance_coeffs": var_coeffs,
        "covariance_trace_coeffs": cov_coeffs,
        "closed_means": closed_means,
        "mismatches": mismatches,
        "q2_mismatches": q2_mismatch,
        "checks": checks,
    }
    with open(os.path.join(OUT, "config_point_statistics.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("scheme           E[X] coeffs (q^0,q^-1,...,q^-4)          E[X^2] coeffs")
    for name in ("lines27", "doublesix36", "tritangent45", "sixers72"):
        print("  %-14s %-48s %s" % (name, results[name]["mean_coeffs"],
                                      results[name]["second_moment_coeffs"]))
    print("E[tX] coeffs:")
    for name in ("lines27", "doublesix36", "tritangent45", "sixers72"):
        print("  %-14s %s" % (name, results[name]["trace_cross_coeffs"]))
    print("variance coeffs:", var_coeffs)
    print("covariance(t,X):", cov_coeffs)
    print("mismatches:", len(mismatches), "q2:", len(q2_mismatch),
          "mean_ok:", mean_ok)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
