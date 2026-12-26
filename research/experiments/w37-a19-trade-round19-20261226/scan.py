#!/usr/bin/env python3
"""Parallel portfolio driver for the direct a=19 normalized CP-SAT cases.

Each case is its own OS process (run_one_a19.py) with its own internal CP-SAT
time limit and an external kill margin. Results go to output/direct/<tag>/.
"""
from __future__ import annotations
import argparse, concurrent.futures, json, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPS = [(2, 3), (2, 4), (2, 6), (2, 7), (4, 6)]
DIRECT = HERE / "output" / "direct"
LOGS = HERE / "output" / "logs"
MODEL = "direct_normalized_full400_a19_v1"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--timeout", type=float, required=True)
    ap.add_argument("--workers", type=int, required=True)
    ap.add_argument("--parallel", type=int, default=8)
    ap.add_argument("--seed", type=int, default=2026122619)
    ap.add_argument("--n2", default="1,2,3,4,5,6,7,8,9,10,11")
    ap.add_argument("--only-unknown-from", action="append", default=[])
    ap.add_argument("--fix-fiber-zero", action="store_true")
    ap.add_argument("--log", action="store_true")
    ap.add_argument("--kill-margin", type=float, default=30.0)
    args = ap.parse_args()
    outdir = DIRECT / args.tag
    outdir.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    cases = [(n2, r[0], r[1]) for n2 in [int(x) for x in args.n2.split(",")] for r in REPS]
    if args.only_unknown_from:
        # Keep cases that are UNKNOWN/non-INFEASIBLE in EVERY listed prior summary.
        keep = None
        for p in args.only_unknown_from:
            rows = json.loads(Path(p).read_text())["cases"]
            unk = {(r["n2"], r["rep"][0], r["rep"][1]) for r in rows
                   if r["status"] not in ("INFEASIBLE", "INFEASIBLE_VERIFIED")}
            keep = unk if keep is None else (keep & unk)
        cases = [c for c in cases if c in keep]
    print(f"RUN tag={args.tag} cases={len(cases)} timeout={args.timeout} workers={args.workers} parallel={args.parallel} fixfiber={args.fix_fiber_zero}", flush=True)
    t0 = time.time()
    rows = []
    state = {"done": 0, "found": False}

    def run_case(case):
        n2, r0, r1 = case
        name = f"n{n2}_r{r0}{r1}"
        out = outdir / f"{name}.json"
        logbase = LOGS / f"{args.tag}_{name}"
        cmd = [sys.executable, str(HERE / "run_one_a19.py"), str(n2), str(r0), str(r1),
               str(args.timeout), str(args.workers), str(out), "--seed", str(args.seed)]
        if args.fix_fiber_zero:
            cmd.append("--fix-fiber-zero")
        if args.log:
            cmd.append("--log")
        ext = time.time()
        timedout = False
        try:
            with open(str(logbase) + ".out", "w") as fo, open(str(logbase) + ".err", "w") as fe:
                r = subprocess.run(cmd, stdout=fo, stderr=fe, timeout=args.timeout + args.kill_margin)
            rc = r.returncode
        except subprocess.TimeoutExpired:
            timedout = True
            rc = "KILLED_EXTERNAL_TIMEOUT"
        extwall = time.time() - ext
        if out.exists():
            rec = json.loads(out.read_text())
        else:
            rec = {"model": MODEL, "a": 19, "rep": [r0, r1], "n2": n2,
                   "status": "EXTERNAL_TIMEOUT" if timedout else "NO_RESULT", "timeout": args.timeout,
                   "workers": args.workers, "seed": args.seed, "fix_fiber_zero": bool(args.fix_fiber_zero)}
        rec["tag"] = args.tag
        rec["returncode"] = rc
        rec["process_wall_measured"] = round(extwall, 2)
        rec["argv_note"] = f"n2={n2} rep=({r0},{r1}) timeout={args.timeout} workers={args.workers} seed={args.seed} fixfiber={bool(args.fix_fiber_zero)}"
        if rec["status"] in ("FEASIBLE", "OPTIMAL") and rec.get("FOUND"):
            state["found"] = True
            (HERE / "output" / "FOUND_FLAG.txt").write_text(
                f"FOUND n2={n2} rep={r0},{r1} tag={args.tag} file={out}\n", encoding="utf-8")
            print("!!! FOUND A19 !!!", json.dumps({k: rec.get(k) for k in ("n2", "rep", "status", "A", "R", "hex_A", "hex_R", "FOUND")}), flush=True)
        state["done"] += 1
        print(f"[{state['done']}/{len(cases)}] {name} {rec['status']} solve={rec.get('wall')} extwall={rec['process_wall_measured']} conflicts={rec.get('conflicts')} branches={rec.get('branches')}", flush=True)
        return rec

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.parallel) as ex:
        futs = [ex.submit(run_case, c) for c in cases]
        for f in concurrent.futures.as_completed(futs):
            rows.append(f.result())
    rows.sort(key=lambda r: (r["n2"], REPS.index(tuple(r["rep"]))))
    summary = {
        "scope": "a=19 nonpartial normalized direct full-400-line CP-SAT (round19 scratch)",
        "tag": args.tag, "timeout_s": args.timeout, "workers_per_case": args.workers,
        "parallel_processes": args.parallel, "seed": args.seed,
        "fix_fiber_zero": bool(args.fix_fiber_zero), "n_cases": len(rows),
        "total_wall_s": round(time.time() - t0, 2),
        "status_counts": {s: sum(1 for r in rows if r["status"] == s) for s in sorted({r["status"] for r in rows})},
        "all_infeasible": all(r["status"] == "INFEASIBLE" for r in rows),
        "any_found": any(r.get("FOUND") for r in rows),
        "cases": [{k: r.get(k) for k in ("n2", "rep", "status", "wall", "process_wall_measured", "conflicts", "branches", "workers", "timeout", "seed", "fix_fiber_zero", "FOUND", "tag")} for r in rows],
    }
    (DIRECT / f"{args.tag}_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print("SUMMARY", json.dumps({k: summary[k] for k in ("tag", "n_cases", "total_wall_s", "status_counts", "all_infeasible", "any_found")}), flush=True)


if __name__ == "__main__":
    main()
