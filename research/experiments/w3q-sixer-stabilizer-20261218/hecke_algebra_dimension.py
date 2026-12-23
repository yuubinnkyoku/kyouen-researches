"""Hecke algebra End_{W(E6)}(direct sum of the 10 natural permutation modules) (K3106).

Let V = bigoplus_{S=10 natural sets} C[S] (dim 1881).  Decompose
V = bigoplus_i chi_i^{M_i}.  The commutant (Hecke algebra) is
End_W(V) = bigoplus_i Mat_{M_i}(C), so

    dim End_W(V) = sum_i M_i^2 = sum_{S,T} <pi_S, pi_T> = sum entries of Gram H.

Result: M_i at rows [1,3,6,8,11,13,15,17,20,23] (degrees 1,6,15,15,20,24,30,60,
64,81) equals [11,11,2,6,20,4,7,4,9,2]; sum M_i = 76 = multiplicity sum over
the 10 permutation chars; dim End_W(V) = 848 = sum of all entries of H (K3070);
dim V = 1881; center dimension = 10 (number of irreps occurring).

Writes output/hecke_algebra_dimension.json.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ctbl = load("w_e6_character_table.json")
    deg = ctbl["degrees"]
    H = load("permutation_character_gram.json")["gram_H"]

    mult = {}
    for S in schemes:
        for it in cen["character_decompositions"][S]:
            mult[it["row"]] = mult.get(it["row"], 0) + it["multiplicity"]
    rows = sorted(mult)
    Mi = [mult[r] for r in rows]
    dim_end = sum(x * x for x in Mi)
    sum_H = sum(sum(row) for row in H)
    dim_V = sum(len(cen["cycle_types"][S]["C1"]) for S in schemes)
    checks = {
        "rows_10_irreps": rows == [1, 3, 6, 8, 11, 13, 15, 17, 20, 23],
        "Mi_expected": Mi == [11, 11, 2, 6, 20, 4, 7, 4, 9, 2],
        "sum_Mi_76": sum(Mi) == 76,
        "dim_End_W_848": dim_end == 848,
        "sum_Gram_H_equals_dim": sum_H == dim_end,
        "dim_V_1881": dim_V == 1881,
        "center_dimension_10": len(rows) == 10,
    }
    out = {
        "title": "Hecke algebra (commutant) of the 10 natural permutation representations",
        "dim_V": dim_V,
        "irreducible_rows": rows,
        "degrees": [deg[r] for r in rows],
        "multiplicities_Mi": Mi,
        "sum_Mi": sum(Mi),
        "dim_End_W": dim_end,
        "sum_Gram_H_entries": sum_H,
        "center_dimension": len(rows),
        "block_sizes": Mi,
        "checks": checks,
    }
    with open(os.path.join(OUT, "hecke_algebra_dimension.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("rows", rows, "degrees", [deg[r] for r in rows], "Mi", Mi)
    print("dimV", dim_V, "dimEnd", dim_end, "sumH", sum_H, "center", len(rows))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
