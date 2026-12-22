"""Assemble the canonical explicit-witness table for all 25 Frobenius classes (K2943).

Sources:
  * 16 census F2 witnesses: output/census_f2.json["witnesses"] (skip 'inconsistent')
  * 2 constructed F2 cubics: output/model.json["constructed"] (keys are S6 orbit types;
    their class is identified from the recorded point counts via census.class_table())
  * 4 F3 witnesses: f3_witness.json, f3_witness_6_4_3.json, f3_witness_3_3.json, f3_witness_4_2.json
  * 1 F4: Fermat x^3+y^3+z^3+w^3 (identity class)
  * 1 F5: f5_witness_2_2_1_1.json
  * 1 F9: the F3 (4,4^6 1^3) witness viewed over F9 (base change; same integer coefficients)

Each entry is re-checked: #X(F_q) at its defining field must equal q^2 + 1 + q*trace.

Writes output/witness_table.json.
"""
import json
import os

import census
import fast_count

HERE = os.path.dirname(os.path.abspath(__file__))


def ct_parse(s):
    parts = []
    for tok in s.split():
        if "^" in tok:
            a, b = tok.split("^")
            parts += [int(a)] * int(b)
        else:
            parts.append(int(tok))
    return tuple(sorted(parts, reverse=True))


def main():
    entries = {}

    def add(key, field, coeffs, source):
        assert key not in entries, key
        entries[key] = {"order": key[0], "cycle_type": list(key[1]), "trace": key[2],
                        "field": field, "coefficients": list(coeffs), "source": source}

    cf2 = json.load(open(os.path.join(HERE, "output", "census_f2.json")))["witnesses"]
    for k, v in cf2.items():
        if isinstance(k, str) and k.startswith("('inconsistent'"):
            continue
        cl = v["class"]
        key = (cl["order"], tuple(cl["cycle_type"]), cl["trace"])
        add(key, 2, v["coefficients"], "census_f2 witness")

    model = json.load(open(os.path.join(HERE, "output", "model.json")))
    table = census.class_table()
    for lam, rec in model["constructed"].items():
        cnts = rec["counts"]
        t1 = (cnts[0] - 5) // 2
        t2 = (cnts[1] - 17) // 4
        t3 = (cnts[2] - 65) // 8
        t4 = (cnts[3] - 257) // 16
        cl = table[(t1, t2, t3, t4)]
        key = (cl["order"], tuple(cl["cycle_type"]), cl["trace"])
        # convert terms [[exp, coeff], ...] to the census.MONO coefficient vector
        t = {tuple(e): c for e, c in rec["terms"]}
        coeffs = [t.get(tuple(e), 0) for e in census.MONO]
        add(key, 2, coeffs, "K2901 constructed cubic (lam %s)" % lam)

    for fname, fld in (("f3_witness.json", 3), ("f3_witness_6_4_3.json", 3),
                       ("f3_witness_3_3.json", 3), ("f3_witness_4_2.json", 3)):
        d = json.load(open(os.path.join(HERE, "output", fname)))
        cl = d["class"]
        key = (cl["order"], ct_parse(cl["cycle_type"]), cl["trace"])
        add(key, fld, d["coefficients"], fname)

    d5 = json.load(open(os.path.join(HERE, "output", "f5_witness_2_2_1_1.json")))
    cl = d5["class"]
    add((cl["order"], ct_parse(cl["cycle_type"]), cl["trace"]), 5, d5["coefficients"],
        "f5_witness_2_2_1_1.json")

    ferm = [1 if sorted(e) == [0, 0, 0, 3] else 0 for e in census.MONO]
    add((1, (1,) * 27, 7), 4, ferm, "Fermat x^3+y^3+z^3+w^3 over F4")

    d3 = json.load(open(os.path.join(HERE, "output", "f3_witness.json")))
    tgt = json.load(open(os.path.join(HERE, "output", "last_class_by_base_change.json")))["target"]
    add((tgt["order"], ct_parse(tgt["cycle_type"]), tgt["trace"]), 9, d3["coefficients"],
        "base change of f3_witness (4,4^6 1^3) to F9 -> target class (square of the F3 class)")

    assert len(entries) == 25, len(entries)

    # verify #X(F_field) = q^2 + 1 + q*trace for every witness
    rows = []
    ok = 0
    for key, e in sorted(entries.items(), key=lambda kv: (kv[0][0], kv[0][2])):
        q = e["field"]
        f = {tuple(ex): c for ex, c in zip(census.MONO, e["coefficients"]) if c}
        n = fast_count.count_points_fast(q, f)
        expect = q * q + 1 + q * e["trace"]
        good = (n == expect)
        ok += good
        e2 = dict(e)
        e2["points_F"] = n
        e2["points_expected"] = expect
        e2["points_ok"] = good
        rows.append(e2)

    out = {"n": len(rows), "all_points_ok": ok == 25, "witnesses": rows}
    with open(os.path.join(HERE, "output", "witness_table.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("entries", len(rows), "points ok", ok)
    for r in rows:
        print(r["order"], "".join(map(str, r["cycle_type"]))[:20], r["trace"],
              "F%d" % r["field"], "n=%d" % r["points_F"], r["points_ok"])


if __name__ == "__main__":
    main()
