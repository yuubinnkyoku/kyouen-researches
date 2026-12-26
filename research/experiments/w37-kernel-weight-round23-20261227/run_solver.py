#!/usr/bin/env python3
"""One bounded solver arm for normalized signed-kernel CNF at bound S."""
from __future__ import annotations

import argparse
import gzip
import json
import threading
import time
from collections import Counter
from pathlib import Path

from pysat.solvers import Solver

from cnf_model import build_direct, build_totalizer, decode_model
import common

HERE = Path(__file__).resolve().parent


def verify_signed(pos, neg, lines, through, *, S):
    pos, neg = sorted(map(int, pos)), sorted(map(int, neg))
    lp = [0] * len(through)
    ln = [0] * len(through)
    for l in pos:
        for p in lines[l]:
            lp[p] += 1
    for l in neg:
        for p in lines[l]:
            ln[p] += 1
    out = dict(
        distinct_in_range=(len(pos) == len(set(pos)) and len(neg) == len(set(neg))
                           and all(0 <= l < len(lines) for l in pos + neg)),
        disjoint=not (set(pos) & set(neg)), support=len(pos) + len(neg),
        possize=len(pos), negsize=len(neg), equal_loads=lp == ln,
        normalized=bool(pos and pos[0] == 0 and 0 not in neg),
        plus_load_hist=dict(sorted(Counter(lp).items())),
        minus_load_hist=dict(sorted(Counter(ln).items())),
    )
    out["Mx_zero"] = out["equal_loads"]
    out["x_in_minus1_0_1"] = out["disjoint"] and out["distinct_in_range"]
    out["support_le_S"] = out["support"] <= S
    out["ok"] = bool(out["distinct_in_range"] and out["disjoint"] and out["equal_loads"]
                     and out["normalized"] and out["support"] > 0 and out["support"] <= S)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--encoding", choices=["direct", "totalizer"], required=True)
    ap.add_argument("--solver", required=True)
    ap.add_argument("--S", type=int, default=40)
    ap.add_argument("--secs", type=float, required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--proof", action="store_true")
    args = ap.parse_args()
    results_dir = HERE / "results"
    proofs_dir = HERE / "proofs"
    results_dir.mkdir(exist_ok=True)
    proofs_dir.mkdir(exist_ok=True)
    status_path = results_dir / f"{args.tag}.json"
    status_path.write_text(json.dumps(dict(tag=args.tag, state="building", encoding=args.encoding,
                                           solver=args.solver, S=args.S, limit_s=args.secs)) + "\n")
    t0 = time.time()
    pts, lines, through, _ = common.get_geom()
    builder = build_direct if args.encoding == "direct" else build_totalizer
    m = builder(through, 400, args.S, normalize_line=0, individual_bounds=None)
    build_s = time.time() - t0
    rec = dict(tag=args.tag, encoding=args.encoding, solver=args.solver, S=args.S,
               limit_s=args.secs, nvars=m.top, nclauses=len(m.clauses),
               aux=m.aux["individual_bounds"], regular=m.aux["regular"], build_s=round(build_s, 3))
    print(json.dumps({**rec, "state": "built"}), flush=True)
    status_path.write_text(json.dumps({**rec, "state": "solving"}) + "\n")
    solver = Solver(name=args.solver, bootstrap_with=m.clauses, with_proof=bool(args.proof))
    timer = threading.Timer(args.secs, lambda: solver.interrupt())
    timer.daemon = True
    timer.start()
    t = time.time()
    res = None
    err = None
    try:
        res = solver.solve_limited(expect_interrupt=True)
    except Exception as exc:  # recorded, never reported as SAT/UNSAT
        err = repr(exc)
    finally:
        timer.cancel()
        wall = time.time() - t
        status = "SAT" if res is True else ("UNSAT" if res is False else "UNKNOWN")
        rec.update(state="finished", status=status, solve_s=round(wall, 3), total_s=round(time.time() - t0, 3))
        if err:
            rec["error"] = err
        try:
            stats = solver.accum_stats()
            rec["stats"] = {str(k): int(v) for k, v in stats.items() if isinstance(v, (int, bool))}
        except Exception as exc:
            rec["stats_error"] = repr(exc)
        if res is True:
            model = solver.get_model()
            pos, neg = decode_model(m, model)
            ver = verify_signed(pos, neg, lines, through, S=args.S)
            rec["pos"] = pos
            rec["neg"] = neg
            rec["verification"] = ver
            if ver["ok"]:
                found = dict(tag=args.tag, encoding=args.encoding, solver=args.solver, S=args.S,
                             pos=pos, neg=neg, verification=ver, meta={k: v for k, v in rec.items() if k not in ("pos", "neg", "verification")})
                (HERE / f"FOUND_{args.tag}.json").write_text(json.dumps(found, indent=1) + "\n")
                print("SAT_FOUND_VERIFIED", json.dumps(dict(tag=args.tag, support=ver["support"], possize=ver["possize"],
                                                               negsize=ver["negsize"], plus_load_hist=ver["plus_load_hist"])), flush=True)
            else:
                print("SAT_MODEL_FAILED_VERIFICATION", json.dumps(ver), flush=True)
        elif res is False:
            print("UNSAT", args.tag, flush=True)
            if args.proof:
                try:
                    proof = solver.get_proof()
                    if proof:
                        proof_path = proofs_dir / f"{args.tag}.drup.gz"
                        with gzip.open(proof_path, "wt", encoding="ascii") as f:
                            f.write("\n".join(proof) + "\n")
                        rec["proof_path"] = str(proof_path.relative_to(HERE))
                        rec["proof_lines"] = len(proof)
                except Exception as exc:
                    rec["proof_error"] = repr(exc)
        else:
            print("UNKNOWN", args.tag, "wall", rec["solve_s"], "stats", rec.get("stats"), flush=True)
        solver.delete()
        status_path.write_text(json.dumps(rec, indent=1) + "\n")
        print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
