"""Explicit 37-torsion generator of the permutation-character lattice (K3098).

K3096: H = m^T m (10x10 Gram of the 10 permutation characters) has SNF
[1^6,37] (rank7), so coker(H) has torsion Z/37.  Here we give a generator:

  g = [10,10,10,10,15,14,29,15,18,18]   (schemes order)
  w = [94,79,55,-42,-16,1,0,0,1,0]
  H w = 37 g,
  g is primitive (gcd 1),
  g not in im(H): rank_F37(H) = 6 but rank_F37([H|g]) = 7,
  37 g in im(H), so [g] has exact order 37 and generates coker(H)_tors = Z/37.

Note g respects the scheme relations: pairs351=29 = int135 15 + skew216 14;
flags135=15=int135; dsline432=18=sixerline432 (so it lies in the
relation-compatible 10-vector subspace).

Writes output/discriminant37_torsion_generator.json.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from incidence_snf import invariant_factors, rank_mod  # noqa: E402

OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    d = load("permutation_character_gram.json")
    H = d["gram_H"]
    schemes = d["schemes"]
    g = [10, 10, 10, 10, 15, 14, 29, 15, 18, 18]
    w = [94, 79, 55, -42, -16, 1, 0, 0, 1, 0]
    gw = [sum(H[i][j] * w[j] for j in range(10)) for i in range(10)]
    gcd_g = 0
    for x in g:
        gcd_g = math.gcd(gcd_g, abs(x))
    g_primitive = gcd_g == 1
    Hw_eq_37g = gw == [37 * x for x in g]
    rank_H_37 = rank_mod(H, 37)
    H_aug = [H[i][:] + [g[i]] for i in range(10)]
    rank_aug_37 = rank_mod(H_aug, 37)
    inv = invariant_factors(H)
    rel_ok = (g[schemes.index("pairs351")]
              == g[schemes.index("int135")] + g[schemes.index("skew216")]
              and g[schemes.index("flags135")] == g[schemes.index("int135")]
              and g[schemes.index("dsline432")]
              == g[schemes.index("sixerline432")])
    checks = {
        "Hw_equals_37g": Hw_eq_37g,
        "g_primitive_gcd1": g_primitive,
        "rank_H_mod37_6_aug7": rank_H_37 == 6 and rank_aug_37 == 7,
        "snf_H_1_6_37": inv == [1] * 6 + [37],
        "g_respects_scheme_relations": rel_ok,
    }
    out = {
        "title": "Explicit 37-torsion generator of the permutation-character lattice",
        "schemes": schemes,
        "g_torsion_generator": g,
        "w_preimage_of_37g": w,
        "H_times_w": gw,
        "gcd_g": gcd_g,
        "rank_H_mod37": rank_H_37,
        "rank_H_plus_g_mod37": rank_aug_37,
        "checks": checks,
    }
    with open(os.path.join(OUT, "discriminant37_torsion_generator.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("g", g)
    print("Hw", gw, "==37g", Hw_eq_37g, "gcd", gcd_g)
    print("rank H mod37", rank_H_37, "rank [H|g] mod37", rank_aug_37)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
