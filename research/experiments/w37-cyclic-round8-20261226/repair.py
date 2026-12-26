"""Exact bounded repair of a 100-line H-invariant seed S0 into a valid 2-cover.

Variables r_l (l in S0, removal) and a_l (l outside S0, addition), binary.
For every point p: load0[p] - sum_{l in S0,p in l} r_l + sum_{l not in S0,p in l} a_l = 2.
This implies sum r = sum a automatically; we add it explicitly. t=sum r is
the number of removals (= additions), Hamming distance = 2t.

Modes: --fixed-t t tests exact t; --optimize minimizes t with upper bound.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402
OUT = HERE / "output"


def repair(S0, lines, through, tmax=8, mode="optimize", time_limit=10.0, workers=8, seed=1, extra_constraints=None):
    S0 = sorted(int(x) for x in S0)
    S0set = set(S0)
    loads0 = [0] * common.P
    for l in S0:
        for p in lines[l]:
            loads0[p] += 1
    model = cp_model.CpModel()
    r = {l: model.NewBoolVar(f"r_{l}") for l in S0}
    a = {l: model.NewBoolVar(f"a_{l}") for l in range(common.NL) if l not in S0set}
    for p in range(common.P):
        rv = [r[l] for l in S0 if p in lines[l]]  # lines list sorted; p membership
        av = [a[l] for l in through[p] if l not in S0set]
        model.Add(sum(av) - sum(rv) + loads0[p] == 2)
    sumr = sum(r.values())
    suma = sum(a.values())
    model.Add(sumr == suma)
    if extra_constraints:
        extra_constraints(model, r, a)
    if mode == "optimize":
        model.Add(sumr <= tmax)
        model.Minimize(sumr)
    else:
        model.Add(sumr == tmax)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(time_limit)
    solver.parameters.num_search_workers = int(workers)
    solver.parameters.random_seed = int(seed)
    t0 = time.time()
    status = solver.Solve(model)
    status_name = solver.StatusName(status)
    out = {"status": status_name, "mode": mode, "tmax": tmax, "seconds": round(time.time() - t0, 3),
           "seed": seed, "workers": workers}
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        R = sorted(l for l, v in r.items() if solver.Value(v))
        A = sorted(l for l, v in a.items() if solver.Value(v))
        S = sorted((S0set - set(R)) | set(A))
        out.update({"R": R, "A": A, "t": len(R), "size": len(S), "lines": S})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default=str(OUT / "pilot_raw.jsonl"))
    ap.add_argument("--idx", type=int, required=True)
    ap.add_argument("--mode", default="optimize", choices=["optimize", "fixed"])
    ap.add_argument("--t", type=int, default=10)
    ap.add_argument("--time-limit", type=float, default=20.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--tag", default="repair")
    args = ap.parse_args()
    lines, through, perms, adj = common.load_tools()
    rec = None
    for ln in open(args.raw):
        rr = json.loads(ln)
        if rr["idx"] == args.idx:
            rec = rr
    assert rec is not None
    S0 = rec["solution_lines"]
    t0 = time.time()
    res = repair(S0, lines, through, tmax=args.t, mode=args.mode, time_limit=args.time_limit,
                 workers=args.workers, seed=args.seed)
    res["seed_idx"] = args.idx
    res["seed_order"] = rec["order"]
    res["seed_orbit_signature"] = rec["orbit_signature_desc"] if "orbit_signature_desc" in rec else rec["orbit_sizes_desc"]
    res["seed_defect"] = rec.get("reported_defect")
    res["seed_overlap_Y0"] = rec.get("solution_check", {}).get("overlap_Y0")
    res["seed_lines_sha256"] = hashlib.sha256(",".join(map(str, S0)).encode()).hexdigest()
    print(json.dumps({k: v for k, v in res.items() if k not in ("lines", "R", "A", "seed_orbit_signature")}, indent=1), flush=True)
    if "lines" in res:
        cls = common.classify_cover(res["lines"], lines, adj)
        res["solution_check"] = cls
        print("CHECK", json.dumps({k: cls[k] for k in ("all_loads_2", "profile_label", "overlap_Y0", "disjoint_Y0", "nonadjacent_compact", "sha256_sorted_csv")}), flush=True)
        if cls["profile_label"] == "NEW_profile" or cls["disjoint_Y0"]:
            res["CANDIDATE_FLAG"] = True
        # save full record
        common.save_json(OUT / f"{args.tag}_idx{args.idx}_{args.mode}_t{args.t}_seed{args.seed}.json", res)
    else:
        common.save_json(OUT / f"{args.tag}_idx{args.idx}_{args.mode}_t{args.t}_seed{args.seed}_incomplete.json", res)


if __name__ == "__main__":
    main()
