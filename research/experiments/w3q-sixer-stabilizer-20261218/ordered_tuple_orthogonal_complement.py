"""Orthogonal complement of the ordered-tuple character lattice (K3105).

K3103: the 120 ordered-tuple permutation characters (all pi^k and (pi)_k,
k=1..12) span a rank-23 sublattice L_ord of Z^25 (SNF [1^21,3,30], index 90).
Hence L_ord^perp is 2-dimensional.  Here we give its integer basis:

  v1 = [-1,-1,0,0,-1,0,0,0,0,1,1,1,0,0,0,0,0,0,0,-1,-1,1,0,0,0]
  v2 = [-1,-1,-1,-1,0,-1,-1,-1,-1,1,2,2,-1,-1,1,1,-1,-1,2,-1,-1,0,0,0,1]

They are orthogonal to all 120 ordered-tuple characters (both families), and
also to the 10 basic permutation characters (k=1).  v1,v2 are primitive
(gcd coords 1; gcd of all 2x2 minors 1), so they form a Z-basis of the
integer points W∩Z^25, W=L_ord^perp.

Gram matrix:  [[9,9],[9,30]], det = 189 = 3^3 * 7.
Norm v1 = 9, norm v2 = 30, inner product = 9; supports have sizes 9 and 21.

Writes output/ordered_tuple_orthogonal_complement.json.
"""
import json
import math
import os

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
    ctbl = load("w_e6_character_table.json")
    cv = ctbl["character_values"]
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]

    def pi(S, c):
        return sum(1 for x in ct[S][c] if x == 1)

    def decomp(v):
        return [sum(pc[c]["size"] * v[labels.index(c)] * cv[i][labels.index(c)]
                    for c in labels) // W for i in range(25)]

    # all 120 all-ordered-tuple characters pi^k
    chars = []
    for S in schemes:
        for k in range(1, 13):
            chars.append(decomp([pi(S, c) ** k for c in labels]))
    # distinct-tuple characters too (should also be orthogonal)
    chars_d = []
    for S in schemes:
        for k in range(1, 13):
            v = []
            for c in labels:
                x = pi(S, c)
                y = 1
                for j in range(k):
                    y *= max(x - j, 0)
                v.append(y)
            chars_d.append(decomp(v))

    v1 = [-1, -1, 0, 0, -1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0,
          -1, -1, 1, 0, 0, 0]
    v2 = [-1, -1, -1, -1, 0, -1, -1, -1, -1, 1, 2, 2, -1, -1, 1, 1, -1, -1,
          2, -1, -1, 0, 0, 0, 1]

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b))

    orth_all = all(dot(f, v1) == 0 and dot(f, v2) == 0 for f in chars)
    orth_dist = all(dot(f, v1) == 0 and dot(f, v2) == 0 for f in chars_d)
    # basic 10 pi_S as 25-dim multiplicity vectors (union rows)
    pg = load("permutation_character_gram.json")
    mrows = pg["irreducible_rows"]
    mm = pg["multiplicity_matrix"]
    basic_vecs = []
    for j in range(10):
        vec = [0] * 25
        for i, row in enumerate(mrows):
            vec[row] = mm[i][j]
        basic_vecs.append(vec)
    orth_basic = all(dot(vec, v) == 0 for vec in basic_vecs for v in (v1, v2))

    g1 = 0
    for x in v1:
        g1 = math.gcd(g1, abs(x))
    g2 = 0
    for x in v2:
        g2 = math.gcd(g2, abs(x))
    gmin = 0
    for i in range(25):
        for j in range(i + 1, 25):
            gmin = math.gcd(gmin, abs(v1[i] * v2[j] - v1[j] * v2[i]))

    norm1 = dot(v1, v1)
    norm2 = dot(v2, v2)
    ip = dot(v1, v2)
    det = norm1 * norm2 - ip * ip
    checks = {
        "orthogonal_to_all_120_pi_k": orth_all,
        "orthogonal_to_all_120_falling_factorials": orth_dist,
        "orthogonal_to_basic_gram_H": orth_basic,
        "v1_v2_independent": (v1 != [0] * 25 and v2 != [0] * 25
                              and det != 0),
        "primitive_coords_gcd1": (g1 == 1 and g2 == 1),
        "primitive_2x2_minors_gcd1": gmin == 1,
        "gram_9_9_9_30_det189": (
            norm1 == 9 and norm2 == 30 and ip == 9 and det == 189),
        "det_factor_3pow3_7": det == 27 * 7,
        "support_sizes_9_21": (
            sum(1 for x in v1 if x != 0) == 9
            and sum(1 for x in v2 if x != 0) == 21),
    }
    out = {
        "title": "Orthogonal complement of the ordered-tuple character lattice",
        "v1": v1,
        "v2": v2,
        "support_sizes": [sum(1 for x in v1 if x), sum(1 for x in v2 if x)],
        "gram": [[norm1, ip], [ip, norm2]],
        "gram_det": det,
        "gram_det_factor": "3^3 * 7",
        "coord_gcds": [g1, g2],
        "minor_2x2_gcd": gmin,
        "checks": checks,
    }
    with open(os.path.join(OUT, "ordered_tuple_orthogonal_complement.json"),
              "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("orth all", orth_all, orth_dist, orth_basic)
    print("Gram", [[norm1, ip], [ip, norm2]], "det", det)
    print("gcd coords", g1, g2, "gcd 2x2 minors", gmin)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
