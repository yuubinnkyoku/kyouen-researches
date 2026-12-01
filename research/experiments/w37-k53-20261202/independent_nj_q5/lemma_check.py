"""Exact (rational-arithmetic) verification of the two linear-algebra lemmas used
in SUMMARY.md.  Writes lemma_check.json.
"""
import itertools
import json
import os
from fractions import Fraction
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
Q = 5


def main():
    bad = 0
    for m in range(1, 61):
        for x in range(0, 2 * m + 1):
            y = x - m
            lhs = Fraction(comb(x, 3) + comb(2 * m - x, 3))
            rhs = Fraction((m - 1) * y * y) + Fraction(m * (m - 1) * (m - 2), 3)
            if lhs != rhs:
                bad += 1
    dep = all(-5 * (2 * a + 2 * b + 2 * c + d) + 2 * (15 * a + 10 * b + 7 * c + 3 * d)
              == 20 * a + 10 * b + 4 * c + d
              for a, b, c, d in itertools.product(range(40), repeat=4))
    out = dict(
        identity_C3=dict(
            statement="C(x,3)+C(2m-x,3) = (m-1)(x-m)^2 + m(m-1)(m-2)/3",
            scope="m = 1..60, x = 0..2m (exact rational arithmetic)",
            mismatches=bad,
            result="PASS" if bad == 0 else "FAIL"),
        lattice_dependence=dict(
            statement="(20,10,4,1) = -5*(2,2,2,1) + 2*(15,10,7,3)  => M_3 is a "
                      "linear combination of M_0 and M_2 for q=5",
            scope="all (n_0,n_1,n_2,n_3) in [0,39]^4",
            result="PASS" if dep else "FAIL"),
    )
    with open(os.path.join(HERE, "lemma_check.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
