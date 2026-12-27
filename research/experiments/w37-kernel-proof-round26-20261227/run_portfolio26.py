#!/usr/bin/env python3
"""Launch bounded arms from a JSON list, one OS process per arm (<=4 arms)."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arms", required=True)
    ap.add_argument("--secs", type=float, required=True, help="solver wall limit per arm")
    ap.add_argument("--grace", type=float, default=90.0)
    ap.add_argument("--summary", required=True)
    args = ap.parse_args()
    arms = json.loads(Path(args.arms).read_text())
    assert isinstance(arms, list) and 1 <= len(arms) <= 4, "<=4 CPU-bound arms"
    logs = HERE / "logs"
    logs.mkdir(exist_ok=True)
    procs = []
    t0 = time.time()
    for arm in arms:
        tag = arm["tag"]
        cmd = [sys.executable, str(HERE / "run_arm.py"), "--encoding", arm["encoding"],
               "--solver", arm["solver"], "--S", str(arm["S"]), "--secs", str(args.secs),
               "--tag", tag]
        if arm.get("proof"):
            cmd.append("--proof")
        if arm.get("seed") is not None:
            cmd += ["--seed", str(arm["seed"])]
        if arm.get("config"):
            cmd += ["--config", json.dumps(arm["config"])]
        if arm.get("mode"):
            cmd += ["--mode", arm["mode"]]
        if arm.get("conf_budget") is not None:
            cmd += ["--conf-budget", str(arm["conf_budget"])]
        logpath = logs / f"{tag}.log"
        logf = open(logpath, "w", encoding="utf-8")
        p = subprocess.Popen(cmd, cwd=str(HERE), stdout=logf, stderr=subprocess.STDOUT)
        procs.append((tag, p, logf, logpath))
        print(f"launched {tag} pid={p.pid} enc={arm['encoding']} solver={arm['solver']} S={arm['S']} limit={args.secs}", flush=True)
    summary = []
    deadline = t0 + args.secs + args.grace
    killed = []
    for idx, (tag, p, logf, logpath) in enumerate(procs):
        # Poll all arms together so each gets the shared deadline.
        while True:
            rc = p.poll()
            if rc is not None:
                break
            if time.time() > deadline:
                p.kill()
                rc = p.wait()
                killed.append(tag)
                break
            time.sleep(1.0)
        logf.close()
        sp = HERE / "results" / f"{tag}.json"
        try:
            rec = json.loads(sp.read_text())
        except Exception as exc:
            rec = {"state": "missing", "parse_error": repr(exc)}
        outcome = rec.get("status", rec.get("state"))
        if tag in killed:
            outcome = "UNKNOWN_WALL_TIMEOUT_KILLED_BY_DRIVER"
        elif rc != 0 and rec.get("state") != "finished":
            outcome = "NO_RESULT_NATIVE_EXIT_DURING_SOLVE"
        elif rc != 0:
            outcome = f"{outcome}_NONZERO_PROCESS_EXIT_{rc}"
        progress_path = HERE / "results" / f"{tag}.progress.txt"
        progress = progress_path.read_text().splitlines() if progress_path.exists() else []
        summary.append(dict(tag=tag, pid=p.pid, rc=rc, outcome=outcome,
                            state=rec.get("state"), status=rec.get("status"),
                            solve_s=rec.get("solve_s"), total_s=rec.get("total_s"),
                            stats=rec.get("stats"), proof_path=rec.get("proof_path"),
                            verification=rec.get("verification"),
                            effective_mode=rec.get("effective_mode"),
                            last_heartbeat=progress[-1] if progress else None,
                            error=rec.get("error"), log=str(logpath.relative_to(HERE))))
    out = dict(started_epoch=t0, finished_epoch=time.time(), elapsed_s=round(time.time() - t0, 3),
               limit_s=args.secs, arms_requested=arms, arms=summary)
    (HERE / args.summary).write_text(json.dumps(out, indent=1) + "\n")
    print("PORTFOLIO_DONE " + json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
