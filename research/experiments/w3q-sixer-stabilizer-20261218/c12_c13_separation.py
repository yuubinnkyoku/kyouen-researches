"""The C12/C13 separation gap: equal fixed counts, different cycle types (K3093).

K3092: the 10 fixed-count rows of the fingerprint matrix have only 24 distinct
values; the unique collision is C12 = C13 (all pi_S equal).  Here we document:

  * pi_S(C12)=pi_S(C13) for all 10 schemes (common values: tri45=1, others 0);
  * nevertheless the cycle type on every one of the 10 schemes differs;
  * the character-column difference delta_i = chi_i(C12)-chi_i(C13) has even
    entries (gcd 2), is orthogonal to all 10 multiplicity vectors m_S
    (sum_i m_S[i] delta_i = 0), and has 18 nonzero entries out of 25;
  * contrast: the mod-3 collision C3/C4 is different: pi differences are 12 on
    five schemes (ds,tri,int,pairs,flags) and 0 elsewhere; character-column
    difference gcd is 4 (not 3), so it is a mod-3 congruence of fixed-count
    differences rather than equal fixed counts.

Writes output/c12_c13_separation.json.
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
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]
    labels = sorted(ct["lines27"], key=lambda c: int(c[1:]))
    ctbl = load("w_e6_character_table.json")
    cv = ctbl["character_values"]
    deg = ctbl["degrees"]
    clabels = ctbl["labels"]
    i12, i13 = clabels.index("C12"), clabels.index("C13")
    i3, i4 = clabels.index("C3"), clabels.index("C4")

    def pi(S, c):
        return sum(1 for x in ct[S][c] if x == 1)

    pi12 = {S: pi(S, "C12") for S in schemes}
    pi13 = {S: pi(S, "C13") for S in schemes}
    common = {S: pi12[S] for S in schemes}
    equal_fixed = all(pi12[S] == pi13[S] for S in schemes)
    cycle_diff = [S for S in schemes if ct[S]["C12"] != ct[S]["C13"]]

    delta = [cv[r][i12] - cv[r][i13] for r in range(25)]
    gcd_delta = 0
    for x in delta:
        gcd_delta = math.gcd(gcd_delta, abs(x))
    nonzero_delta = [[r, deg[r], delta[r]] for r in range(25) if delta[r]]

    mult = {S: {it["row"]: it["multiplicity"]
                for it in cen["character_decompositions"][S]}
            for S in schemes}
    ort = {S: sum(mult[S].get(r, 0) * delta[r] for r in range(25))
           for S in schemes}

    # C3/C4 mod-3 collision
    pi3 = {S: pi(S, "C3") for S in schemes}
    pi4 = {S: pi(S, "C4") for S in schemes}
    diff34 = {S: pi3[S] - pi4[S] for S in schemes}
    delta34 = [cv[r][i3] - cv[r][i4] for r in range(25)]
    gcd34 = 0
    for x in delta34:
        gcd34 = math.gcd(gcd34, abs(x))

    # multiplicity matrix rank (from K3089)
    fp = load("character_fingerprint_matrix.json")
    checks = {
        "C12_C13_equal_fixed_counts": equal_fixed,
        "C12_C13_cycle_types_differ_all_10": len(cycle_diff) == 10,
        "delta_gcd_2": gcd_delta == 2,
        "delta_orthogonal_to_all_m_S": all(v == 0 for v in ort.values()),
        "delta_nonzero_count_18": len(nonzero_delta) == 18,
        "C3_C4_diff_12_on_5_schemes": all(
            diff34[S] == (12 if S in ("ds36", "tri45", "int135",
                                      "pairs351", "flags135") else 0)
            for S in schemes),
        "C3_C4_column_diff_gcd_4_not_3": gcd34 == 4,
        "multiplicity_rank_7_dim_orthogonal_18": (
            fp["rank_Q"] == 7 and 25 - fp["rank_Q"] == 18),
    }
    out = {
        "title": "C12/C13 separation gap: equal fixed counts but different cycle types",
        "C12_C13_common_fixed_counts": common,
        "C12_C13_cycle_types_differ": cycle_diff,
        "delta_character_column_difference": delta,
        "delta_nonzero_entries": nonzero_delta,
        "delta_gcd": gcd_delta,
        "multiplicity_orthogonality": ort,
        "C3_C4_fixed_count_difference": diff34,
        "C3_C4_column_difference_gcd": gcd34,
        "checks": checks,
    }
    with open(os.path.join(OUT, "c12_c13_separation.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("C12=C13 fixed counts", equal_fixed, common)
    print("cycle types differ in", cycle_diff)
    print("delta gcd", gcd_delta, "nonzero", len(nonzero_delta))
    print("ort", ort)
    print("C3-C4 diff", diff34, "column gcd", gcd34)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
