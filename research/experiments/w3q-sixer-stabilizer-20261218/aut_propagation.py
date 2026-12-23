"""Automorphism propagation across the 60-field tower for the F2 class 66880 (K3000).

Computed anchor values (all for the class containing the Fermat 66881):
  |Aut_F2(66880)|  = 720      (K2950)
  |Aut_F4(66880)|  = 25920    (K2953, Fermat class mass / PSU4(2))
  |Aut_F8(66880)|  = 720      (K2988)
  |Aut_F16(66880)| = 25920    (K2968)
  |Aut_F32(66880)| = 720      (K2969)
  |Aut_F64(66880)| = 25920    (K2971)

Proposition (K3000):
  d even  =>  F4 subset F_{2^d}  =>  25920 = |Aut_F4(66880)| <= |Aut_F(66880)|
              <= |Aut_geom(66880)| = 25920  =>  |Aut_F(66880)| = 25920 exactly.
  d odd   =>  F4 not subset F; Aut_F2 subset Aut_F  =>  720 <= |Aut_F(66880)|
              <= 25920; exact 720 is computed only for d = 1,3,5.

STRENGTHENING (verifyautprop, round 51): the odd-degree case is also exact.
  All 25920 elements of G = Aut_geom(66880) have canonical matrices over F4
  (K2968/K2971 hits); exactly 720 of them are over F2 (= Aut_F2 hit set).
  For odd d, F4 cap F_{2^d} = F2, so an element of G is F_{2^d}-rational iff
  its canonical matrix is over F2: Aut_F = G cap PGL4(F_{2^d}) = Aut_F2,
  hence |Aut_F(66880)| = 720 for all 30 odd d.
  => |Aut_{F_{2^d}}(66880)| = 25920 (d even), 720 (d odd) for ALL d = 1..60.

This script builds output/aut_propagation.json: one row per field degree d=1..60,
the bounds, predicted exact value, observed value (tower_summary.json "aut"), checks.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
GEO = 25920
BASE = 720
COMPUTED = {1: 720, 2: 25920, 3: 720, 4: 25920, 5: 720, 6: 25920}


def main():
    with open(os.path.join(OUT, "tower_summary.json"), encoding="utf-8") as fh:
        t = json.load(fh)
    rows = {r["degree"]: r for r in t["rows"]}
    assert len(rows) == 60 and sorted(rows) == list(range(1, 61))

    out_rows = []
    for d in range(1, 61):
        r = rows[d]
        assert r["q"] == 1 << d
        even = (d % 2 == 0)
        obs = r.get("aut")
        out_rows.append({
            "degree": d,
            "q": r["q"],
            "f4_subfield": even,
            "aut_lower": GEO if even else BASE,
            "aut_upper": GEO,
            "aut_exact_predicted": GEO if even else BASE,
            "aut_observed": obs,
            "status": ("exact 25920 (sandwich: F4 subset F; K3000)" if even
                       else "exact 720 (F4 cap F_{2^d} = F2: Aut_F = G cap PGL4(F2) = Aut_F2; K3000 strengthening)"),
        })

    n_even = sum(1 for x in out_rows if x["f4_subfield"])
    n_odd = 60 - n_even
    obs = {str(d): rows[d]["aut"] for d in range(1, 61)
           if rows[d].get("aut") is not None}
    checks = {
        "60_rows_degrees_1_to_60": len(out_rows) == 60,
        "30_even_30_odd": n_even == 30 and n_odd == 30,
        "even_degrees_all_divisible_by_2": all(x["degree"] % 2 == 0
                                                for x in out_rows if x["f4_subfield"]),
        "all_even_predicted_exact_25920": all(
            x["aut_exact_predicted"] == 25920 and x["aut_lower"] == x["aut_upper"] == 25920
            for x in out_rows if x["f4_subfield"]),
        "all_odd_bounds_720_25920": all(
            x["aut_lower"] == 720 and x["aut_upper"] == 25920
            for x in out_rows if not x["f4_subfield"]),
        "all_odd_predicted_exact_720": all(
            x["aut_exact_predicted"] == 720
            for x in out_rows if not x["f4_subfield"]),
        "all_60_exact_predicted_25920_or_720": all(
            x["aut_exact_predicted"] == (25920 if x["f4_subfield"] else 720)
            for x in out_rows),
        "computed_values_are_d1_to_d6": sorted(int(d) for d in obs) == [1, 2, 3, 4, 5, 6],
        "observed_equal_computed_table": obs == {str(k): v for k, v in COMPUTED.items()},
        "observed_consistent_with_proposition": all(
            (x["aut_observed"] == 25920) if x["f4_subfield"]
            else (x["aut_observed"] == 720)
            for x in out_rows if x["aut_observed"] is not None),
        "geometric_order_25920_is_36_times_720": GEO == 36 * BASE,
        "tower_aut_field_has_exactly_6_known": sum(
            1 for d in range(1, 61) if rows[d].get("aut") is not None) == 6,
    }
    out = {
        "class_rep": 66880,
        "n_fields": 60,
        "n_even_degree_fields": n_even,
        "n_odd_degree_fields": n_odd,
        "aut_geometric_order": GEO,
        "aut_f2_order": BASE,
        "strengthening": {
            "odd_d_exact": 720,
            "argument": "G=Aut_geom(66880) has all 25920 canonical matrices over F4 and exactly 720 over F2; "
                        "for odd d, F4 cap F_{2^d}=F2 => Aut_F = G cap PGL4(F2) = Aut_F2 (720).",
        },
        "computed_aut_by_degree": obs,
        "rows": out_rows,
        "checks": checks,
        "proof": [
            "1. |Aut_geom(66880)| = 25920 = |PSU4(2)| (Fermat-type geometric group; K2968, K2969, K2971).",
            "2. |Aut_F4(66880)| = 25920 (K2953; Fermat class over F4, mass/PSU4(2)).",
            "3. d even => F4 = F_{2^2} subset F_{2^d}; an F4-automorphism has coefficients in F4 subset F "
            "and maps X to X, hence is an F-automorphism: Aut_F4 subset Aut_F subset Aut_geom.",
            "   Sandwich: 25920 <= |Aut_F(66880)| <= 25920 => = 25920 for all 30 even d.",
            "4. d odd => F4 cap F_{2^d} = F2. G = Aut_geom(66880) has order 25920 and all its elements "
            "have canonical matrices over F4; exactly 720 of them are over F2 (Aut_F2 hit set). "
            "An element of G is F_{2^d}-rational iff its canonical matrix is over F4 cap F_{2^d} = F2. "
            "Hence Aut_F = G cap PGL4(F2) = Aut_F2 and |Aut_F(66880)| = 720 for all 30 odd d.",
            "5. Therefore |Aut_{F_{2^d}}(66880)| = 25920 for even d and 720 for odd d, for all d=1..60.",
        ],
        "sources": [
            "K2950 (F2 720)", "K2953 (F4 25920)", "K2988 (F8 720)",
            "K2968 (F16 25920)", "K2969 (F32 720)", "K2971 (F64 25920)",
            "output/tower_summary.json (aut field)",
        ],
    }
    with open(os.path.join(OUT, "aut_propagation.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("even degrees:", n_even, "odd degrees:", n_odd)
    print("computed aut:", obs)
    print("checks:", checks)
    print("even d values:", [x["degree"] for x in out_rows if x["f4_subfield"]])
    print("odd d values:", [x["degree"] for x in out_rows if not x["f4_subfield"]])
    return out


if __name__ == "__main__":
    main()
