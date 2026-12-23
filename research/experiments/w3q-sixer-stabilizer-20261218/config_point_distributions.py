"""Exact distributions of configuration point counts over all F_q-forms (K3079).

For each natural W(E6)-set S and each possible value k of X_S=pi_S(Frobenius),
the probability over all smooth cubic surfaces over F_q is a polynomial in u=1/q:

    P(X_S = k; q) = sum_{C: pi_S(C)=k} |C| P_C(q) / (51840 q^4)
                  = sum_{j=0}^4 c_j(k) u^j.

We compute all these exact coefficient arrays for the 10 schemes, the Haar
distribution (c_0), the q=2 distribution (and compare with the 36-orbit census),
moments E[X^k] (k=1..4), P(X=0) polynomials, and total-variation distances to Haar
at 24 q values.

Writes output/config_point_distributions.json.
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
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]
    iso = load("f2_isomorphism_classes.json")
    k3070 = load("config_stats_10sets.json")

    def pi(name, c):
        return sum(1 for x in ct[name][c] if x == 1)

    def Pcoeff_terms(c):
        a, b, cc, dd = pc[c]["abcd"]
        return [1, a, b, cc, dd]

    per = {}
    mismatches = []
    q2_mism = []
    tv = {}
    for S in schemes:
        vals = sorted(set(pi(S, c) for c in labels))
        dist = {}
        for k in vals:
            co = [Fraction(0)] * 5
            for c in labels:
                if pi(S, c) == k:
                    wt = Fraction(pc[c]["size"], W)
                    for j, x in enumerate(Pcoeff_terms(c)):
                        co[j] += wt * x
            dist[k] = co
        # sum over k = 1
        for j in range(5):
            if sum(dist[k][j] for k in vals) != (1 if j == 0 else 0):
                mismatches.append([S, "sum", j])
        # nonnegativity & 24q check
        for q in QS:
            for k in vals:
                p = sum(dist[k][j] / q ** j for j in range(5))
                if p < 0:
                    mismatches.append([S, "negative", k, q])
            if sum(sum(dist[k][j] / q ** j for j in range(5)) for k in vals) != 1:
                mismatches.append([S, "sumq", q])
        # q=2 distribution and orbit-weighted comparison
        q2 = {k: sum(dist[k][j] / 2 ** j for j in range(5)) for k in vals}
        for k in vals:
            direct = Fraction(sum(o["size"] for o in iso["orbits"]
                                  if pi(S, o["class"]) == k), iso["n_forms"])
            if direct != q2[k]:
                q2_mism.append([S, k])
        # Haar & q2 moments up to 4
        def mom(distdict, power, q=None):
            tot = Fraction(0)
            for k, v in distdict.items():
                p = v if q is None else sum(v[j] / q ** j for j in range(5))
                tot += Fraction(k) ** power * p
            return tot

        haar = {k: dist[k][0] for k in vals}
        haar_m = [mom(haar, r) for r in range(1, 5)]
        q2_m = [mom(q2, r, None) for r in range(1, 5)]
        # compare k=1,2 moments to K3070
        if haar_m[0] != Fraction(k3070["single"][S]["haar_mean"]) or \
                haar_m[1] != Fraction(k3070["single"][S]["haar_second_moment"]):
            mismatches.append([S, "haar moments vs K3070"])
        # total variation to Haar at 24 q
        tv[S] = {}
        for q in QS:
            t = Fraction(0)
            for k in vals:
                p = sum(dist[k][j] / q ** j for j in range(5))
                t += abs(p - haar[k])
            tv[S][str(q)] = str(t / 2)
        per[S] = {
            "values": vals,
            "support_size": len(vals),
            "distribution_coeffs": {str(k): [str(x) for x in dist[k]] for k in vals},
            "haar_probabilities": {str(k): str(haar[k]) for k in vals},
            "q2_probabilities": {str(k): str(q2[k]) for k in vals},
            "zero_prob_coeffs": [str(x) for x in dist.get(0, [Fraction(0)] * 5)],
            "haar_moments_1_to_4": [str(x) for x in haar_m],
            "q2_moments_1_to_4": [str(x) for x in q2_m],
            "tv_to_haar": tv[S],
        }

    # checks / compact summaries
    checks = {
        "distributions_sum_to_1_coeffwise": mismatches == [],
        "q2_distribution_matches_36_orbit_census": q2_mism == [],
        "zero_prob_q2_minus_haar": {
            S: str(Fraction(per[S]["q2_probabilities"]["0"])
                   - Fraction(per[S]["haar_probabilities"]["0"]))
            for S in schemes},
        "support_sizes": {S: per[S]["support_size"] for S in schemes},
        "haar_zero_probabilities": {S: per[S]["haar_probabilities"].get("0", "0")
                                    for S in schemes},
        "q2_zero_probabilities": {S: per[S]["q2_probabilities"].get("0", "0")
                                  for S in schemes},
        "max_tv_at_q2": sorted([(S, float(Fraction(per[S]["tv_to_haar"]["2"])))
                                for S in schemes],
                               key=lambda x: -x[1])[:3],
    }
    out = {
        "title": "Exact distributions of configuration point counts over all F_q-forms",
        "formula": "P(X_S=k;q)=sum_{C:pi_S(C)=k}|C|P_C(q)/(51840 q^4)",
        "schemes": schemes,
        "q_values": QS,
        "per_scheme": per,
        "mismatches": mismatches,
        "q2_mismatches": q2_mism,
        "checks": checks,
    }
    with open(os.path.join(OUT, "config_point_distributions.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("scheme support | P0(q2) P0(Haar) | TV(q2) TV(q4) TV(q8) TV(q128) | m3H m4H")
    for S in schemes:
        p = per[S]
        ha = Fraction(p["haar_probabilities"].get("0", "0"))
        q2z = Fraction(p["q2_probabilities"].get("0", "0"))
        print("%-14s %2d | %8s %8s | %7.4f %7.4f %7.4f %8.4f | %s %s" % (
            S, p["support_size"], q2z, ha,
            float(Fraction(p["tv_to_haar"]["2"])),
            float(Fraction(p["tv_to_haar"]["4"])),
            float(Fraction(p["tv_to_haar"]["8"])),
            float(Fraction(p["tv_to_haar"]["128"])),
            p["haar_moments_1_to_4"][2], p["haar_moments_1_to_4"][3]))
    print("mismatches", len(mismatches), "q2_mism", len(q2_mism))
    print("checks:", {k: (v if k not in ("support_sizes", "haar_zero_probabilities",
                                         "q2_zero_probabilities", "max_tv_at_q2")
                          else "...") for k, v in checks.items()})
    assert mismatches == [] and q2_mism == []
    assert checks["distributions_sum_to_1_coeffwise"]
    assert checks["q2_distribution_matches_36_orbit_census"]
    return out


if __name__ == "__main__":
    main()
