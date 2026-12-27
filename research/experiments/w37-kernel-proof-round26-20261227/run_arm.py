#!/usr/bin/env python3
"""Round26 bounded solver arm for the copied, verified signed-kernel CNFs.

Builds the exact direct/totalizer CNF from the byte-identical tracked builder,
runs one solver arm with a wall-clock interrupt, independently verifies any SAT
model, saves optional DRUP proof on UNSAT, and exits via os._exit after writing
the final JSON (to avoid native teardown anomalies observed in round23).
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import sys
import threading
import time
import traceback
from collections import Counter
from pathlib import Path

from pysat.solvers import Solver

from cnf_model import build_direct, build_totalizer, decode_model
import common

HERE = Path(__file__).resolve().parent
EXPECTED = {
    ("direct", 40): (11592, 306674),
    ("totalizer", 40): (29192, 177874),
}


def verify_model(model, pos, neg, m, lines, through, *, S):
    """Independent SAT check: all clauses satisfied + Mx=0 + ternary/support."""
    pos, neg = sorted(map(int, pos)), sorted(map(int, neg))
    vals = {abs(x) for x in model}
    pos_vals = {abs(x): x > 0 for x in model}
    lp = [0] * len(through)
    ln = [0] * len(through)
    for l in pos:
        for p in lines[l]:
            lp[p] += 1
    for l in neg:
        for p in lines[l]:
            ln[p] += 1
    unsat_clauses = 0
    for c in m.clauses:
        if not any(pos_vals.get(abs(lit), False) == (lit > 0) for lit in c):
            unsat_clauses += 1
            if unsat_clauses >= 5:
                break
    out = dict(
        distinct_in_range=(len(pos) == len(set(pos)) and len(neg) == len(set(neg))
                           and all(0 <= l < len(lines) for l in pos + neg)),
        disjoint=not (set(pos) & set(neg)),
        support=len(pos) + len(neg), possize=len(pos), negsize=len(neg),
        equal_loads=lp == ln, Mx_zero=lp == ln,
        normalized=bool(pos and pos[0] == 0 and 0 not in neg),
        plus_load_hist=dict(sorted(Counter(lp).items())),
        minus_load_hist=dict(sorted(Counter(ln).items())),
        all_clauses_satisfied=(unsat_clauses == 0),
        model_vars=len(model),
    )
    out["x_in_minus1_0_1"] = out["disjoint"] and out["distinct_in_range"]
    out["support_le_S"] = out["support"] <= S
    out["ok"] = bool(out["distinct_in_range"] and out["disjoint"] and out["equal_loads"]
                     and out["normalized"] and out["support"] > 0 and out["support"] <= S
                     and out["all_clauses_satisfied"])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--encoding", choices=["direct", "totalizer"], required=True)
    ap.add_argument("--solver", required=True)
    ap.add_argument("--S", type=int, default=40)
    ap.add_argument("--secs", type=float, required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--proof", action="store_true")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--config", default=None, help="JSON dict of solver parameters")
    ap.add_argument("--mode", choices=["auto", "timer", "budget", "plain"], default="auto",
                    help="timer=solver.interrupt via threading.Timer; budget=conf_budget+solve_limited; plain=solve()")
    ap.add_argument("--conf-budget", type=int, default=None)
    ap.add_argument("--heartbeat", type=float, default=30.0)
    args = ap.parse_args()
    results_dir = HERE / "results"
    proofs_dir = HERE / "proofs"
    results_dir.mkdir(exist_ok=True)
    proofs_dir.mkdir(exist_ok=True)
    status_path = results_dir / f"{args.tag}.json"
    started_epoch = time.time()
    rec = dict(tag=args.tag, encoding=args.encoding, solver=args.solver, S=args.S,
               limit_s=args.secs, proof_requested=bool(args.proof), seed=args.seed,
               config=args.config, mode=args.mode, conf_budget=args.conf_budget,
               started_epoch=started_epoch, state="building")
    status_path.write_text(json.dumps(rec) + "\n")
    t0 = time.time()
    pts, lines, through, _ = common.get_geom()
    builder = build_direct if args.encoding == "direct" else build_totalizer
    m = builder(through, 400, args.S, normalize_line=0, individual_bounds=None)
    build_s = time.time() - t0
    expected = EXPECTED.get((args.encoding, args.S))
    rec.update(nvars=m.top, nclauses=len(m.clauses), aux=m.aux["individual_bounds"],
               regular=m.aux["regular"], build_s=round(build_s, 3),
               matches_tracked_round23_counts=(expected is not None and expected == (m.top, len(m.clauses))),
               cnf_clause_sha256=hashlib.sha256(json.dumps(m.clauses, separators=(",", ":")).encode()).hexdigest(),
               state="solving")
    status_path.write_text(json.dumps(rec) + "\n")
    print(json.dumps({**rec, "event": "built"}), flush=True)
    res = None
    err = None
    proof = None
    solver = None
    try:
        kwargs = dict(name=args.solver, bootstrap_with=m.clauses, with_proof=bool(args.proof))
        solver = Solver(**kwargs)
        cfg = {}
        if args.seed is not None:
            if args.solver in ("glucose42",):
                cfg["rnd-seed"] = args.seed
            elif args.solver.startswith("cadical"):
                cfg["seed"] = args.seed
        if args.config:
            cfg.update(json.loads(args.config))
        if cfg:
            try:
                solver.configure(cfg)
                rec["configured"] = cfg
            except Exception as exc:
                rec["configure_error"] = repr(exc)
        rec["state"] = "solving"
        rec["solve_start_epoch"] = time.time()
        solver_holder = solver
        mode = args.mode
        if mode == "auto":
            mode = "timer" if args.solver in ("glucose42", "maplecm", "maplechrono") else "plain"
            if args.conf_budget is not None and mode != "timer":
                mode = "budget"
        rec["effective_mode"] = mode
        stop_hb = threading.Event()

        def heartbeat():
            hp = results_dir / f"{args.tag}.progress.txt"
            while not stop_hb.wait(args.heartbeat):
                try:
                    with open(hp, "a", encoding="utf-8") as hf:
                        hf.write(json.dumps(dict(ts=time.time(), elapsed_s=round(time.time() - t0, 1))) + "\n")
                except Exception:
                    pass

        hb_thread = threading.Thread(target=heartbeat, daemon=True)
        if args.heartbeat and args.heartbeat > 0:
            hb_thread.start()

        def interrupt():
            try:
                solver_holder.interrupt()
            except Exception as exc:
                rec["interrupt_error"] = repr(exc)

        timer = None
        if mode == "timer":
            timer = threading.Timer(args.secs, interrupt)
            timer.daemon = True
            timer.start()
        if args.conf_budget is not None:
            try:
                solver.conf_budget(int(args.conf_budget))
            except Exception as exc:
                rec["conf_budget_error"] = repr(exc)
        t = time.time()
        try:
            if mode == "plain":
                res = solver.solve()
            else:
                res = solver.solve_limited(expect_interrupt=(mode == "timer"))
        finally:
            stop_hb.set()
            if timer is not None:
                timer.cancel()
            wall = time.time() - t
        rec["solve_s"] = round(wall, 3)
        rec["total_s"] = round(time.time() - t0, 3)
        status = "SAT" if res is True else ("UNSAT" if res is False else "UNKNOWN")
        rec["status"] = status
        try:
            stats = solver.accum_stats()
            rec["stats"] = {str(k): int(v) for k, v in stats.items() if isinstance(v, (int, bool))}
        except Exception as exc:
            rec["stats_error"] = repr(exc)
        if res is True:
            model = solver.get_model()
            pos, neg = decode_model(m, model)
            ver = verify_model(model, pos, neg, m, lines, through, S=args.S)
            rec["pos"] = pos
            rec["neg"] = neg
            rec["verification"] = ver
            if ver["ok"]:
                found = dict(tag=args.tag, encoding=args.encoding, solver=args.solver, S=args.S,
                             pos=pos, neg=neg, verification=ver,
                             meta={k: v for k, v in rec.items() if k not in ("pos", "neg", "verification")})
                (HERE / f"FOUND_{args.tag}.json").write_text(json.dumps(found, indent=1) + "\n")
                print("SAT_FOUND_VERIFIED", json.dumps(dict(tag=args.tag, support=ver["support"],
                                                               possize=ver["possize"], negsize=ver["negsize"],
                                                               plus_load_hist=ver["plus_load_hist"])), flush=True)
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
                        rec["proof_sha256_gz"] = hashlib.sha256(proof_path.read_bytes()).hexdigest()
                    else:
                        rec["proof_error"] = "empty proof"
                except Exception as exc:
                    rec["proof_error"] = repr(exc)
        else:
            print("UNKNOWN", args.tag, "wall", rec["solve_s"], "stats", rec.get("stats"), flush=True)
    except BaseException as exc:  # includes native/other failures surfacing as Python exceptions
        err = repr(exc)
        rec["error"] = err
        rec["traceback"] = traceback.format_exc()
        rec["status"] = "ERROR"
        print("ARM_ERROR", json.dumps(rec), flush=True)
    finally:
        rec["finished_epoch"] = time.time()
        rec["state"] = "finished"
        rec["process_note"] = "runner exits via os._exit(0) after final JSON write; no native teardown crash expected"
        if rec.get("status") not in ("SAT", "UNSAT", "UNKNOWN"):
            rec["status"] = rec.get("status", "ERROR")
        status_path.write_text(json.dumps(rec, indent=1) + "\n")
        print(json.dumps(rec), flush=True)
        sys.stdout.flush()
        sys.stderr.flush()
        os._exit(0)


if __name__ == "__main__":
    main()
