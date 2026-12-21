"""W65: detached, idempotent scheduler for the 1M-budget retry and alternate
solvers (p=2207 candidate-B (1,1,3), size 1102).

Runs up to 4 solver jobs at once.  A job is skipped when its receipt exists
(checked by w65_budget.py itself for non-forced jobs).  After the status
phase, every SOLVER_UNSAT receipt that lacks a drat-trim check is re-run
with proof logging and verified.
"""
from __future__ import annotations

import concurrent.futures as cf
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
FULL = HERE / "output" / "p2207-class-113"
H = 1103

KS = [7, 8, 9, 11, 12, 41, 42, 43, 44]
UNKNOWN_100K_KS = KS
C195_PENDING = [8, 9, 11, 12, 42, 43, 44]


def receipt(d: int, solver: str, budget: int) -> Path:
    tag = f"budget{budget}" if solver == "cadical195" else f"{solver}_budget{budget}"
    return FULL / f"d{d}" / f"receipt_{tag}.json"


def log(msg: str) -> None:
    line = f"[w65 {time.strftime('%Y-%m-%dT%H:%M:%S%z')}] {msg}"
    print(line, flush=True)
    with open(HERE / "w65_schedule.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def run_job(args: list[str], name: str) -> tuple[str, int]:
    cmd = ["uv", "run", "--locked", "--with", "python-sat==1.9.dev21",
           "python", "w65_budget.py"] + args
    t0 = time.time()
    for attempt in range(1, 4):
        try:
            p = subprocess.run(cmd, cwd=str(HERE), capture_output=True,
                               text=True, timeout=3600)
        except subprocess.TimeoutExpired:
            log(f"{name} TIMEOUT attempt={attempt}")
            continue
        with open(HERE / f"w65_{name}.log", "w", encoding="utf-8") as f:
            f.write(p.stdout)
            if p.stderr:
                f.write("\n--- stderr ---\n" + p.stderr)
        if p.returncode == 0:
            log(f"{name} ok ({time.time()-t0:.1f}s): {p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ''}")
            return name, 0
        log(f"{name} rc={p.returncode} attempt={attempt}; stderr tail={p.stderr.strip()[-200:]}")
        time.sleep(5)
    return name, 1


def main() -> int:
    FULL.mkdir(parents=True, exist_ok=True)
    log("scheduler start")

    # Phase 1: status runs.  Interleave cadical195 and alternate solvers so
    # progress on both is visible early.
    jobs: list[tuple[str, list[str]]] = []
    for k in C195_PENDING:
        d = H - k
        if not receipt(d, "cadical195", 1_000_000).exists():
            jobs.append((f"c195_k{k}", ["--solver", "cadical195",
                                        "--budget", "1000000", "--ks", str(k)]))
    # interleave: put a kissat job after every cadical job
    kissat_jobs = []
    for k in UNKNOWN_100K_KS:
        d = H - k
        if not receipt(d, "kissat404", 1_000_000).exists():
            kissat_jobs.append((f"kissat_k{k}", ["--solver", "kissat404",
                                                 "--budget", "1000000", "--ks", str(k)]))
    glucose_jobs = []
    for k in UNKNOWN_100K_KS:
        d = H - k
        if not receipt(d, "glucose42", 1_000_000).exists():
            glucose_jobs.append((f"glucose_k{k}", ["--solver", "glucose42",
                                                   "--budget", "1000000", "--ks", str(k)]))

    interleaved: list[tuple[str, list[str]]] = []
    a, b = jobs, kissat_jobs
    for i in range(max(len(a), len(b))):
        if i < len(a):
            interleaved.append(a[i])
        if i < len(b):
            interleaved.append(b[i])
    interleaved.extend(glucose_jobs)

    log(f"phase1 jobs={len(interleaved)}")
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(run_job, args, name) for name, args in interleaved]
        for fut in cf.as_completed(futs):
            fut.result()
    log("phase1 complete")

    # Phase 2: DRAT proof rerun + verification for any UNSAT without check.
    proof_jobs: list[tuple[str, list[str]]] = []
    for solver in ("cadical195", "glucose42"):
        for k in KS if solver != "cadical195" else C195_PENDING:
            d = H - k
            p = receipt(d, solver, 1_000_000)
            if not p.exists():
                continue
            try:
                rec = json.loads(p.read_text(encoding="utf-8"))
            except Exception:
                continue
            if rec.get("status") == "SOLVER_UNSAT" and "check" not in rec:
                proof_jobs.append((f"proof_{solver}_k{k}",
                                   ["--solver", solver, "--budget", "1000000",
                                    "--proof", "--force", "--ks", str(k)]))
    log(f"phase2 proof jobs={len(proof_jobs)}: {[n for n, _ in proof_jobs]}")
    # Sequential (proof memory), but at most 2 at once if many.
    with cf.ThreadPoolExecutor(max_workers=2) as ex:
        futs = [ex.submit(run_job, args, name) for name, args in proof_jobs]
        for fut in cf.as_completed(futs):
            fut.result()
    log("phase2 complete")

    # Summarize (best effort)
    r = subprocess.run(["uv", "run", "--locked", "--with", "python-sat==1.9.dev21",
                        "python", "w65_summarize.py"], cwd=str(HERE),
                       capture_output=True, text=True)
    with open(HERE / "w65_summarize.log", "w", encoding="utf-8") as f:
        f.write(r.stdout)
        if r.stderr:
            f.write("\n--- stderr ---\n" + r.stderr)
    log(f"summarize rc={r.returncode}")
    log("scheduler done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
