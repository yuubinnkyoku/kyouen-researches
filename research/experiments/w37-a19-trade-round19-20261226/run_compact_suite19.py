#!/usr/bin/env python3
"""Parallel driver for the compact a=19 pattern CP-SAT cases (35 patterns x 5 reps)."""
from __future__ import annotations
import argparse, concurrent.futures, json, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import structure19 as S

CPSAT = HERE / "output" / "cpsat"
LOGS = HERE / "output" / "logs"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--timeout", type=float, required=True)
    ap.add_argument("--workers", type=int, required=True)
    ap.add_argument("--parallel", type=int, default=4)
    ap.add_argument("--seed", type=int, default=2026122619)
    ap.add_argument("--n2", type=int, default=None)
    ap.add_argument("--n2-upper", type=int, default=11)
    ap.add_argument("--no-edge", action="store_true")
    ap.add_argument("--no-class-degree-lb", action="store_true")
    ap.add_argument("--only-unknown-from", action="append", default=[])
    ap.add_argument("--resume", action="store_true",
                    help="reuse existing INFEASIBLE per-case JSONs in the tag directory; run only missing cases")
    args = ap.parse_args()
    outdir = CPSAT / args.tag
    outdir.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    cases = [(pn, rep) for pn in S.PATTERNS for rep in S.REPS]
    if args.only_unknown_from:
        keep = set()
        for p in args.only_unknown_from:
            for r in json.loads(Path(p).read_text())["cases"]:
                if r["status"] != "INFEASIBLE":
                    keep.add((r["pattern"], tuple(r["rep"])))
        cases = [c for c in cases if c in keep]
    print(f"RUN compact tag={args.tag} cases={len(cases)} timeout={args.timeout} workers={args.workers} parallel={args.parallel}", flush=True)
    t0 = time.time()
    rows = []
    state = {"done": 0}
    resume_recs = {}
    if args.resume:
        for pname, rep in cases:
            name = f"{pname}_{rep[0]}{rep[1]}"
            out = outdir / f"{name}.json"
            if out.exists():
                try:
                    rr = json.loads(out.read_text())
                except Exception:
                    continue
                if rr.get("status") == "INFEASIBLE":
                    rr["tag"] = args.tag
                    rr.setdefault("process_wall_measured", None)
                    resume_recs[(pname, rep)] = rr
        cases = [c for c in cases if c not in resume_recs]
        state["done"] = len(resume_recs)
        print(f"RESUME reusing {len(resume_recs)} existing INFEASIBLE json; running {len(cases)} missing", flush=True)

    def run_case(case):
        pname, rep = case
        name = f"{pname}_{rep[0]}{rep[1]}"
        out = outdir / f"{name}.json"
        logbase = LOGS / f"compact_{args.tag}_{name}"
        cmd = [sys.executable, str(HERE / "pattern_model19.py"), "--pattern", pname,
               "--rep", f"{rep[0]},{rep[1]}", "--workers", str(args.workers),
               "--seconds", str(args.timeout), "--seed", str(args.seed),
               "--n2-upper", str(args.n2_upper), "--out", str(out)]
        if args.n2 is not None:
            cmd += ["--n2", str(args.n2)]
        if args.no_edge:
            cmd.append("--no-edge")
        if args.no_class_degree_lb:
            cmd.append("--no-class-degree-lb")
        ext = time.time()
        timedout = False
        rc = None
        try:
            with open(str(logbase) + ".out", "w") as fo, open(str(logbase) + ".err", "w") as fe:
                r = subprocess.run(cmd, stdout=fo, stderr=fe, timeout=args.timeout + 60.0)
            rc = r.returncode
        except subprocess.TimeoutExpired:
            timedout = True
            rc = "KILLED_EXTERNAL_TIMEOUT"
        extwall = time.time() - ext
        if out.exists():
            rec = json.loads(out.read_text())
        else:
            rec = {"model": "compact_pattern_a19_v1", "a": 19, "rep": list(rep), "pattern": pname,
                   "status": "EXTERNAL_TIMEOUT" if timedout else "NO_RESULT"}
        rec["tag"] = args.tag
        rec["returncode"] = rc
        rec["process_wall_measured"] = round(extwall, 2)
        rec["argv_note"] = f"pattern={pname} rep={rep} timeout={args.timeout} workers={args.workers} seed={args.seed} n2={args.n2} n2_upper={args.n2_upper} no_edge={args.no_edge}"
        if rec["status"] in ("FEASIBLE", "OPTIMAL") and rec.get("FOUND"):
            (HERE / "output" / "FOUND_FLAG.txt").write_text(
                f"FOUND compact pattern={pname} rep={rep} tag={args.tag} file={out}\n", encoding="utf-8")
            print("!!! FOUND A19 COMPACT !!!", json.dumps({k: rec.get(k) for k in ("pattern", "rep", "status", "A", "R", "hex_A", "hex_R", "model_x_count", "FOUND")}), flush=True)
        state["done"] += 1
        print(f"[{state['done']}/{len(cases)}] {name} {rec['status']} solve={rec.get('solve_s')} build={rec.get('build_s')} conflicts={rec.get('conflicts')} branches={rec.get('branches')} extwall={rec['process_wall_measured']}", flush=True)
        return rec

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.parallel) as ex:
        futs = [ex.submit(run_case, c) for c in cases]
        for f in concurrent.futures.as_completed(futs):
            rows.append(f.result())
    rows.extend(resume_recs.values())
    rows.sort(key=lambda r: (list(S.PATTERNS).index(r["pattern"]), S.REPS.index(tuple(r["rep"]))))
    summary = {
        "scope": "a=19 nonpartial compact pattern reduction: 35 Gamma-degree patterns x 5 H8-orbit R-pair reps",
        "tag": args.tag, "internal_limit_s": args.timeout, "workers_per_case": args.workers,
        "parallel_processes": args.parallel, "seed": args.seed, "n2": args.n2, "n2_upper": args.n2_upper,
        "no_edge": args.no_edge, "no_class_degree_lb": args.no_class_degree_lb,
        "n_cases": len(rows), "total_wall_s": round(time.time() - t0, 2),
        "status_counts": {s: sum(1 for r in rows if r["status"] == s) for s in sorted({r["status"] for r in rows})},
        "all_infeasible": all(r["status"] == "INFEASIBLE" for r in rows),
        "any_found": any(r.get("FOUND") for r in rows),
        "cases": [{k: r.get(k) for k in ("pattern", "rep", "status", "wall_s", "solve_s", "build_s", "conflicts", "branches", "nP", "nN", "shared", "nmodel_vars", "nmodel_constraints", "process_wall_measured", "FOUND", "model_x_count", "tag")} for r in rows],
    }
    (CPSAT / f"{args.tag}_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print("SUMMARY", json.dumps({k: summary[k] for k in ("tag", "n_cases", "total_wall_s", "status_counts", "all_infeasible", "any_found")}), flush=True)


if __name__ == "__main__":
    main()
