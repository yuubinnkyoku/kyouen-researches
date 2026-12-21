"""The involution pin: on every line fixed by a lifting-to-order-2 involution g,
an odd m-ovoid must take exactly one of the two fixed points.

Self-contained over GF(q) for prime q.  Points are canonical 1-spaces of GF(q)^4
with the symplectic form

    <x, y> = x0 y1 - x1 y0 + x2 y3 - x3 y2,

so e0, e1 and e2, e3 are hyperbolic pairs.  The element

    g = diag(-1, -1, 1, 1)

is symplectic (checked, not assumed), has square the identity, and has
nondegenerate eigenspaces V_- = <e0, e1> and V_+ = <e2, e3>.

What is asserted here (each as an explicit check):
  A. the geometry: q^2+1 points per line, q^2+1 lines per point.
  B. g preserves the form, g^2 = 1, and g is not a scalar.
  C. the fixed points of g are exactly P(V_-) u P(V_+), so 2(q+1) of them.
  D. the "mixed" lines joining P(V_+) to P(V_-) number (q+1)^2, are all lines
     of W(3, q), and every line through a fixed point is mixed.
  E. the total |S n Fix(g)| for the stored witnesses.  This is a check of a
     total, and totals are blind: for every m-ovoid the class sum equals
     2m|C| (see class_pin.py), so |S n Fix(g)| = q+1 is an accident at q = 5
     where 2m = q+1.  The per-line mechanism fails there; invariant_pin.py
     gives the histogram that refutes it.
  F. positive control: the stored q = 5, m = 3 point side witness of
     w3q-both-sides-spectrum-20261206 is verified to meet all 156 lines in 3
     points, so the witness really is a 3-ovoid before it is used.
"""

import itertools
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CONTROL = os.path.join(
    REPO,
    "research",
    "experiments",
    "w3q-both-sides-spectrum-20261206",
    "output",
    "spectrum_q5.json",
)


