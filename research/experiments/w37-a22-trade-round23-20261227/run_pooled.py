#!/usr/bin/env python3
"""Persistent 16-process CP-SAT pool for the generalized compact pattern suite.

Round23 performance wrapper for the tracked/scratch-copied round22 encoding.
Each worker process imports OR-Tools and loads the W(3,7) geometry once, then
handles many cases sequentially.  Every case still builds a brand-new
``cp_model.CpModel`` and ``ctx`` via ``pattern_model.build_model`` and a fresh
``CpSolver`` (workers=1, internal 120 s, seed 2026122620, n2_upper=22).

Per-case raw JSON is written atomically by the parent as each case completes.
The summary JSON is shaped to be consumable by aggregate_results.summarize_a.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import multiprocessing as mp
import os
import sys
import time
import traceback
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import structure as ST  # noqa: E402
import pattern_model as PM  # noqa: E402
from common import verify  # noqa: E402
from ortools.sat.python import cp_model  # noqa: E402

DEFAULT_N2_UPPER = {18: 8, 19: 11, 20: 14, 21: 18, 22: 22, 23: 26}
_G = {}


def _init_worker(config):
    """Runs once per persistent worker process."""
    t0 = time.time()
    geom = ST.load_geometry()
    st = ST.Structure(config["a"])
    _G.clear()
    _G.update(config=config, geom=geom, st=st, init_s=round(time.time() - t0, 3),
              pid=os.getpid())


def _run_case(payload):
    """One fresh model/ctx/solver; returns a JSON-serializable record."""
    g = _G
    cfg = g["config"]
    pname, rep = payload["pattern"], tuple(payload["rep"])
    t0 = time.time()
    rec = None
    try:
        m, ctx = PM.build_model(
            g["st"], rep, pname, geom=g["geom"], add_edge=True, fixed_n2=None,
            n2_upper=cfg["n2_upper"], add_class_degree_lb=True)
        t_build = time.time() - t0
        solver = cp_model.CpSolver()
        solver.parameters.max_time_in_seconds = cfg["seconds"]
        solver.parameters.num_search_workers = cfg["workers"]
        solver.parameters.random_seed = cfg["seed"]
        status = solver.Solve(m)
        wall = time.time() - t0
        rec = dict(model="compact_pattern_general_v1", rep=list(rep), pattern=pname,
                   status=solver.StatusName(status), workers=cfg["workers"],
                   internal_limit_s=cfg["seconds"], seed=cfg["seed"],
                   build_s=round(t_build, 3), wall_s=round(wall, 3),
                   solve_s=round(solver.WallTime(), 3), conflicts=solver.NumConflicts(),
                   branches=solver.NumBranches(),
                   timestamp=time.strftime("%Y-%m-%d %H:%M:%S"), **ctx["meta"])
        rec["tag"] = cfg["tag"]
        rec["worker_pid"] = g["pid"]
        if status in (cp_model.FEASIBLE, cp_model.OPTIMAL):
            st = g["st"]
            lines = g["geom"][1]
            through = g["geom"][3]
            A, R, xmodel = PM.extract(st, ctx, solver)
            v = verify(A, R, lines, through)
            rec["verification"] = v
            rec["model_x_points"] = xmodel
            rec["model_x_count"] = len(xmodel)
            rec["FOUND"] = bool(
                v["ok"] and v["a"] == st.a and v["sizes"] == [st.a, st.a]
                and v["n2"] == len(xmodel) and 1 <= v["n2"] <= cfg["n2_upper"])
            if rec["FOUND"]:
                rec["hex_A"] = f"{sum(1 << l for l in A):0100x}"
                rec["hex_R"] = f"{sum(1 << l for l in R):0100x}"
            gd = [ctx["p"]["r0"], ctx["p"]["r1d"], ctx["p"]["s1"], ctx["p"]["s2"]]
            for side, fixed, univ, varlist in (
                    ("P", (0, 1), ctx["Puniv"], ctx["pv"]),
                    ("N", tuple(rep), ctx["Nuniv"], ctx["nv"])):
                for i, l in enumerate(univ):
                    if solver.Value(varlist[i]):
                        gd.append(solver.Value(ctx["rdeg"](l)))
            rec["gamma_degrees_all_selected"] = sorted(gd)
            if sum(gd) != 2 * len(xmodel):
                rec["ANOMALY"] = f"gamma degree sum {sum(gd)} != 2*{len(xmodel)}"
            if not rec["FOUND"]:
                rec["FOUND"] = False
                rec["ANOMALY"] = "solver FEASIBLE/OPTIMAL solution failed strict FOUND checks; saved for review"
        else:
            rec["FOUND"] = False
    except Exception:
        rec = dict(model="compact_pattern_general_v1", rep=list(rep), pattern=pname,
                   status="WORKER_ERROR", workers=cfg["workers"],
                   internal_limit_s=cfg["seconds"], seed=cfg["seed"],
                   build_s=None, wall_s=round(time.time() - t0, 3), solve_s=None,
                   conflicts=None, branches=None,
                   timestamp=time.strftime("%Y-%m-%d %H:%M:%S"),
                   tag=cfg["tag"], worker_pid=g.get("pid"),
                   error_traceback=traceback.format_exc(), FOUND=False)
    rec["process_wall_measured"] = round(time.time() - payload["t_enqueued"], 2)
    return rec


def atomic_write_json(path, obj, indent=1):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + f".tmp.{os.getpid()}")
    tmp.write_text(json.dumps(obj, indent=indent) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", type=int, default=22)
    ap.add_argument("--tag", default="c120_w1_p16")
    ap.add_argument("--timeout", type=float, default=120.0)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--parallel", type=int, default=16)
    ap.add_argument("--seed", type=int, default=2026122620)
    ap.add_argument("--n2-upper", type=int, default=None)
    ap.add_argument("--outdir", default=None,
                    help="override raw output dir; default output/a<a>/cpsat/<tag>")
    ap.add_argument("--sample", type=int, default=0,
                    help="pilot only: evenly spaced sample of N cases")
    ap.add_argument("--only-case", action="append", default=[],
                    help="pilot only: pattern:r1,r2 case key (repeatable)")
    ap.add_argument("--max-wall", type=float, default=0.0,
                    help="optional hard wall in seconds; 0 disables")
    ap.add_argument("--resume", action="store_true",
                    help="reuse existing valid INFEASIBLE raw JSONs in outdir")
    args = ap.parse_args()

    t_start = time.time()
    st = ST.Structure(args.a)
    n2_upper = args.n2_upper if args.n2_upper is not None else DEFAULT_N2_UPPER[args.a]
    tag = args.tag
    if args.outdir:
        outdir = Path(args.outdir)
    else:
        outdir = HERE / "output" / f"a{st.a}" / "cpsat" / tag
    outdir.mkdir(parents=True, exist_ok=True)
    summary_dir = outdir.parent
    log_dir = outdir.parent.parent
    summary_path = summary_dir / f"{tag}_summary.json"
    log_path = log_dir / f"pool_{tag}.log"
    logf = open(log_path, "a", encoding="utf-8")

    def log(msg):
        line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}"
        print(line, flush=True)
        logf.write(line + "\n")
        logf.flush()

    all_cases = [(pn, tuple(rep)) for pn in st.patterns for rep in ST.REPS]
    cases = list(all_cases)
    mode = "full"
    if args.only_case:
        want = {}
        for item in args.only_case:
            pn, rs = item.split(":")
            want[(pn, tuple(int(x) for x in rs.split(",")))] = True
        cases = [c for c in all_cases if c in want]
        missing = sorted(set(want) - set(cases))
        assert not missing, f"unknown only-case keys: {missing}"
        mode = "only_case"
    elif args.sample:
        n = min(args.sample, len(all_cases))
        idxs = sorted({round(i * (len(all_cases) - 1) / (n - 1)) for i in range(n)}) if n > 1 else [0]
        cases = [all_cases[i] for i in idxs]
        mode = f"sample{n}"

    resume_recs = {}
    if args.resume:
        for pname, rep in cases:
            path = outdir / f"{pname}_{rep[0]}{rep[1]}.json"
            if path.exists():
                try:
                    rr = json.loads(path.read_text())
                except Exception:
                    continue
                if (rr.get("status") == "INFEASIBLE" and rr.get("a") == st.a
                        and rr.get("pattern") == pname and rr.get("rep") == list(rep)
                        and rr.get("tag") == tag):
                    resume_recs[(pname, rep)] = rr
        cases = [c for c in cases if c not in resume_recs]
        log(f"RESUME reusing {len(resume_recs)} existing INFEASIBLE json; running {len(cases)} missing")

    log(f"POOL START a={st.a} tag={tag} mode={mode} cases={len(cases)} total_planned={len(all_cases)} "
        f"timeout={args.timeout} workers={args.workers} parallel={args.parallel} seed={args.seed} "
        f"n2_upper={n2_upper} outdir={outdir} pid={os.getpid()}")
    config = dict(a=st.a, n2_upper=n2_upper, seconds=args.timeout, workers=args.workers,
                  seed=args.seed, tag=tag)
    rows = []
    state = dict(done=len(resume_recs), total=len(cases) + len(resume_recs))
    counts = Counter(r["status"] for r in resume_recs.values())
    t_enq = time.time()
    max_worker_init = None
    pool = None
    timebox_hit = False
    if cases:
        ctxmp = mp.get_context("spawn")
        pool = ctxmp.Pool(processes=args.parallel, initializer=_init_worker, initargs=(config,))
        payloads = [dict(pattern=p, rep=list(r), t_enqueued=t_enq) for p, r in cases]
        it = pool.imap_unordered(_run_case, payloads, chunksize=1)
        last_heartbeat = time.time()
        while True:
            try:
                rec = it.next(timeout=5)
            except StopIteration:
                break
            except mp.TimeoutError:
                elapsed = time.time() - t_start
                if args.max_wall and elapsed > args.max_wall:
                    timebox_hit = True
                    log(f"TIMEBOX HIT elapsed={elapsed:.2f}s max_wall={args.max_wall}; terminating pool; "
                        f"done={state['done']}/{state['total']}")
                    pool.terminate()
                    pool.join()
                    break
                if time.time() - last_heartbeat >= 20:
                    log(f"HEARTBEAT done={state['done']}/{state['total']} elapsed={elapsed:.2f}s "
                        f"counts={dict(sorted(counts.items()))} active_workers~{min(args.parallel, args.parallel)}")
                    last_heartbeat = time.time()
                continue
            ok = True
            try:
                pname, rep = rec["pattern"], tuple(rec["rep"])
                name = f"{pname}_{rep[0]}{rep[1]}"
                rec.setdefault("tag", tag)
                rec["returncode"] = 0 if rec.get("status") != "WORKER_ERROR" else 1
                raw_out = {k: v for k, v in rec.items() if k != "returncode"}
                atomic_write_json(outdir / f"{name}.json", raw_out)
            except Exception:
                ok = False
                log("PARENT WRITE ERROR " + traceback.format_exc())
            state["done"] += 1
            counts[rec.get("status")] += 1
            status = rec.get("status")
            log(f"[{state['done']}/{state['total']}] a={st.a} {rec.get('pattern')}_{rec.get('rep', [0, 0])[0]}"
                f"{rec.get('rep', [0, 0])[1]} {status} solve={rec.get('solve_s')} build={rec.get('build_s')} "
                f"wall={rec.get('wall_s')} conflicts={rec.get('conflicts')} branches={rec.get('branches')} "
                f"extwall={rec.get('process_wall_measured')} pid={rec.get('worker_pid')}")
            if rec.get("FOUND"):
                flag = log_dir / "FOUND_FLAG.txt"
                flag.write_text(f"FOUND compact a={st.a} pattern={rec.get('pattern')} rep={rec.get('rep')} "
                                f"tag={tag} file={outdir / (name + '.json')}\n", encoding="utf-8")
                log("!!! FOUND COMPACT TRADE !!! " + json.dumps({k: rec.get(k) for k in (
                    "pattern", "rep", "status", "hex_A", "hex_R", "model_x_count", "FOUND")}))
            elif status in ("FEASIBLE", "OPTIMAL", "WORKER_ERROR", "UNKNOWN") or not ok:
                log(f"!!! ANOMALY/NON-INF !!! {rec.get('pattern')} {rec.get('rep')} status={status} "
                    f"ANOMALY={rec.get('ANOMALY')} err={rec.get('error_traceback')}")
            rows.append(rec)
        if not timebox_hit:
            pool.close()
            pool.join()
    rows.extend(resume_recs.values())
    rows.sort(key=lambda r: (list(st.patterns).index(r["pattern"]), ST.REPS.index(tuple(r["rep"]))))
    # summary rows: same fields as run_compact_suite summary, plus worker_pid
    summary_cases = []
    for r in rows:
        row = {k: r.get(k) for k in (
            "pattern", "rep", "status", "wall_s", "solve_s", "build_s", "conflicts", "branches",
            "nP", "nN", "shared", "nmodel_vars", "nmodel_constraints", "process_wall_measured",
            "FOUND", "model_x_count", "tag", "a", "worker_pid")}
        row["returncode"] = r.get("returncode", 0)
        summary_cases.append(row)
    status_counts = dict(sorted(Counter(r.get("status") for r in rows).items()))
    all_inf = bool(rows and len(rows) == len(cases) + len(resume_recs)
                   and all(r.get("status") == "INFEASIBLE" for r in rows))
    summary = {
        "scope": f"a={st.a} nonpartial compact pattern reduction: {len(st.patterns)} Gamma-degree patterns "
                 f"x 5 H8-orbit R-pair reps (persistent worker pool)",
        "a": st.a, "tag": tag, "mode": mode, "internal_limit_s": args.timeout,
        "workers_per_case": args.workers, "parallel_processes": args.parallel,
        "seed": args.seed, "n2": None, "n2_upper": n2_upper,
        "no_edge": False, "no_class_degree_lb": False,
        "n_patterns": len(st.patterns), "OTHER": st.OTHER, "MAX_DEG": st.MAX_DEG,
        "EDGE_SUM": st.EDGE_SUM, "MAX_S": st.MAX_S,
        "n_cases": len(rows), "n_cases_scheduled": len(cases) + len(resume_recs),
        "total_wall_s": round(time.time() - t_start, 2),
        "status_counts": status_counts, "all_infeasible": all_inf,
        "any_found": any(bool(r.get("FOUND")) for r in rows),
        "timebox_hit": timebox_hit, "max_wall": args.max_wall or None,
        "execution": "persistent multiprocessing spawn pool; each worker imports ortools and loads geometry once; "
                     "fresh CpModel/CpSolver per case",
        "process_wall_measured_definition": "parent enqueue timestamp to worker result receipt (includes pool "
                                            "startup/queue wait and worker build+solve)",
        "cases": summary_cases,
    }
    atomic_write_json(summary_path, summary)
    log(f"POOL SUMMARY {json.dumps({k: summary[k] for k in ('a', 'tag', 'n_cases', 'total_wall_s', 'status_counts', 'all_infeasible', 'any_found', 'timebox_hit')})}")
    logf.close()
    return 0 if not timebox_hit else 2


if __name__ == "__main__":
    sys.exit(main())
