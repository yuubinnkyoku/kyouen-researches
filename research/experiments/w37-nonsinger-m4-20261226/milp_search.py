"""HiGHS MILP probes for line-side m=4 covers (wplane indexing).

400 binary variables y_L, 400 equality rows A y = 4*1 (each point on 4 chosen
lines), optional y_0=1 through variable lower bound. A random linear objective
(or zero objective) is used purely to steer the MIP search; any feasible
integer point is a valid cover.
"""
from __future__ import annotations

import argparse
import json
import time
from collections import Counter

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csc_matrix

import common as C


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--time", type=float, default=30.0)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--objective", default="random", choices=["zero", "random", "ones", "singer_neg"])
    ap.add_argument("--fix0", type=int, default=1, help="fix y_0 to this value (1 breaks complement symmetry)")
    ap.add_argument("--presolve", default="on", choices=["on", "off"])
    ap.add_argument("--mip-heuristics", default=None, help="optional highs option pass")
    ap.add_argument("--disp", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    G = C.build()
    S = C.load_singer(G)
    known = C.load_known_2covers(G)
    known_hashes = {C.cover_hash(c["lines"]): c["id"] for c in S["covers"]}
    A = np.zeros((400, 400), dtype=np.int8)  # rows points, cols lines
    for L, pts in enumerate(G["iso_lines"]):
        for p in pts:
            A[p, L] = 1
    rng = np.random.default_rng(args.seed)
    if args.objective == "zero":
        c = np.zeros(400)
    elif args.objective == "random":
        c = rng.normal(size=400)
    elif args.objective == "ones":
        c = np.ones(400)
    else:
        c = np.zeros(400)
        c[S["covers"][int(rng.integers(12))]["lines"]] = -1.0
        c += rng.normal(scale=0.01, size=400)
    lb = np.zeros(400)
    ub = np.ones(400)
    lb[0] = ub[0] = args.fix0
    constr = LinearConstraint(csc_matrix(A), np.full(400, 4.0), np.full(400, 4.0))
    opts = {"time_limit": float(args.time), "presolve": args.presolve == "on", "disp": bool(args.disp)}
    t1 = time.time()
    res = milp(c=c, integrality=np.ones(400), bounds=Bounds(lb, ub), constraints=constr, options=opts)
    dur = time.time() - t1
    def _opt_float(name):
        v = getattr(res, name, None)
        return None if v is None else float(v)

    nodes = getattr(res, "mip_node_count", None)
    out = {
        "experiment": "w37-nonsinger-m4-20261226",
        "tag": args.tag,
        "engine": "scipy.optimize.milp / HiGHS",
        "params": vars(args),
        "status": int(res.status),
        "status_text": str(res.message),
        "mip_node_count": None if nodes is None else int(nodes),
        "mip_gap": _opt_float("mip_gap"),
        "mip_dual_bound": _opt_float("mip_dual_bound"),
        "solve_s": round(dur, 3),
        "wall_s": round(time.time() - t0, 3),
        "solutions": [],
    }
    print(f"[{args.tag}] status={res.status} ({res.message}) solve_s={dur:.3f} nodes={out['mip_node_count']} fun={res.fun} mip_gap={out['mip_gap']} dual={out['mip_dual_bound']}", flush=True)
    if res.x is not None:
        x = res.x
        intdev = float(np.max(np.abs(x - np.round(x))))
        out["max_int_deviation"] = intdev
        if intdev < 1e-6:
            lines = sorted(int(L) for L in np.flatnonzero(np.round(x) > 0.5))
            ok, info = C.verify_lines_load(G, lines, 4, 200)
            h = C.cover_hash(lines)
            ov = {k: len(set(lines) & set(known[k])) for k in known}
            rec = {"hash": h, "lines": lines, "ok": ok, "load_hist": info["load_hist"], "known_match": known_hashes.get(h), "overlap_known2": ov}
            out["solutions"].append(rec)
            print(f"[{args.tag}] x: ok={ok} size={len(lines)} hash={h} known={known_hashes.get(h)} ov={ov}", flush=True)
    C.OUT.mkdir(exist_ok=True)
    with open(C.OUT / f"milp_{args.tag}.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
