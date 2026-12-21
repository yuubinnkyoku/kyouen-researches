"""Two independent verifications of the 31-point set in G1 (=> K(1) >= 33).

(1) coordinates: rebuild the point vectors from F_7^4 and check B(x,y) != 0 for all
    528 pairs plus nonzero/isotropic;
(2) board file only: each of the 400 lines of w37_board.txt contains at most one of
    the points.
"""
from __future__ import annotations

import json

import k1vt as K
from verify import verify_board_file, verify_coords

d = json.load(open("witness_g1.json"))
idxs = d["witness_board_points"]
res = {"source": "witness_g1.json", "size_in_H": len(idxs),
       "K1_lower_bound": 1 + 1 + len(idxs),
       "coords": verify_coords(idxs),
       "board_file": verify_board_file(
           idxs, "../../tau-q7-and-w35-census-20261202/w37_board.txt")}
res["coords"].pop("vectors")
res["ok"] = res["coords"]["ok"] and res["board_file"]["ok"]
json.dump(res, open("verify_g1_witness.json", "w"), indent=1)
print(json.dumps(res, indent=1))
