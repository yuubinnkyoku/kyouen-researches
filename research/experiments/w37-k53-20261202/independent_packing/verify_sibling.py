"""Independent cross-check against the sibling experiment:
  (1) my W(3,7) board is *identical* to the sibling's board_w37 (as a point-line set);
  (2) the sibling's k = 55 blocking witness really is a blocking set -> tau <= 55,
      i.e. max|D| >= 345, reproduced on my own board;
  (3) the complement D (345 points) is line-free.
"""
import json
import os

import board as B

HERE = os.path.dirname(os.path.abspath(__file__))
SIB = os.path.join(HERE, "..", "..", "w37-small-blocking-20261202")


def main():
    pts, lines = B.load(os.path.join(HERE, "board_w37.json"))
    mine = {frozenset(L) for L in lines}
    pidx = {p: i for i, p in enumerate(pts)}

    sib = json.load(open(os.path.join(SIB, "w37.json")))
    spts = [tuple(p) for p in sib["points"]]
    smap = [pidx[B.canon(p)] for p in spts]
    out = {"sibling_points": len(spts), "bijection": len(set(smap)) == len(spts)}
    slines = {frozenset(smap[i] for i in L) for L in sib["lines"]}
    out["sibling_lines"] = len(slines)
    out["boards_identical"] = (slines == mine)
    out["intersection_size"] = len(slines & mine)

    wit = json.load(open(os.path.join(SIB, "witness_k55_ilp_twopencil.json")))
    C = {smap[i] for i in wit["points"]}
    out["witness_size"] = len(C)
    out["witness_blocks"] = all(len(C & set(L)) >= 1 for L in lines)
    out["witness_min_line_hit"] = min(len(C & set(L)) for L in lines)
    D = set(range(len(pts))) - C
    out["complement_size"] = len(D)
    out["complement_max_line"] = max(len(D & set(L)) for L in lines)
    out["complement_line_free"] = out["complement_max_line"] <= 7
    out["sum_deficit"] = sum(8 - len(D & set(L)) for L in lines)
    with open(os.path.join(HERE, "verify_sibling.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
