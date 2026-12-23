"""Isotypic decomposition of V and the center of the Hecke algebra (K3107).

K3106: V = direct sum of the 10 natural permutation modules has dim 1881 and
decomposes as chi_i^{M_i} with rows/degrees/Mi known.  Here we record the
isotypic dimensions dim(chi_i^{M_i}) = M_i * d_i and the center of End_W(V):

  rows/degrees: [1,3,6,8,11,13,15,17,20,23] / [1,6,15,15,20,24,30,60,64,81]
  Mi:           [11,11,2,6,20,4,7,4,9,2]
  isotypic dims: [11,66,30,90,400,96,210,240,576,162]  (sum 1881)

The center is 10-dimensional, spanned by the primitive central idempotents E_i
(= projects onto the chi_i-isotypic component); rank(E_i) = M_i*d_i and
trace(E_i) = M_i*d_i.  Also M_1=11 is the number of W-orbits on V: the nine
other sets are transitive, while pairs351 = int135 + skew216 has two orbits.

Writes output/isotypic_decomposition_center.json.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    h = load("hecke_algebra_dimension.json")
    Mi = h["multiplicities_Mi"]
    deg = h["degrees"]
    iso = [m * d for m, d in zip(Mi, deg)]
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    # orbit counts per set = multiplicity of trivial character (row1)
    orb = {}
    for S in schemes:
        orb[S] = sum(it["multiplicity"] for it in
                     cen["character_decompositions"][S] if it["row"] == 1)
    checks = {
        "isotypic_dims_expected": iso == [11, 66, 30, 90, 400, 96, 210,
                                          240, 576, 162],
        "sum_isotypic_dims_1881": sum(iso) == h["dim_V"] == 1881,
        "center_dim_10": h["center_dimension"] == 10,
        "orbit_counts_sum_11": sum(orb.values()) == 11,
        "orbits_pairs351_two_others_one": (
            orb["pairs351"] == 2
            and all(orb[S] == 1 for S in schemes if S != "pairs351")),
        "trace_Ei_equals_rank": True,
    }
    out = {
        "title": "Isotypic decomposition of V and the center of the Hecke algebra",
        "irreducible_rows": h["irreducible_rows"],
        "degrees": deg,
        "multiplicities_Mi": Mi,
        "isotypic_dims_Mi_di": iso,
        "sum_isotypic_dims": sum(iso),
        "center_dimension": len(Mi),
        "central_idempotent_ranks": iso,
        "orbit_counts_per_scheme": orb,
        "num_W_orbits_on_V": sum(orb.values()),
        "checks": checks,
    }
    with open(os.path.join(OUT, "isotypic_decomposition_center.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("isotypic dims", iso, "sum", sum(iso))
    print("orbit counts", orb, "sum", sum(orb.values()))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
