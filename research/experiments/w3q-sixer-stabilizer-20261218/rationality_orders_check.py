"""Terminology check: the 'exponent' field in the rationality JSONs is the MAX ORDER (K3013).

K3010-K3012 reported an "exponent" column for W(F4), W(B5), W(B6), W(D5), W(D6),
W(H4), W(E7), W(B7), W(D7).  In the JSONs the field named "exponent" was set to
max(orders) (= max element order), NOT the group-theoretic exponent
exponent(G) = lcm of element orders.

This script recomputes both quantities from the stored order sets:
  - from crystallographic_rationality.json (F4, B5, B6, D5, D6),
  - from h4_rationality.json (H4),
  - from weyl_e7_rationality.json (E7, B7, D7),
  - for W(E6) from field_spectrum.json (all 25 class orders).
It verifies that the stored "exponent" equals max(orders) (not lcm), and
records the true exponent lcm.

Writes output/rationality_orders_check.json.
"""
import json
import os
from functools import reduce
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def lcm(a, b):
    return a * b // gcd(a, b)


def main():
    cr = json.load(open(os.path.join(OUT, "crystallographic_rationality.json"), encoding="utf-8"))
    h4 = json.load(open(os.path.join(OUT, "h4_rationality.json"), encoding="utf-8"))
    e7 = json.load(open(os.path.join(OUT, "weyl_e7_rationality.json"), encoding="utf-8"))
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))

    rows = {}
    for k in ("W(F4)", "W(B5)", "W(B6)", "W(D5)", "W(D6)"):
        r = cr["results"][k]
        rows[k] = {"orders": r["orders"], "max_order": r["max_order"],
                   "exponent_lcm": r["exponent_lcm"],
                   "stored_exponent_field": r["exponent"]}
    rows["W(H4)"] = {"orders": h4["orders"], "max_order": max(h4["orders"]),
                     "exponent_lcm": reduce(lcm, h4["orders"], 1),
                     "stored_exponent_field": h4["exponent"]}
    for k in ("W(E7)", "W(B7)", "W(D7)"):
        r = e7[k]
        rows[k] = {"orders": r["orders"], "max_order": max(r["orders"]),
                   "exponent_lcm": reduce(lcm, r["orders"], 1),
                   "stored_exponent_field": r["exponent"]}
    orders_e6 = sorted(set(r["order"] for r in fs["per_class"]))
    rows["W(E6)"] = {"orders": orders_e6, "max_order": max(orders_e6),
                     "exponent_lcm": reduce(lcm, orders_e6, 1),
                     "stored_exponent_field": None}

    # self-consistency of the "exponent" field = max order (for rows that store it)
    field_is_max = all(rows[k]["stored_exponent_field"] == rows[k]["max_order"]
                       for k in rows if rows[k]["stored_exponent_field"] is not None)
    field_is_lcm = all(rows[k]["stored_exponent_field"] == rows[k]["exponent_lcm"]
                       for k in rows if rows[k]["stored_exponent_field"] is not None)
    distinct = all(rows[k]["max_order"] != rows[k]["exponent_lcm"] for k in rows)

    checks = {
        "stored_exponent_field_equals_max_order": field_is_max,
        "stored_exponent_field_is_not_lcm": not field_is_lcm,
        "max_order_differs_from_exponent_for_all_rows": distinct,
        "E6_max_order_12_exponent_360": rows["W(E6)"]["max_order"] == 12
                                        and rows["W(E6)"]["exponent_lcm"] == 360,
        "E7_max_order_30_exponent_2520": rows["W(E7)"]["max_order"] == 30
                                        and rows["W(E7)"]["exponent_lcm"] == 2520,
        "H4_max_order_30_exponent_60": rows["W(H4)"]["max_order"] == 30
                                       and rows["W(H4)"]["exponent_lcm"] == 60,
        "B7_D7_max_order_24_exponent_840": rows["W(B7)"]["max_order"] == 24
                                           and rows["W(B7)"]["exponent_lcm"] == 840
                                           and rows["W(D7)"]["max_order"] == 24
                                           and rows["W(D7)"]["exponent_lcm"] == 840,
    }
    out = {
        "note": "JSON field 'exponent' = max element order; true exponent = lcm(orders).",
        "rows": rows,
        "checks": checks,
    }
    with open(os.path.join(OUT, "rationality_orders_check.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for k, r in rows.items():
        print("%-8s max=%-3d lcm=%-5d stored=%s" % (
            k, r["max_order"], r["exponent_lcm"], r["stored_exponent_field"]))
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
