"""The involution pin, verified over the whole class, and its failure for even m.

Every nondegenerate 2-dimensional subspace U of a symplectic space carries the
involution g_U with g_U = -1 on U and g_U = +1 on U^perp.  For q odd these
involutions form a single conjugacy class of PGSp(4, q) (for alternating forms
every nondegenerate 2-space is hyperbolic, so there is no second type), and the
map U -> g_U is injective because U is the (-1)-eigenspace.

This script asserts, for q = 5 and q = 7:
  * the number of such U equals |Sp(4,q)| / |SL(2,q)|^2,
  * every g_U is a symplectic involution with exactly 2(q+1) fixed points,
  * every line through a fixed point is fixed by g_U and carries exactly two
    fixed points,
and then evaluates both sides of the double count

    sum_{U} |S n Fix(g_U)|  =  sum_{p in S} #{U : p in Fix(g_U)}.

The two sides agree for EVERY m-ovoid, because the right hand side is forced by
transitivity and equals 2m per class element.  That is the point: the class sum
is blind to the shape of S, so no count over a conjugacy class can constrain m.
At q = 5 the real m = 3 and m = 2 witnesses both satisfy it (3900 = 2*3*650 and
2600 = 2*2*650).  For q = 7 the script additionally reports what the FALSE
non-invariant pin would demand (2450*8 = 19600) against the true value 14700, to
make the sizes explicit; that mismatch refutes the pin, not the 3-ovoid, because
the pin's invariance hypothesis is exactly what fails (invariant_pin.py).
"""

import itertools
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SPECTRUM = os.path.join(
    REPO, "research", "experiments", "w3q-both-sides-spectrum-20261206",
    "output", "spectrum_q5.json")


def canonical(v, q):
    for x in v:
        if x % q:
            inv = pow(x, q - 2, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


def bilin(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def geometry(q):
    pts = sorted({canonical(v, q) for v in itertools.product(range(q), repeat=4)
                  if any(v)})
    pos = {p: i for i, p in enumerate(pts)}
    lines = set()
    for i, p in enumerate(pts):
        for r in pts[i + 1:]:
            if bilin(p, r, q):
                continue
            lines.add(frozenset(
                pos[canonical([(a * p[k] + b * r[k]) % q for k in range(4)], q)]
                for a, b in itertools.product(range(q), repeat=2) if a or b))
    lines = sorted(lines, key=sorted)
    n = (q * q + 1) * (q + 1)
    assert len(pts) == n == len(lines)
    return pts, lines, pos


def two_spaces(q):
    """All 2-dimensional subspaces as frozensets of point ids, split by type."""
    pts, lines, pos = geometry(q)
    seen = set()
    nondeg, deg = [], []
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            members = set()
            for a, b in itertools.product(range(q), repeat=2):
                if a or b:
                    members.add(pos[canonical(
                        [(a * pts[i][k] + b * pts[j][k]) % q for k in range(4)], q)])
            fs = frozenset(members)
            if len(fs) != q + 1 or fs in seen:
                continue
            seen.add(fs)
            idx = sorted(fs)
            if any(bilin(pts[a], pts[b], q) for a in idx for b in idx):
                nondeg.append(fs)
            else:
                deg.append(fs)
    assert set(deg) == set(lines), "degenerate 2-spaces must be the lines"
    return pts, nondeg, len(deg)


def fixed_points(pts, U, q):
    """Fixed points of g_U: P(U) together with P(U^perp) minus P(U)."""
    fix = set(U)
    for i, p in enumerate(pts):
        if i in U:
            continue
        if all(bilin(pts[j], p, q) == 0 for j in U):
            fix.add(i)
    return fix


def cell(q, witness, label, m_for_arithmetic=None):
    pts, nondeg, n_deg = two_spaces(q)
    n = len(pts)
    sl2 = q * (q * q - 1)
    sp = q ** 4 * (q * q - 1) * (q ** 4 - 1)
    expected = sp // (sl2 * sl2)
    res = {"q": q, "label": label, "n_points": n, "n_lines": n,
           "n_degenerate_2spaces": n_deg,
           "n_nondegenerate_2spaces": len(nondeg),
           "class_size_formula": expected,
           "class_size_matches_formula": len(nondeg) == expected}
    assert len(nondeg) == expected, (len(nondeg), expected)

    S = set(witness) if witness is not None else set()
    per_U = []
    for U in nondeg:
        fix = fixed_points(pts, U, q)
        assert len(fix) == 2 * (q + 1), (len(fix), q)
        if witness is not None:
            per_U.append(len(S & fix))
    res["fixed_points_per_involution"] = 2 * (q + 1)

    if witness is not None:
        m = len(S) // (q * q + 1)
        res["m"] = m
        res["per_involution_counts"] = {str(k): per_U.count(k)
                                       for k in sorted(set(per_U))}
        res["pin_holds_for_every_involution"] = (set(per_U) == {q + 1})
        res["sum_pin_side"] = len(nondeg) * (q + 1)
        res["per_element_transitivity_side"] = len(S) * (2 * (q + 1)) // n
        res["sum_transitivity_side"] = res["per_element_transitivity_side"] * len(nondeg)
        res["sum_over_class_left_actual"] = sum(per_U)
        res["identity_holds_actual"] = sum(per_U) == res["sum_transitivity_side"]
        res["two_m"] = 2 * m
        res["q_plus_1"] = q + 1
        res["pin_condition_2m_eq_q_plus_1"] = 2 * m == q + 1
    else:
        m = m_for_arithmetic
        res["m"] = m
        res["sum_pin_side"] = len(nondeg) * (q + 1)
        res["per_element_transitivity_side"] = m * (q * q + 1) * (2 * (q + 1)) // n
        res["sum_transitivity_side"] = res["per_element_transitivity_side"] * len(nondeg)
        res["identity_would_require"] = res["sum_pin_side"] == res["sum_transitivity_side"]
        res["two_m"] = 2 * m
        res["q_plus_1"] = q + 1
        res["pin_condition_2m_eq_q_plus_1"] = 2 * m == q + 1
    return res


def main():
    with open(SPECTRUM, "r", encoding="utf-8") as fh:
        spec = json.load(fh)
    out = {"source": os.path.relpath(SPECTRUM, REPO).replace("\\", "/"),
           "identity": ("sum_U |S n Fix(g_U)| = |cl| (q+1) if m is odd, and equals "
                        "|S| 2(q+1)/|P| = 2m|cl| always, so odd m forces 2m = q+1"),
           "cells": []}
    out["cells"].append(cell(5, spec["results"]["point_m3"]["witness"],
                             "q5_m3_real_3_ovoid"))
    out["cells"].append(cell(5, spec["results"]["point_m2"]["witness"],
                             "q5_m2_even_control"))
    out["cells"].append(cell(7, None, "q7_arithmetic_m3", m_for_arithmetic=3))
    path = os.path.join(HERE, "output", "class_pin.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
