"""Character orthogonality check for the trace t: t = 1 + chi_refl (K3022).

The trace t of a Frobenius class (with #X(F_q) = q^2+1+q*t) is a class function
on W(E6) (25 classes, sizes in field_spectrum.json).  The orthogonality
relations of irreducible characters give:

    <t, 1> = (1/|W|) sum_C |C| t(C)      = 51840/51840 = 1
    <t, t> = (1/|W|) sum_C |C| t(C)^2    = 103680/51840 = 2

Hence chi := t - 1 satisfies <chi, 1> = 0 and <chi, chi> = 1, and
chi(1) = t(C1) - 1 = 7 - 1 = 6: chi is an irreducible character of degree 6.
W(E6) has (up to sign twist) one 6-dimensional irreducible character, the
reflection representation.  On the reflection class C16 (size 36, order 2)
t = 5 -> chi = 4, the trace of a reflection in the 6-dim reflection
representation (eigenvalues 1^5, -1), so chi is the reflection character
(not its sign twist, which would be -4).

Writes output/trace_character_check.json.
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
    sizes = {r["short_label"]: r["size"] for r in pc}
    tr = {r["short_label"]: r["trace"] for r in pc}
    chi = {k: tr[k] - 1 for k in tr}

    sum1 = sum(sizes[k] * tr[k] for k in tr)
    sum2 = sum(sizes[k] * tr[k] ** 2 for k in tr)
    chi1 = sum(sizes[k] * chi[k] for k in chi)
    chi2 = sum(sizes[k] * chi[k] ** 2 for k in chi)

    inner_t1 = Fraction(sum1, W)
    inner_tt = Fraction(sum2, W)
    inner_chi1 = Fraction(chi1, W)
    inner_chichi = Fraction(chi2, W)

    # reflection class: size 36 (C16), order 2
    refl_classes = [k for k in sizes if sizes[k] == 36]
    refl = refl_classes[0] if len(refl_classes) == 1 else None

    checks = {
        "sum_absC_t_equals_W": sum1 == W,
        "sum_absC_t2_equals_2W": sum2 == 2 * W,
        "inner_t_1_equals_1": inner_t1 == 1,
        "inner_t_t_equals_2": inner_tt == 2,
        "chi_orthogonal_to_trivial": inner_chi1 == 0,
        "chi_norm_1_irreducible": inner_chichi == 1,
        "chi_degree_6": chi["C1"] == 6,
        "unique_reflection_class_size36": refl is not None,
        "chi_on_reflection_equals_4": refl is not None and chi[refl] == 4,
    }
    out = {
        "W": W,
        "sum_absC_t": sum1,
        "sum_absC_t2": sum2,
        "inner_t_1": str(inner_t1),
        "inner_t_t": str(inner_tt),
        "inner_chi_1": str(inner_chi1),
        "inner_chi_chi": str(inner_chichi),
        "chi_degree": chi["C1"],
        "reflection_class": refl,
        "chi_on_reflection": chi[refl] if refl else None,
        "trace_values": tr,
        "checks": checks,
    }
    with open(os.path.join(OUT, "trace_character_check.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("sum|C|t =", sum1, "sum|C|t^2 =", sum2)
    print("inner:", inner_t1, inner_tt, inner_chi1, inner_chichi,
          "chi degree", chi["C1"], "reflection", refl, chi.get(refl))
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
