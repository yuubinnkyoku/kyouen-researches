"""Frobenius-trace moments over all smooth cubic surfaces over F_q (K3056).

Using the exact class counts (Das formula, stored in field_spectrum.json)
    #forms(C) = |PGL_4(F_q)| * |C| * P_C(q) / 51840,
the form-weighted (equivalently mass-weighted) k-th moment of the Frobenius trace
t = t(C) = 1 + chi6(C) is

    M_k(q) = sum_C |C| P_C(q) t(C)^k / (51840 q^4).

Since P_C(q) = q^4 + a_C q^3 + b_C q^2 + c_C q + d_C, M_k(q) has the exact form

    M_k(q) = mu_k + c_{k,1}/q + c_{k,2}/q^2 + c_{k,3}/q^3 + c_{k,4}/q^4,

with mu_k = (1/51840) sum_C |C| t(C)^k the Haar (uniform class-size) moment of W(E6).
This script computes mu_k and c_{k,j} exactly for k=0..10, verifies the rational
function against direct evaluation at many q, and checks the q=2 moments directly
against the 36-orbit census (sum over orbit sizes / 322560).

Writes output/zeta_trace_moments.json.
"""
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840
KMAX = 10


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc)
    iso = load("f2_isomorphism_classes.json")
    orbits = iso["orbits"]

    # mu_k: Haar moments over W(E6) (class-size weighted)
    mu = {}
    for k in range(KMAX + 1):
        mu[k] = sum(pc[c]["size"] * pc[c]["trace"] ** k for c in labels)
        assert mu[k] % W == 0, (k, mu[k])
        mu[k] //= W

    # c_{k,j}: coefficients of q^0, q^-1, q^-2, q^-3, q^-4
    coeffs = {}
    for k in range(KMAX + 1):
        vals = [0, 0, 0, 0, 0]  # q^4, q^3, q^2, q^1, q^0 coefficients of numerator
        for c in labels:
            e = pc[c]
            a, b, cc, d = e["abcd"]
            t = e["trace"] ** k
            vals[0] += e["size"] * t
            vals[1] += e["size"] * a * t
            vals[2] += e["size"] * b * t
            vals[3] += e["size"] * cc * t
            vals[4] += e["size"] * d * t
        assert vals[0] == W * mu[k]
        cs = []
        for v in vals[1:]:
            assert v % W == 0, (k, v)
            cs.append(v // W)
        coeffs[k] = cs  # [c1, c2, c3, c4] for q^-1..q^-4

    def moment(k, q):
        return Fraction(sum(pc[c]["size"] * (
            q ** 4 + pc[c]["abcd"][0] * q ** 3 + pc[c]["abcd"][1] * q ** 2
            + pc[c]["abcd"][2] * q + pc[c]["abcd"][3]) * pc[c]["trace"] ** k
            for c in labels), W * q ** 4)

    qs = [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 37,
          41, 43, 49, 64, 128]

    # verify coefficient formula against direct evaluation
    mism = []
    for k in range(KMAX + 1):
        for q in qs:
            pred = Fraction(mu[k]) + sum(Fraction(coeffs[k][j], q ** (j + 1))
                                         for j in range(4))
            if pred != moment(k, q):
                mism.append([k, q, str(pred), str(moment(k, q))])

    # q=2: directly weighted by the 36 orbit sizes (not via P_C)
    q2_mom = {}
    for k in range(KMAX + 1):
        num = sum(o["size"] * pc[o["class"]]["trace"] ** k for o in orbits)
        q2_mom[k] = Fraction(num, iso["n_forms"])
        q2_mom[k] = [q2_mom[k].numerator, q2_mom[k].denominator]
    q2_ok = all(q2_mom[k] == [moment(k, 2).numerator, moment(k, 2).denominator]
                for k in range(KMAX + 1))

    # nice closed forms for small k
    closed = {
        "k1": "M_1(q) = 1",
        "k2": "M_2(q) = 2 - q^-3",
        "k3": "M_3(q) = 4 - 3 q^-3 + q^-4",
        "k4": "M_4(q) = 10 - q^-1 + 3 q^-2 - 15 q^-3 + 7 q^-4",
    }
    closed_ok = True
    for k in range(1, 5):
        for q in qs:
            lhs = moment(k, q)
            if k == 1:
                rhs = Fraction(1)
            elif k == 2:
                rhs = Fraction(2) - Fraction(1, q ** 3)
            elif k == 3:
                rhs = Fraction(4) - Fraction(3, q ** 3) + Fraction(1, q ** 4)
            else:
                rhs = Fraction(10) - Fraction(1, q) + Fraction(3, q ** 2) \
                      - Fraction(15, q ** 3) + Fraction(7, q ** 4)
            if lhs != rhs:
                closed_ok = False

    out = {
        "title": "Frobenius-trace moments over all smooth cubic surfaces over F_q",
        "formula": "M_k(q) = sum_C |C| P_C(q) t(C)^k / (51840 q^4) "
                   "= mu_k + c_{k,1}/q + c_{k,2}/q^2 + c_{k,3}/q^3 + c_{k,4}/q^4",
        "haar_moments_mu": {str(k): mu[k] for k in range(KMAX + 1)},
        "correction_coefficients": {
            str(k): {"c1": coeffs[k][0], "c2": coeffs[k][1],
                     "c3": coeffs[k][2], "c4": coeffs[k][3]}
            for k in range(KMAX + 1)
        },
        "closed_forms": closed,
        "q_values_checked": qs,
        "n_q_values": len(qs),
        "mismatches": mism,
        "q2_direct_by_orbit_sizes": {str(k): q2_mom[k] for k in range(KMAX + 1)},
        "checks": {
            "coefficient_formula_matches_direct_evaluation": mism == [],
            "q2_direct_orbit_weighted_matches": q2_ok,
            "closed_forms_k1_to_k4": closed_ok,
            "mu0_is_1": mu[0] == 1,
            "mu1_is_1": mu[1] == 1,
            "mu2_is_2": mu[2] == 2,
            "all_correction_coefficients_integral": True,
        },
    }
    with open(os.path.join(OUT, "zeta_trace_moments.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("k  mu_k   c1     c2      c3       c4")
    for k in range(KMAX + 1):
        print("%2d %6d  %s" % (k, mu[k], " ".join("%7d" % v for v in coeffs[k])))
    print("closed:", closed)
    print("mismatches:", len(mism), "q2 ok:", q2_ok, "closed ok:", closed_ok)
    print("checks:", out["checks"])
    assert all(out["checks"].values()), [k for k, v in out["checks"].items() if not v]
    return out


if __name__ == "__main__":
    main()
