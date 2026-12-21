"""Climb n = 143, 144, ... and independently verify every level.

Each level: fixed-n tabu at n = |seed| + 1 seeded with the previous level, then
verify.py's naive raw-text recount.  Stops at the first level that fails.

Usage: python climb.py --start wils62.json --top 150 --steps 40000 --seed 101
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np

import common as K
import tabu as T
import verify as V


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", default="wils62.json")
    ap.add_argument("--top", type=int, default=150)
    ap.add_argument("--steps", type=int, default=40000)
    ap.add_argument("--seed", type=int, default=101)
    ap.add_argument("--tag", default="climb")
    ap.add_argument("--wE", type=int, default=4)
    args = ap.parse_args()

    nraw, mraw, rawlines = V.load_raw()
    LINES, INC, LT = K.load_board()
    with open(args.start, "r", encoding="utf-8") as f:
        cur = sorted(json.load(f)["points"])
    chk = K.verify_set(cur, LINES, INC)
    print(f"start {args.start}: size {len(cur)} hist {chk['line_hist']} "
          f"3safe {chk['three_safe']}", flush=True)
    assert chk["three_safe"], "seed is not 3-safe"

    eng = T.Tabu(LINES, INC, LT, seed=args.seed)
    for n in range(len(cur) + 1, args.top + 1):
        res = eng.run(n, args.steps, init_pts=cur, stall=300, kick=8, wE=args.wE,
                      verbose=False, cols_t=2, cols_min=40)
        if res["best_excess"] != 0:
            print(f"n={n}: FAILED, best excess {res['best_excess']} "
                  f"after {res['moves']} moves", flush=True)
            break
        pts = res["best_points"]
        r = V.check(pts, nraw, mraw, rawlines)      # naive raw-text recount
        print(f"n={n}: found {r['size']} points, hist {r['line_hist']}, "
              f"3safe {r['three_safe']}, incidence_ok {r['incidence_ok']}, "
              f"deficit {r['deficit_sum']} ({res['moves']} moves)", flush=True)
        if not (r["three_safe"] and r["incidence_ok"] and r["size"] == n):
            print("   *** independent verification FAILED ***", flush=True)
            break
        out = f"{args.tag}_{n}.json"
        K.write_json({
            "kind": "w37_3safe_witness", "board": K.BOARD_PATH, "size": r["size"],
            "line_hist": r["line_hist"], "max_line_count": r["max_line_count"],
            "points": pts, "verification": r,
            "search": {"method": "fixed-n tabu (energy wE*excess - lowk) climbing",
                       "seed": args.seed, "wE": args.wE,
                       "start": args.start, "moves_at_level": res["moves"]},
        }, out)
        print(f"   -> wrote {out}", flush=True)
        cur = pts


if __name__ == "__main__":
    main()
