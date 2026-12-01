"""Two independent verifications of a partial ovoid (a set of board point indices).

(1) from coordinates: every point is an isotropic vector and B(x,y) != 0 for all
    distinct pairs  (B is rebuilt here from the definition, no board is used);
(2) from the board file research/experiments/tau-q7-and-w35-census-20261202/
    w37_board.txt alone: every one of its 400 lines contains at most one witness
    point.

Usage: python -B verify.py TAG   (reads milp_TAG.json, uses witness_board_points)
"""
from __future__ import annotations

import json
import sys

import k1vt as K


def verify_coords(idxs, q=7):
    """idxs: indices into the sorted canonical point list; rebuild the vectors."""
    import itertools
    pts = sorted({K.canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
    vecs = [pts[i] for i in idxs]
    assert len(set(vecs)) == len(vecs), "duplicate points"
    out = {"count": len(vecs), "q": q,
           "nonzero": all(any(v) for v in vecs),
           "isotropic": all(K.bf(v, v, q) == 0 for v in vecs),
           "pairs": len(vecs) * (len(vecs) - 1) // 2,
           "orthogonal_pairs": 0}
    for a in range(len(vecs)):
        for b in range(a + 1, len(vecs)):
            if K.bf(vecs[a], vecs[b], q) == 0:
                out["orthogonal_pairs"] += 1
    out["ok"] = (out["nonzero"] and out["isotropic"]
                 and out["orthogonal_pairs"] == 0)
    out["vectors"] = [list(v) for v in vecs]
    return out


def verify_board_file(idxs, path):
    with open(path) as f:
        first = f.readline().split()
        npts, nlines = int(first[0]), int(first[1])
        lines = [[int(x) for x in ln.split()] for ln in f if ln.strip()]
    S = set(idxs)
    hist = {}
    bad = []
    for L in lines:
        c = sum(1 for p in L if p in S)
        hist[c] = hist.get(c, 0) + 1
        if c > 1:
            bad.append(L)
    return {"board_points": npts, "board_lines": len(lines),
            "line_histogram": {str(k): v for k, v in sorted(hist.items())},
            "lines_with_2plus": len(bad), "ok": len(bad) == 0}


if __name__ == "__main__":
    tag = sys.argv[1]
    with open(f"milp_{tag}.json") as f:
        d = json.load(f)
    idxs = d["witness_board_points"]
    res = {"tag": tag,
           "size_in_H": len(idxs),
           "K1_lower_bound": 1 + len(idxs),
           "alpha_H_lower_bound": len(idxs),
           "coords": verify_coords(idxs)}
    res["coords"].pop("vectors")
    res["board_file"] = verify_board_file(
        idxs, "../../tau-q7-and-w35-census-20261202/w37_board.txt")
    res["ok"] = res["coords"]["ok"] and res["board_file"]["ok"]
    with open(f"verify_{tag}.json", "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))
