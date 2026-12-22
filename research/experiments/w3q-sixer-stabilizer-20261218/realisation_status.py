"""Realisation status of the 25 W(E6) Frobenius classes: all 25 now have an explicit cubic.

History (K2920): the count was corrected to 21 explicit (18 F2 + 2 F3 + 1 F9) and 4
existence-only S6 classes (1^6, 2^2 1^2, 3^3, 4·2).  Then:
  * K2921: (3,3) over F3 by search (t3 = 7)
  * K2922: identity (1^27) = Fermat over F4;  (4·2) over F3 by search (F9-lines 7);
           (2^2 1^2) over F5 by search (bucket (3,7))
So now explicit 25 / existence-only 0:
  F2 18, F3 4, F4 1, F5 1, F9 1.

Writes output/realisation_status.json.
"""
import json
import os

import das_exact_prediction as D

HERE = os.path.dirname(os.path.abspath(__file__))


def expand_ct(s):
    parts = []
    for tok in s.split():
        if "^" in tok:
            a, b = tok.split("^")
            parts += [int(a)] * int(b)
        else:
            parts.append(int(tok))
    return tuple(sorted(parts, reverse=True))


def key_of(cl):
    return (cl["order"], expand_ct(cl["cycle_type"]), cl["trace"])


def main():
    rows = D.parse_table()
    matched, _ = D.match(rows)
    allkeys = set(matched)
    assert len(allkeys) == 25

    led = json.load(open(os.path.join(HERE, "output", "class_ledger.json")))
    f2 = {(o, tuple(ct), t) for o, ct, t in led["realised_over_f2"]}
    f3a = json.load(open(os.path.join(HERE, "output", "f3_witness.json")))
    f3b = json.load(open(os.path.join(HERE, "output", "f3_witness_6_4_3.json")))
    f3c = json.load(open(os.path.join(HERE, "output", "f3_witness_3_3.json")))
    f3d = json.load(open(os.path.join(HERE, "output", "f3_witness_4_2.json")))
    f5 = json.load(open(os.path.join(HERE, "output", "f5_witness_2_2_1_1.json")))
    f9 = json.load(open(os.path.join(HERE, "output", "last_class_by_base_change.json")))
    fermat = json.load(open(os.path.join(HERE, "output", "fermat_identity.json")))

    identity_key = (1, (1,) * 27, 7)

    explicit = {}
    field_of = {}
    for k in f2:
        explicit[k] = "F_2 explicit cubic (census witness or K2901 construction)"
        field_of[k] = "F2"
    for k, desc in (
        (key_of(f3a["class"]), "F_3 explicit cubic (f3_witness.json)"),
        (key_of(f3b["class"]), "F_3 explicit cubic (f3_witness_6_4_3.json)"),
        (key_of(f3c["class"]), "F_3 explicit cubic (f3_witness_3_3.json, K2921)"),
        (key_of(f3d["class"]), "F_3 explicit cubic (f3_witness_4_2.json, K2922)"),
    ):
        explicit[k] = desc
        field_of[k] = "F3"
    explicit[key_of(f5["class"])] = "F_5 explicit cubic (f5_witness_2_2_1_1.json, K2922)"
    field_of[key_of(f5["class"])] = "F5"
    explicit[identity_key] = "F_4 Fermat cubic x^3+y^3+z^3+w^3 (fermat_identity.json, K2922)"
    field_of[identity_key] = "F4"
    explicit[key_of(f9["target"])] = ("F_9: base change of the F_3 (4,4^6 1^3) witness "
                                       "(last_class_by_base_change.json)")
    field_of[key_of(f9["target"])] = "F9"

    remaining = sorted(allkeys - set(explicit))
    assert len(explicit) == 25 and len(remaining) == 0, (len(explicit), remaining)

    counts = {}
    for f in field_of.values():
        counts[f] = counts.get(f, 0) + 1
    assert counts == {"F2": 18, "F3": 4, "F4": 1, "F5": 1, "F9": 1}, counts

    out = {
        "n_classes": 25,
        "n_explicit_cubic": len(explicit),
        "n_existence_only": 0,
        "n_explicit_f2": counts["F2"],
        "n_explicit_f3": counts["F3"],
        "n_explicit_f4": counts["F4"],
        "n_explicit_f5": counts["F5"],
        "n_explicit_f9": counts["F9"],
        "explicit": [{"order": k[0], "cycle_type": list(k[1]), "trace": k[2],
                      "size": matched[k]["size"], "field": field_of[k], "how": v}
                     for k, v in sorted(explicit.items())],
        "existence_only": [],
    }
    with open(os.path.join(HERE, "output", "realisation_status.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("explicit:", len(explicit), "existence-only:", len(remaining), "fields:", counts)


if __name__ == "__main__":
    main()
