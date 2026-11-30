"""Independent enumeration of the m=2 ovoids (hemisystems) of W(3,3).

The items state 432 such sets (K1472 table row W(3,3) "1, 432, 1", K1472 L169
"432 個のヘミシステム", and cis_ranks.json / independent_gq both record 432).
This enumerates them from scratch with the audit's own DFS.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "w33_hemisystem_census.json"

spec = importlib.util.spec_from_file_location("s14", HERE / "s14_extra.py")
s14 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s14)


def main():
    pts, lines, B = s14.board_w3q(3)
    st = s14.w3q_structure(pts, lines, B, 3)
    sols, nodes = s14.search_m_ovoid(40, st["line_sets"], st["lines_of_point"], 2,
                                     max_sols=100000, cap_nodes=5_000_000)
    distinct = len(set(sols))
    out = {"board": "W(3,3)", "v": len(pts), "b": len(lines), "m": 2,
           "solutions": len(sols), "distinct": distinct, "nodes": nodes,
           "matches_432": distinct == 432,
           "recorded": {"cis_ranks.json": 432, "independent_gq": 432}}
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf8")
    print(json.dumps(out, indent=1))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
