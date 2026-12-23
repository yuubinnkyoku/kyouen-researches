"""Correction: chi_k(g)=chi(g^k) for k>=2 are VIRTUAL characters, not characters (K3029).

In K3023 chi_k was defined as chi_k(g) = chi_refl(g^k) = t_prefix[k-1] - 1 and
its "norm" computed (1,3,4,8 for k=1..4).  K3023's limits remark that
"chi_2 has norm 3 -> sum of 3 irreducibles" is WRONG: chi_2 is not an actual
character.

Evidence (computed here):
  - chi_2(1) = 6,
  - <chi_2, 1> = 1 and <chi_2, chi_20> = 1 (K3024/K3028 inner products),
  - 1 + 20 = 21 > 6: an actual character of degree 6 cannot contain both the
    trivial character and chi_20 (degree 20).
  - chi_2 has negative values: -2, -3, -1 at 4 classes (values list below);
    an actual character is nonnegative at the identity but may be negative on
    other classes, so the degree argument is the decisive one.
Chi_2 is the Adams-operation class function psi^2(chi); psi^k(chi) are virtual
characters in general.  The inner products in K3024/K3028 are inner products
of class functions; they must not be read as multiplicities of irreducibles
with nonnegative integers.

Writes output/chi_k_virtual_correction.json.
"""
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840


def main():
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
    pc = fs["per_class"]

    def chi2(r):
        return r["t_prefix"][1] - 1

    def chi3(r):
        return r["t_prefix"][2] - 1

    def chi4(r):
        return r["t_prefix"][3] - 1

    def chi20(r):
        return r["cycle_type_27"].count(1) - r["trace"]

    def ip(g, h):
        return Fraction(sum(r["size"] * g(r) * h(r) for r in pc), W)

    one = lambda r: 1
    v2 = [chi2(r) for r in pc]
    v3 = [chi3(r) for r in pc]
    v4 = [chi4(r) for r in pc]
    neg2 = [(pc[i]["short_label"], v2[i]) for i in range(len(pc)) if v2[i] < 0]
    checks = {
        "chi2_degree_6": chi2(pc[0]) == 6,
        "chi2_inner_1_1": ip(chi2, one) == 1,
        "chi2_inner_chi20_1": ip(chi2, chi20) == 1,
        "degree_obstruction_1_plus_20_gt_6": 1 + 20 > 6,
        "chi2_has_negative_values": len(neg2) > 0,
        "chi3_degree_6_and_has_negative_values": chi3(pc[0]) == 6 and any(v < 0 for v in v3),
        "chi4_degree_6_and_has_negative_values": chi4(pc[0]) == 6 and any(v < 0 for v in v4),
    }
    out = {
        "statement": "chi_k(g)=chi_refl(g^k) (k>=2) are virtual (Adams) class functions, "
                     "not actual characters; K3023's 'chi_2 = sum of 3 irreducibles' is retracted.",
        "chi2_values": v2,
        "chi3_values": v3,
        "chi4_values": v4,
        "chi2_negative_classes": neg2,
        "chi2_degree": chi2(pc[0]),
        "inner_chi2_1": str(ip(chi2, one)),
        "inner_chi2_chi20": str(ip(chi2, chi20)),
        "obstruction": "1 + 20 = 21 > 6",
        "checks": checks,
    }
    with open(os.path.join(OUT, "chi_k_virtual_correction.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("chi2", v2)
    print("neg classes", neg2, "degree", chi2(pc[0]),
          "inner1", ip(chi2, one), "inner20", ip(chi2, chi20))
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
