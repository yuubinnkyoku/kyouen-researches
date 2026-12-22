"""Accurate realisation status of the 25 W(E6) Frobenius classes.

Corrects the overstatement in K2900 addendum 3: the number of classes with an **explicit
cubic equation** is 21 = 18 (F_2 witnesses) + 2 (F_3 witnesses) + 1 (F_9 base change of the
(4,4^6 1^3) F_3 witness).  The remaining 4 S_6 classes ((1^6), (2,2,1,1), (3,3), (4,2) orbit
types) are realised only through the existence of Galois-stable general-position six-point
configurations (K2593), with no explicit cubic equation written down.

Reads class_ledger.json, f3_witness.json, f3_witness_6_4_3.json, last_class_by_base_change.json.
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
    f9 = json.load(open(os.path.join(HERE, "output", "last_class_by_base_change.json")))
    f3c = json.load(open(os.path.join(HERE, "output", "f3_witness_3_3.json")))

    f3a_key = key_of(f3a["class"])
    f3b_key = key_of(f3b["class"])
    f3c_key = key_of(f3c["class"])
    f9_key = key_of(f9["target"])

    explicit = {}
    for k in f2:
        explicit[k] = "F_2 explicit cubic (census witness or K2901 construction)"
    explicit[f3a_key] = "F_3 explicit cubic (f3_witness.json)"
    explicit[f3b_key] = "F_3 explicit cubic (f3_witness_6_4_3.json)"
    explicit[f9_key] = "F_9: base change of the F_3 (4,4^6 1^3) witness (last_class_by_base_change.json)"
    explicit[f3c_key] = "F_3 explicit cubic (f3_witness_3_3.json, search_class_33.py)"

    remaining = sorted(allkeys - set(explicit))
    assert len(explicit) == 22 and len(remaining) == 3

    # metadata for the remaining 4: six-point configuration existence (K2593)
    meta = {}
    for m in led["missing_over_f2"]:
        c = m["class"]
        k = (c[0][0], tuple(c[0][1]), c[1])
        meta[k] = m

    existence = []
    for k in remaining:
        m = meta[k]
        existence.append({
            "order": k[0], "cycle_type": list(k[1]), "trace": k[2],
            "size": matched[k]["size"],
            "s6_type": m.get("s6_type"), "min_q": m.get("min_q"),
            "status": "existence-only (general-position six-point configuration, K2593; no explicit cubic)",
        })

    out = {
        "n_classes": 25,
        "n_explicit_cubic": len(explicit),
        "n_existence_only": len(existence),
        "n_explicit_f2": len(f2),
        "n_explicit_f3": 3,
        "n_explicit_f9": 1,
        "explicit": [{"order": k[0], "cycle_type": list(k[1]), "trace": k[2],
                      "size": matched[k]["size"], "how": v}
                     for k, v in sorted(explicit.items())],
        "existence_only": existence,
    }
    with open(os.path.join(HERE, "output", "realisation_status.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("explicit:", len(explicit), "| existence-only:", len(existence))
    for e in existence:
        print("  ", e["order"], e["cycle_type"], "trace", e["trace"], "size", e["size"],
              "| s6_type", e["s6_type"], "min_q", e["min_q"])


if __name__ == "__main__":
    main()
