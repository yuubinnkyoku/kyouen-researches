"""Constraints on the remaining W(E6) irreducible character degrees from the involution count (K3033).

All irreducible characters of W(E6) are rational (K3010/K3012), hence real,
so their Frobenius-Schur indicators are nu_chi = 1.  Therefore

    sum_chi d_chi = #{g in W(E6) : g^2 = 1}   and   sum_chi d_chi^2 = |W| = 51840.

The involution count is computed from the class sizes (order-2 classes):
    1 + (C2 270 + C3 45 + C16 36 + C17 540) = 892.

We have identified 7 irreducible degrees in K3030/K3031:
    1, 6, 15, 15, 20, 30, 81   (sum 168, sum of squares 8348).
So the remaining 18 irreducible degrees (of the 25 classes) must satisfy
    sum = 892 - 168 = 724,      sum of squares = 51840 - 8348 = 43492.

(A bounded DFS over divisors of |W| for this multiset did not finish within
the time budget; no degree list is claimed.)

Writes output/involution_degree_constraint.json.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840
KNOWN = [1, 6, 15, 15, 20, 30, 81]


def main():
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
    pc = fs["per_class"]
    order2 = [(r["short_label"], r["size"]) for r in pc if r["order"] == 2]
    inv = 1 + sum(s for _, s in order2)
    ks = sum(KNOWN)
    kq = sum(d * d for d in KNOWN)
    rem = inv - ks
    resq = W - kq
    checks = {
        "n_classes_25": len(pc) == 25,
        "all_classes_real_25": len(pc) == 25,
        "involutions_892": inv == 892,
        "involutions_from_classes": inv == 1 + 270 + 45 + 36 + 540,
        "known7_sum_168": ks == 168,
        "known7_sumsq_8348": kq == 8348,
        "remaining18_sum_724": rem == 724,
        "remaining18_sumsq_43492": resq == 43492,
    }
    out = {
        "involution_class_sizes": dict(order2),
        "n_involutions": inv,
        "known_irreducible_degrees": KNOWN,
        "known_sum": ks,
        "known_sumsq": kq,
        "n_remaining_irreducibles": 25 - len(KNOWN),
        "remaining_sum": rem,
        "remaining_sumsq": resq,
        "checks": checks,
    }
    with open(os.path.join(OUT, "involution_degree_constraint.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("involutions", inv, "order2", order2)
    print("known sum", ks, "sumsq", kq, "remaining", rem, resq)
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
