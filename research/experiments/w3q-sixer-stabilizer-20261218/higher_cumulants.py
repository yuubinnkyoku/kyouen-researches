"""Higher cumulants of configuration point counts: positivity census (K3121).

For X_S = pi_S(C) (10 natural sets, 25 classes) with Haar weights |C|/|W| and
q=2 weights |C|P_C(2)/(16|W|), we compute

  * univariate moments m1..m4 and cumulants kappa3, kappa4 for every S;
  * all 220 mixed third cumulants
        kappa(X_S,X_T,X_U) = E[XYZ] - E[X]E[YZ] - E[Y]E[XZ] - E[Z]E[XY]
                              + 2 E[X]E[Y]E[Z]
    for multisets S<=T<=U of the 10 schemes.

Result: all single kappa3, kappa4 and all 220 mixed third cumulants are
STRICTLY POSITIVE at both Haar and q=2 (no zeros, no negatives).

Writes output/higher_cumulants.json.
"""
import itertools
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    W = 51840
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]

    def pi(S, c):
        return sum(1 for x in ct[S][c] if x == 1)

    def P(c, q):
        a, b, cc, d = pc[c]["abcd"]
        return q ** 4 + a * q ** 3 + b * q ** 2 + cc * q + d

    weights = {
        "Haar": {c: Fraction(pc[c]["size"], W) for c in labels},
        "q2": {c: Fraction(pc[c]["size"] * P(c, 2), W * 16) for c in labels},
    }

    singles = {}
    mixed = {}
    for reg, w in weights.items():
        def h(f):
            return sum(w[c] * f(c) for c in labels)

        sm = {}
        for S in schemes:
            m1 = h(lambda c, S=S: pi(S, c))
            m2 = h(lambda c, S=S: pi(S, c) ** 2)
            m3 = h(lambda c, S=S: pi(S, c) ** 3)
            m4 = h(lambda c, S=S: pi(S, c) ** 4)
            k3 = m3 - 3 * m1 * m2 + 2 * m1 ** 3
            k4 = m4 - 4 * m1 * m3 - 3 * m2 * m2 + 12 * m1 * m1 * m2 \
                - 6 * m1 ** 4
            sm[S] = {"m1": str(m1), "m2": str(m2), "m3": str(m3),
                     "m4": str(m4), "kappa3": str(k3), "kappa4": str(k4)}
        singles[reg] = sm

        m1s = {S: h(lambda c, S=S: pi(S, c)) for S in schemes}
        m2s = {}
        for S, T in itertools.combinations_with_replacement(schemes, 2):
            m2s[(S, T)] = h(lambda c, S=S, T=T: pi(S, c) * pi(T, c))
        mm = {}
        for S, T, U in itertools.combinations_with_replacement(schemes, 3):
            exyz = h(lambda c, S=S, T=T, U=U:
                     pi(S, c) * pi(T, c) * pi(U, c))
            k = exyz - (m1s[S] * m2s[(T, U)] + m1s[T] * m2s[(S, U)]
                        + m1s[U] * m2s[(S, T)]) \
                + 2 * m1s[S] * m1s[T] * m1s[U]
            mm["|".join((S, T, U))] = str(k)
        mixed[reg] = mm

    exp_k3 = {"lines27": "8", "ds36": "9", "tri45": "10", "sixers72": "42",
              "int135": "151", "skew216": "446", "pairs351": "2076",
              "flags135": "151", "sixerline432": "2990",
              "dsline432": "2990"}
    exp_k4 = {"lines27": "59", "ds36": "91", "tri45": "133",
              "sixers72": "1104", "int135": "9249", "skew216": "54464",
              "pairs351": "392273", "flags135": "9249",
              "sixerline432": "811530", "dsline432": "811530"}
    checks = {
        "Haar_kappa3_expected": all(singles["Haar"][S]["kappa3"]
                                    == exp_k3[S] for S in schemes),
        "Haar_kappa4_expected": all(singles["Haar"][S]["kappa4"]
                                    == exp_k4[S] for S in schemes),
        "single_kappa3_kappa4_positive_both": all(
            Fraction(singles[reg][S][k]) > 0
            for reg in ("Haar", "q2") for S in schemes
            for k in ("kappa3", "kappa4")),
        "mixed_third_220_all_positive_Haar": all(
            Fraction(v) > 0 for v in mixed["Haar"].values()),
        "mixed_third_220_all_positive_q2": all(
            Fraction(v) > 0 for v in mixed["q2"].values()),
        "mixed_counts_220": (len(mixed["Haar"]) == 220
                             and len(mixed["q2"]) == 220),
        "symmetries": (
            all(singles["Haar"]["flags135"] == singles["Haar"]["int135"]
                for _ in [0])
            and mixed["Haar"]["int135|int135|flags135"]
                == mixed["Haar"]["int135|int135|int135"]),
    }
    out = {
        "title": "Higher cumulants of configuration point counts: positivity census",
        "singles": singles,
        "mixed_third_cumulants": mixed,
        "checks": checks,
    }
    with open(os.path.join(OUT, "higher_cumulants.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for reg in ("Haar", "q2"):
        vals = [Fraction(v) for v in mixed[reg].values()]
        print(reg, "single k3/k4 positive", all(
            Fraction(singles[reg][S][k]) > 0 for S in schemes
            for k in ("kappa3", "kappa4")),
            "mixed pos", sum(1 for v in vals if v > 0),
            "min", float(min(vals)), "max", float(max(vals)))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
