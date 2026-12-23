"""Configuration point statistics and covariance structure for 10 natural W(E6)-sets (K3070).

For S,T in the 10 natural W(E6)-sets of K3069, with X_S = #S(F_q) = pi_S(Frobenius),
compute the form-weighted (stack) moments over all smooth cubic surfaces over F_q:

    E[X_S], E[X_S^2], E[t X_S], E[X_S X_T]   (t = trace = 1 + chi6).

Using Das' P_C(q) (degree 4) all are polynomials in u=1/q:
    E[X_S X_T] = sum_{j=0}^4 c_j u^j,
    E[X_S] E[X_T] = (sum m_j u^j)(sum m'_k u^k)   (degree up to 8),
    Cov(X_S,X_T) = E[X_S X_T] - E[X_S]E[X_T]      (degree up to 8).

Also the Haar limits (u=0): E[X]=<pi,1>=1; E[X_S X_T]=<pi_S pi_T,1> = #orbits on
S x T; covariance and correlations.  Verifies at 24 q values and at q=2 against the
36-orbit census (orbit-size weighted).  Also reports uniform-over-isomorphism-class
means at q=2.

Writes output/config_stats_10sets.json.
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


def poly_mul(a, b):
    r = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    cen = load("we6_set_census.json")
    iso = load("f2_isomorphism_classes.json")
    schemes = cen["schemes"]
    sizes = cen["sizes"]
    pi = {}
    for name in schemes:
        ct = cen["cycle_types"][name]
        pi[name] = {c: sum(1 for x in ct[c] if x == 1) for c in labels}

    def P(c, q):
        a, b, cc, d = pc[c]["abcd"]
        return q ** 4 + a * q ** 3 + b * q ** 2 + cc * q + d

    def coeffs(weight):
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

    # one-set moments
    single = {}
    for name in schemes:
        m = coeffs(pi[name])
        s = coeffs({c: pi[name][c] ** 2 for c in labels})
        cr = coeffs({c: pc[c]["trace"] * pi[name][c] for c in labels})
        single[name] = {
            "mean_coeffs": [str(x) for x in m],
            "second_moment_coeffs": [str(x) for x in s],
            "trace_cross_coeffs": [str(x) for x in cr],
            "haar_mean": str(m[0]),
            "haar_second_moment": str(s[0]),
            "haar_trace_cross": str(cr[0]),
        }

    # pairwise cross moments
    pairs = []
    cross_haar = {}
    mismatches = []
    for i, a in enumerate(schemes):
        for j in range(i, len(schemes)):
            b = schemes[j]
            w = {c: pi[a][c] * pi[b][c] for c in labels}
            cr = coeffs(w)
            cross_haar[(a, b)] = cr[0]
            for q in QS:
                direct = E_direct(w, q)
                form = sum(cr[k] / q ** k for k in range(5))
                if direct != form:
                    mismatches.append(["cross", a, b, q, str(direct), str(form)])
            pairs.append({
                "a": a, "b": b,
                "cross_moment_coeffs": [str(x) for x in cr],
                "haar_cross": str(cr[0]),
            })

    # verify one-set moments at 24 q
    kind_key = {"mean": "mean_coeffs", "second": "second_moment_coeffs",
                "trace_cross": "trace_cross_coeffs"}
    for name in schemes:
        for kind, w in (("mean", pi[name]),
                        ("second", {c: pi[name][c] ** 2 for c in labels}),
                        ("trace_cross", {c: pc[c]["trace"] * pi[name][c]
                                         for c in labels})):
            co = [Fraction(x) for x in single[name][kind_key[kind]]]
            for q in QS:
                if E_direct(w, q) != sum(co[k] / q ** k for k in range(5)):
                    mismatches.append([kind, name, q])

    # q=2 direct orbit weighted checks
    q2_mism = []
    orbits = iso["orbits"]
    nforms = iso["n_forms"]
    for name in schemes:
        v = Fraction(sum(o["size"] * pi[name][o["class"]] for o in orbits), nforms)
        if v != E_direct(pi[name], 2):
            q2_mism.append(["mean", name, str(v)])
    for i, a in enumerate(schemes):
        for j in range(i, len(schemes)):
            b = schemes[j]
            v = Fraction(sum(o["size"] * pi[a][o["class"]] * pi[b][o["class"]]
                             for o in orbits), nforms)
            if v != E_direct({c: pi[a][c] * pi[b][c] for c in labels}, 2):
                q2_mism.append(["cross", a, b, str(v)])

    # Haar covariance / correlation
    haar_mean = {name: Fraction(single[name]["haar_mean"]) for name in schemes}
    haar_var = {name: Fraction(single[name]["haar_second_moment"]) - haar_mean[name] ** 2
                for name in schemes}
    haar_cov = {}
    haar_corr = {}
    for i, a in enumerate(schemes):
        for j in range(i, len(schemes)):
            b = schemes[j]
            cov = cross_haar[(a, b)] - haar_mean[a] * haar_mean[b]
            haar_cov[(a, b)] = cov
            corr = cov / (haar_var[a] * haar_var[b]) ** Fraction(1, 2) if a != b else Fraction(1)
            haar_corr[(a, b)] = corr

    # uniform-over-iso-class q=2 means
    uniform_q2 = {}
    for name in schemes:
        uniform_q2[name] = str(Fraction(
            sum(pi[name][o["class"]] for o in orbits), len(orbits)))

    # exact covariance coefficient arrays (degree up to 8) for all pairs
    cov_pairs = []
    for i, a in enumerate(schemes):
        for j in range(i, len(schemes)):
            b = schemes[j]
            cr = [Fraction(x) for x in next(
                p for p in pairs if p["a"] == a and p["b"] == b)["cross_moment_coeffs"]]
            ma = [Fraction(x) for x in single[a]["mean_coeffs"]]
            mb = [Fraction(x) for x in single[b]["mean_coeffs"]]
            prod = poly_mul(ma, mb)
            cr9 = cr + [Fraction(0)] * 4
            cov = [cr9[k] - prod[k] for k in range(9)]
            cov_pairs.append({"a": a, "b": b,
                              "covariance_coeffs_u0_to_u8": [str(x) for x in cov]})

    # expected closed means
    exp_means = {
        "lines27": ["1", "0", "0", "0", "0"],
        "ds36": ["1", "-1", "0", "0", "0"],
        "tri45": ["1", "0", "0", "0", "0"],
        "sixers72": ["1", "-1", "0", "0", "1"],
        "int135": ["1", "0", "0", "0", "0"],
        "skew216": ["1", "-1", "0", "0", "1"],
        "pairs351": ["2", "-1", "0", "0", "1"],
        "flags135": ["1", "0", "0", "0", "0"],
        "sixerline432": ["1", "-1", "1", "-1", "2"],
        "dsline432": ["1", "-1", "1", "-1", "2"],
    }
    mean_ok = all(single[n]["mean_coeffs"] == exp_means[n] for n in schemes)
    min_corr = min(float(c) for c in haar_corr.values())
    checks = {
        "coefficient_formula_matches_direct_24q": mismatches == [],
        "q2_orbit_weighted_matches": q2_mism == [],
        "closed_means_expected": mean_ok,
        "all_haar_covariances_nonnegative": all(v >= 0 for v in haar_cov.values()),
        "haar_corr_flags135_int135_equals_1": haar_corr[("int135", "flags135")] == 1,
        "haar_corr_sixerline_dsline_equals_1": haar_corr[("sixerline432", "dsline432")] == 1,
        "haar_corr_pairs351_int135": haar_corr[("int135", "pairs351")],
        "uniform_q2_means_known": uniform_q2 == {
            "lines27": "16/9", "ds36": "13/9", "tri45": "9/4", "sixers72": "11/6",
            "int135": "13/4", "skew216": "28/9",
            "pairs351": "229/36", "flags135": "13/4",
            "sixerline432": "91/18", "dsline432": "91/18"},
    }
    checks["all_haar_correlations_positive"] = min_corr > 0
    checks["haar_min_correlation_positive"] = min_corr

    out = {
        "title": "Configuration point statistics and covariance structure for 10 natural W(E6)-sets",
        "formula": "E[X_S X_T] = sum_C |C| P_C(q) pi_S(C) pi_T(C) / (51840 q^4); "
                   "Cov = E[X_S X_T] - E[X_S]E[X_T]",
        "schemes": schemes,
        "sizes": sizes,
        "single": single,
        "cross_moments": pairs,
        "covariance_pairs": cov_pairs,
        "haar_covariance": {"%s|%s" % k: str(v) for k, v in haar_cov.items()},
        "haar_correlation": {"%s|%s" % k: str(v) for k, v in haar_corr.items()},
        "uniform_over_iso_class_means_q2": uniform_q2,
        "closed_means": exp_means,
        "q_values_checked": QS,
        "mismatches": mismatches,
        "q2_mismatches": q2_mism,
        "checks": checks,
    }
    with open(os.path.join(OUT, "config_stats_10sets.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("means:")
    for n in schemes:
        print("  %-14s %s  (uniform q2 %s)" % (
            n, single[n]["mean_coeffs"], uniform_q2[n]))
    print("min Haar correlation:", min_corr)
    print("Haar correlation matrix:")
    print(" " * 15 + " ".join("%5s" % s[:5] for s in schemes))
    pos = {n: i for i, n in enumerate(schemes)}

    def corr_of(a, b):
        return haar_corr[(a, b)] if pos[a] <= pos[b] else haar_corr[(b, a)]

    for a in schemes:
        print("%-14s" % a + " ".join(
            "%5.2f" % float(corr_of(a, b)) for b in schemes))
    print("mismatches:", len(mismatches), "q2:", len(q2_mism))
    print("checks:", {k: v for k, v in checks.items()
                      if k not in ("haar_corr_pairs351_int135",)})
    assert all(v is not False for v in checks.values())
    assert mismatches == [] and q2_mism == []
    return out


if __name__ == "__main__":
    main()
