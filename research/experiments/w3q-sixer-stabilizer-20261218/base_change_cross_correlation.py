"""Base-change cross-scheme correlations E[pi_S(C) pi_T(C^d)] (K3074).

Extends K3073 (same-scheme autocorrelation) to all ordered pairs (S,T) of the 10
natural W(E6)-sets for d=2..12:

  A_d(S,T;q) = E[pi_S(C) pi_T(C^d)]
             = sum_C |C| P_C(q) pi_S(C) pi_T(C^d) / (51840 q^4),
  M_d(T;q)   = E[pi_T(C^d)],  m1(S)=E[pi_S],
  Cov_d(S,T) = A_d(S,T) - m1(S) M_d(T),
  corr_d(S,T) = Cov_d / sqrt(Var(pi_S(C)) * Var(pi_T(C^d))).

Haar limit (u=0) and full u=0..4 coefficient arrays for all 1100 ordered pairs
(11 d values x 100 pairs) plus the sign census of correlations.  d=7,11 have
pi_T(C^d)=pi_T(C), so corr_d(S,T) must reproduce the K3070 Haar cross-correlation.

Writes output/base_change_cross_correlation.json.
"""
import json
import math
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
    k3070 = load("config_stats_10sets.json")

    def pi(name, c):
        return sum(1 for x in ct[name][c] if x == 1)

    def pid(name, c, d):
        return sum(m for m in ct[name][c] if d % m == 0)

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

    # Haar means / variances (d=1 and d-dependent)
    m1 = {S: haar({c: pi(S, c) for c in labels}) for S in schemes}
    v1 = {S: haar({c: pi(S, c) ** 2 for c in labels}) - m1[S] ** 2
          for S in schemes}

    per_d = {}
    mismatches = []
    q2_mism = []
    neg_count = {}
    top_neg = []
    d7_ok = True
    for d in DS:
        pidT = {T: {c: pid(T, c, d) for c in labels} for T in schemes}
        md = {T: haar(pidT[T]) for T in schemes}
        vd = {T: haar({c: pidT[T][c] ** 2 for c in labels}) - md[T] ** 2
              for T in schemes}
        corr = {}
        cov = {}
        coeff_map = {}
        for S in schemes:
            for T in schemes:
                w = {c: pi(S, c) * pidT[T][c] for c in labels}
                co = coeffs(w)
                coeff_map["%s|%s" % (S, T)] = [str(x) for x in co]
                A = co[0]
                cv = A - m1[S] * md[T]
                cov["%s|%s" % (S, T)] = str(cv)
                cr = float(cv) / float(v1[S] * vd[T]) ** 0.5 if v1[S] > 0 and vd[T] > 0 else None
                corr["%s|%s" % (S, T)] = cr
                if cv < 0:
                    neg_count[d] = neg_count.get(d, 0) + 1
                    top_neg.append([d, S, T, cr, str(cv)])
                # direct 24q coefficient check (sample every pair but cheap)
                for q in QS:
                    if E_direct(w, q) != sum(co[k] / q ** k for k in range(5)):
                        mismatches.append([d, S, T, q])
                # q=2 orbit weighted
                v = Fraction(sum(o["size"] * w[o["class"]] for o in iso["orbits"]),
                             iso["n_forms"])
                if v != E_direct(w, 2):
                    q2_mism.append([d, S, T])
        # d=7,11 must reproduce K3070 Haar cross correlations
        if d in (7, 11):
            kc = k3070["haar_correlation"]
            for S in schemes:
                for T in schemes:
                    # K3070 stores upper-triangle key
                    key = "%s|%s" % (S, T)
                    if key in kc:
                        target = float(kc[key])
                    else:
                        target = float(kc["%s|%s" % (T, S)])
                    if abs(corr[key] - target) > 1e-12:
                        d7_ok = False
        per_d[str(d)] = {
            "correlation": corr,
            "haar_covariance": cov,
            "cross_coeffs": coeff_map,
        }
    top_neg.sort(key=lambda z: z[3])
    checks = {
        "all_100_ordered_pairs_per_d": all(
            len(per_d[str(d)]["correlation"]) == 100 for d in DS),
        "negative_cases_only_d5_d9_d10": sorted(neg_count) == [5, 9, 10],
        "negative_counts_by_d": neg_count,
        "negative_total_93": sum(neg_count.values()) == 93,
        "d7_d11_corr_equals_K3070_haar_corr": d7_ok,
        "all_coeff_formula_direct_24q": mismatches == [],
        "q2_orbit_weighted_matches": q2_mism == [],
    }
    out = {
        "title": "Base-change cross-scheme correlations E[pi_S(C) pi_T(C^d)] for 10 W(E6)-sets",
        "formula": "A_d(S,T)=E[pi_S(C)pi_T(C^d)], Cov=A-m1(S)*M_d(T), corr=...",
        "schemes": schemes,
        "d_values": DS,
        "per_d": per_d,
        "negative_counts_by_d": neg_count,
        "top_negative_cases": top_neg[:30],
        "q_values_checked": QS,
        "mismatches": mismatches,
        "q2_mismatches": q2_mism,
        "checks": checks,
    }
    with open(os.path.join(OUT, "base_change_cross_correlation.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("negative counts by d:", neg_count)
    print("top negative cases:")
    for row in top_neg[:20]:
        print("  d=%d %-13s -> %-13s corr=%.4f cov=%s" % tuple(row))
    print("mismatches", len(mismatches), "q2", len(q2_mism))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
