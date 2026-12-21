"""Which level reveals the eight count-inconsistent surfaces from the F_2 census?

K2900 found eight surfaces whose point counts match no class, and one of them is singular only
over F_16.  K2596 says four levels always suffice, so every one of the eight should be caught
by the level-4 scan.  This checks all eight and records the first level that catches each.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R130 = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
for path in (R130, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import census  # noqa: E402
import singularity  # noqa: E402


def main():
    with open(os.path.join(HERE, "output", "census_f2.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    rows = []
    for key, w in data["witnesses"].items():
        if not key.startswith("('inconsistent'"):
            continue
        terms = [(tuple(e), c) for e, c in zip(census.MONO, w["coefficients"]) if c]
        first = None
        for q in (2, 4, 8, 16):
            pt = singularity.singular_over(q, terms)
            if pt is not None:
                first = {"q": q, "point": pt}
                break
        rows.append({"power_sums": w["power_sums"], "first_singular": first,
                     "coefficients": w["coefficients"]})
    levels = {}
    for r in rows:
        k = str(r["first_singular"]["q"]) if r["first_singular"] else "none within 4 levels"
        levels[k] = levels.get(k, 0) + 1
    return {"total": len(rows), "first_level": levels, "rows": rows}


if __name__ == "__main__":
    out = main()
    print("inconsistent surfaces:", out["total"])
    print("first singular level:", out["first_level"])
    for r in out["rows"]:
        print("   sums", r["power_sums"], "-> first singular at", r["first_singular"])
    with open(os.path.join(HERE, "output", "inconsistent_levels.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
