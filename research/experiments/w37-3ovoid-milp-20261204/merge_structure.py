"""Attach the exact LP-relaxation structure to result.json.

Run after attack_3ovoid.py so the merge is not overwritten by the driver's later
result.json writes.
"""

from __future__ import annotations

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "result.json")


def main() -> None:
    with open(RES, encoding="utf-8") as fh:
        res = json.load(fh)
    with open(os.path.join(HERE, "lp_structure.json"), encoding="utf-8") as fh:
        struct = json.load(fh)

    lp = res["stages"].setdefault("lp_relaxation", {})
    lp["structure"] = struct
    lp["corrected_interpretation"] = struct["verdict_on_brief_premise"]
    lp.pop("comment", None)
    res["stages"]["lp_relaxation"] = lp
    res["stages"]["lp_relaxation"]["brief_premise_holds"] = False

    with open(RES, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
        fh.write("\n")
    print("merged lp_structure into result.json; stages:",
          list(res["stages"].keys()))


if __name__ == "__main__":
    main()
