"""t_prefix = trace(g^k): verification and Frobenius-Schur indicators (K3023).

field_spectrum.json has for every W(E6) class a list t_prefix = [t(g), t(g^2),
t(g^3), t(g^4)] where t is the trace of the 7-dimensional representation
1 + reflection (K3022).  This script:

  1. checks the semantics: t_prefix[k-1] = trace(class(g^k)) using the class
     power maps (class_power_map.json: power["2"], ["3"], ["4"]);
  2. with chi(g) = t(g) - 1 (reflection character, K3022) and
     chi_k(g) = chi(g^k) = t_prefix[k-1] - 1, computes the inner products:
       <chi_1,chi_1>=1, <chi_2,chi_2>=3, <chi_3,chi_3>=4, <chi_4,chi_4>=8,
       <chi_1,chi_2>=0,
     and the Frobenius-Schur indicator
       nu(chi) = (1/|W|) sum_C |C| chi(g^2) = 1  (chi is a real character).

Writes output/trace_power_character_check.json.
"""
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840


def main():
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
    pc = {r["short_label"]: r for r in fs["per_class"]}
    pm = json.load(open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8"))
    power = pm["power"]

    # 1. semantics: t_prefix[k-1] = trace of class(g^k)
    sem = {}
    for k in (2, 3, 4):
        mism = 0
        for c in pc:
            tgt = power[str(k)][c]
            if pc[c]["t_prefix"][k - 1] != pc[tgt]["trace"]:
                mism += 1
        sem[k] = mism == 0

    # 2. chi_k = chi(g^k) inner products
    def chi(c, k):
        return pc[c]["t_prefix"][k - 1] - 1

    norms = {k: Fraction(sum(pc[c]["size"] * chi(c, k) ** 2 for c in pc), W)
             for k in (1, 2, 3, 4)}
    ip12 = Fraction(sum(pc[c]["size"] * chi(c, 1) * chi(c, 2) for c in pc), W)
    nu = Fraction(sum(pc[c]["size"] * chi(c, 2) for c in pc), W)

    checks = {
        "t_prefix2_equals_trace_of_square": sem[2],
        "t_prefix3_equals_trace_of_cube": sem[3],
        "t_prefix4_equals_trace_of_fourth": sem[4],
        "norm_chi1_1": norms[1] == 1,
        "norm_chi2_3": norms[2] == 3,
        "norm_chi3_4": norms[3] == 4,
        "norm_chi4_8": norms[4] == 8,
        "inner_chi1_chi2_0": ip12 == 0,
        "frobenius_schur_indicator_1": nu == 1,
    }
    out = {
        "t_prefix_semantics": {str(k): sem[k] for k in sem},
        "norms": {str(k): str(norms[k]) for k in norms},
        "inner_chi1_chi2": str(ip12),
        "frobenius_schur_nu": str(nu),
        "checks": checks,
    }
    with open(os.path.join(OUT, "trace_power_character_check.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("semantics:", sem, "norms:", {k: str(v) for k, v in norms.items()},
          "ip12", ip12, "nu", nu)
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