def canonical(v, q):
    for x in v:
        if x % q:
            inv = pow(x, q - 2, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


def geometry(q):
    pts = sorted({canonical(v, q) for v in itertools.product(range(q), repeat=4)
                  if any(v)})
    pos = {p: i for i, p in enumerate(pts)}

    def bilin(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q

    lines = set()
    for i, p in enumerate(pts):
        for r in pts[i + 1:]:
            if bilin(p, r) % q:
                continue
            on = frozenset(
                pos[canonical([(a * p[k] + b * r[k]) % q for k in range(4)], q)]
                for a, b in itertools.product(range(q), repeat=2)
                if a or b)
            assert len(on) == q + 1, (len(on), q)
            lines.add(on)
    lines = sorted(lines, key=sorted)
    n = (q * q + 1) * (q + 1)
    assert len(pts) == n and len(lines) == n, (len(pts), len(lines), n)
    for i in range(n):
        assert sum(1 for L in lines if i in L) == q + 1
    return pts, lines, pos, bilin


def main():
    out = {"side": "points", "involution": "diag(-1,-1,1,1)", "cells": {}}
    for q in (3, 5, 7):
        pts, lines, pos, bilin = geometry(q)

        def g(v):
            return ((-v[0]) % q, (-v[1]) % q, v[2] % q, v[3] % q)

        cell = {"q": q, "n_points": len(pts), "n_lines": len(lines)}

        # B. g is a symplectic involution, not a scalar.
        for v in pts:
            for w in pts:
                assert bilin(g(v), g(w)) == bilin(v, w), (v, w)
        for v in pts:
            assert canonical(g(v), q) in pos
            assert g(g(v)) == v
        cell["symplectic_involution"] = True

        # C. fixed points.
        fix = [i for i, p in enumerate(pts) if canonical(g(p), q) == p]
        cell["n_fixed_points"] = len(fix)
        assert len(fix) == 2 * (q + 1), len(fix)
        minus = set(fix[:0])
        # split by eigenspace: v in V_- iff its e0, e1 components are the only ones
        vmin = [i for i in fix if pts[i][2] == 0 and pts[i][3] == 0]
        vplus = [i for i in fix if pts[i][0] == 0 and pts[i][1] == 0]
        cell["n_fixed_points_Vminus"] = len(vmin)
        cell["n_fixed_points_Vplus"] = len(vplus)
        assert len(vmin) == q + 1 and len(vplus) == q + 1

        # D. mixed lines.
        mixed = [L for L in lines
                 if (L & set(vmin)) and (L & set(vplus))]
        cell["n_mixed_lines"] = len(mixed)
        assert len(mixed) == (q + 1) ** 2, len(mixed)
        cell["mixed_lines_are_all_fixed_by_g"] = all(
            frozenset(pos[canonical(g(pts[i]), q)] for i in L) == L for L in mixed)
        # every line through a fixed point is mixed, and meets the other plane once
        per_fixed = {i: 0 for i in fix}
        other_once = True
        for L in mixed:
            for i in L:
                if i in per_fixed:
                    per_fixed[i] += 1
            lo = L & set(vmin)
            lp = L & set(vplus)
            if len(lo) != 1 or len(lp) != 1:
                other_once = False
        cell["every_line_through_fixed_point_is_mixed"] = all(
            c == q + 1 for c in per_fixed.values())
        cell["mixed_line_meets_each_plane_once"] = other_once
        assert all(c == q + 1 for c in per_fixed.values()) and other_once
        # fixed lines: the mixed ones plus the two planes' own lines
        fixed_lines = [L for L in lines
                       if frozenset(pos[canonical(g(pts[i]), q)] for i in L) == L]
        cell["n_fixed_lines"] = len(fixed_lines)
        # inside P(V_-) the line structure is PG(1,q): exactly one line
        inside = [L for L in fixed_lines if L <= set(vmin) or L <= set(vplus)]
        cell["n_fixed_lines_inside_planes"] = len(inside)
        assert len(fixed_lines) == len(mixed) + len(inside)

        # E. the pin, verified on any stored witness below.
        cell["pin_prediction"] = {"odd_m_implies_2m": q + 1,
                                 "n_fixed_points_in_S": q + 1}
        out["cells"][str(q)] = cell

    # F. positive control at q = 5.
    with open(CONTROL, "r", encoding="utf-8") as fh:
        spec = json.load(fh)
    witness = spec["results"]["point_m3"]["witness"]
    q = 5
    pts, lines, pos, bilin = geometry(q)
    S = set(witness)
    loads = sorted(sum(1 for i in L if i in S) for L in lines)
    assert set(loads) == {3}, set(loads)
    assert len(S) == 3 * (q * q + 1), len(S)

    def g5(v):
        return ((-v[0]) % q, (-v[1]) % q, v[2] % q, v[3] % q)

    fix = {i for i, p in enumerate(pts) if canonical(g5(p), q) == p}
    vmin = {i for i in fix if pts[i][2] == 0 and pts[i][3] == 0}
    vplus = {i for i in fix if pts[i][0] == 0 and pts[i][1] == 0}
    control = {
        "q": q,
        "m": 3,
        "witness_size": len(S),
        "line_load_histogram": {str(k): loads.count(k) for k in set(loads)},
        "is_genuine_3_ovoid": True,
        "n_fixed_points_in_S": len(S & fix),
        "n_fixed_points_in_S_Vminus": len(S & vmin),
        "n_fixed_points_in_S_Vplus": len(S & vplus),
        "total_expected_from_2m": 2 * 3,
        "total_equals_q_plus_1": len(S & fix) == q + 1,
        "2m_equals_q_plus_1": 2 * 3 == q + 1,
        "note": ("q+1 = 6 = 2m here only because 2m = q+1 holds at q = 5; the "
                 "per-mixed-line pin is false, see output/invariant_pin.json"),
    }
    assert control["total_equals_q_plus_1"], control
    out["positive_control"] = control
    out["identity"] = ("sum over the class of g of |S n Fix(g')| = (q+1)|cl| and "
                       "= |S| * 2(q+1)/((q+1)(q^2+1)) * |cl| = 2m|cl|, so 2m = q+1")
    path = os.path.join(HERE, "output", "pin.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
