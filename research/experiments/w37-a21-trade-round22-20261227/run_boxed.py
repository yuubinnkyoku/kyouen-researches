#!/usr/bin/env python3
"""Timeboxed driver/monitor for the task-97 a21 compact CP-SAT suite.

Launches the (byte-identical tracked-copy) run_compact_suite.py in a child
process, monitors progress every --poll seconds, detects FOUND/anomalies, and
enforces a hard wall timebox.  At the cutoff the driver process tree is killed
with ``taskkill /PID <driver> /T /F`` so no pattern_model.py child survives.
A short grace period is granted ONLY when the number of not-yet-written cases
is <= --parallel (i.e. only the final in-flight wave remains); the grace is
capped at --grace-final-wave seconds.  All output stays under this scratch dir.

Exit code 0 for a normal completion, 3 for a deliberate timebox stop,
1 for an unexpected driver failure.  Always writes boxed_<tag>_summary.json.
"""
from __future__ import annotations
import argparse
import json
import os
import statistics
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import structure as ST  # noqa: E402

OUT = HERE / "output"
REPO = HERE.parents[1]


def read_case_files(outdir):
    """Return (valid_records, invalid_files) for case JSONs in outdir."""
    recs, invalid = [], []
    for p in sorted(outdir.glob("*.json")):
        try:
            r = json.loads(p.read_text())
        except Exception as e:  # possibly a file being written at cutoff
            invalid.append(f"{p.name}: {type(e).__name__}: {e}")
            continue
        if not isinstance(r, dict):
            invalid.append(f"{p.name}: non-dict JSON")
            continue
        recs.append(r)
    return recs, invalid


def tail_text(path, max_lines=8):
    if not path.exists():
        return []
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:
        return []
    return [ln for ln in lines if ln.strip()][-max_lines:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", type=int, default=21)
    ap.add_argument("--tag", default="c120_w1_p16")
    ap.add_argument("--timeout", type=float, default=120.0)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--parallel", type=int, default=16)
    ap.add_argument("--seed", type=int, default=2026122620)
    ap.add_argument("--n2-upper", type=int, default=18)
    ap.add_argument("--max-wall", type=float, default=1500.0)
    ap.add_argument("--grace-final-wave", type=float, default=220.0)
    ap.add_argument("--poll", type=float, default=5.0)
    ap.add_argument("--log-every", type=float, default=15.0)
    args = ap.parse_args()

    st = ST.Structure(args.a)
    expected_keys = {(pn, tuple(rep)) for pn in st.patterns for rep in ST.REPS}
    expected = len(expected_keys)
    aroot = OUT / f"a{args.a}"
    outdir = aroot / "cpsat" / args.tag
    logs = aroot / "logs"
    for d in (outdir, logs):
        d.mkdir(parents=True, exist_ok=True)
    existing = sorted(p.name for p in outdir.glob("*.json"))
    if existing:
        raise SystemExit(f"refusing to start: {outdir} already contains {len(existing)} json files")
    driver_log = aroot / f"driver_{args.tag}.log"
    driver_err = aroot / f"driver_{args.tag}.err"
    mon_path = aroot / f"monitor_{args.tag}.log"
    box_path = aroot / f"boxed_{args.tag}_summary.json"
    flag_path = aroot / "FOUND_FLAG.txt"
    cmd = [sys.executable, "-B", str(HERE / "run_compact_suite.py"),
           "--a", str(args.a), "--tag", args.tag, "--timeout", str(args.timeout),
           "--workers", str(args.workers), "--parallel", str(args.parallel),
           "--seed", str(args.seed), "--n2-upper", str(args.n2_upper)]
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"

    mon = open(mon_path, "w", encoding="utf-8")
    mon_lock = None

    def log(msg):
        line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}"
        print(line, flush=True)
        mon.write(line + "\n")
        mon.flush()

    log("BOXED_START " + json.dumps(dict(a=args.a, tag=args.tag, expected_cases=expected,
                                        timeout=args.timeout, workers=args.workers,
                                        parallel=args.parallel, seed=args.seed,
                                        n2_upper=args.n2_upper, max_wall_s=args.max_wall,
                                        grace_final_wave_s=args.grace_final_wave,
                                        driver_cmd=cmd, cwd=str(REPO))))
    fo = open(driver_log, "w", encoding="utf-8")
    fe = open(driver_err, "w", encoding="utf-8")
    t0 = time.time()
    start_iso = time.strftime("%Y-%m-%d %H:%M:%S")
    proc = subprocess.Popen(cmd, cwd=str(REPO), stdout=fo, stderr=fe, env=env)
    log(f"driver_pid={proc.pid}")
    seen_done = -1
    seen_found = False
    last_log = 0.0
    found_records = []
    anomaly_lines = []
    killed = False
    kill_reason = None
    in_grace = False
    grace_start = None
    taskkill_out = None
    rc = None
    while True:
        rc = proc.poll()
        now = time.time()
        elapsed = now - t0
        recs, invalid = read_case_files(outdir)
        valid_keys = {(r.get("pattern"), tuple(r.get("rep", []))) for r in recs}
        remaining = expected - len(valid_keys & expected_keys)
        st_counts = dict(sorted(Counter(r.get("status", "?") for r in recs).items()))
        found_now = [r for r in recs if r.get("FOUND")]
        # FOUND_FLAG is written by the driver as soon as a FOUND worker result arrives.
        flag_text = flag_path.read_text(encoding="utf-8").strip() if flag_path.exists() else None
        if rc is not None:
            log(f"DRIVER_EXIT rc={rc} elapsed={elapsed:.1f}s raw={len(recs)} remaining={remaining} statuses={st_counts}")
            break
        if elapsed >= args.max_wall and not in_grace:
            if remaining <= args.parallel and args.grace_final_wave > 0:
                in_grace = True
                grace_start = now
                log(f"CUTOFF_REACHED elapsed={elapsed:.1f}s raw={len(recs)} remaining={remaining} <= parallel={args.parallel}: "
                    f"granting final-wave grace up to {args.grace_final_wave:.0f}s")
            else:
                killed = True
                kill_reason = "max_wall_cutoff"
        elif in_grace and now - grace_start >= args.grace_final_wave:
            killed = True
            kill_reason = "final_wave_grace_expired"
        if killed:
            try:
                tk = subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"],
                                    capture_output=True, text=True, timeout=30)
                taskkill_out = (tk.stdout or "") + (tk.stderr or "")
            except Exception as e:
                taskkill_out = f"taskkill exception: {e!r}"
            try:
                proc.wait(timeout=30)
            except Exception:
                pass
            rc = proc.poll()
            log(f"CUTOFF_KILL reason={kill_reason} elapsed={elapsed:.1f}s driver_rc={rc} "
                f"taskkill={taskkill_out.strip()[:300]!r}")
            break
        # progress logging on count change or every log_every seconds
        if len(recs) != seen_done or now - last_log >= args.log_every or (found_now and not seen_found):
            line = (f"PROGRESS elapsed={elapsed:.1f}s raw={len(recs)}/{expected} remaining={remaining} "
                    f"statuses={st_counts} found_flag={bool(flag_text)}")
            dl = tail_text(driver_log, 1)
            if dl:
                line += " | last_driver: " + dl[-1][:160]
            if invalid:
                line += f" | temp_invalid={len(invalid)}"
            log(line)
            last_log = now
            seen_done = len(recs)
        if found_now and not seen_found:
            seen_found = True
            for r in found_now:
                found_records.append({k: r.get(k) for k in ("pattern", "rep", "status", "FOUND", "hex_A", "hex_R",
                                                              "model_x_count", "verification")})
            log("FOUND_DETECTED " + json.dumps(found_records[-1], ensure_ascii=False)[:4000])
        if flag_text and not any("FOUND_FLAG" in a for a in anomaly_lines):
            anomaly_lines.append("FOUND_FLAG: " + flag_text[:500])
        for ln in tail_text(driver_log, 20):
            if ("!!!" in ln or "Traceback" in ln or "ANOMALY" in ln) and ln not in anomaly_lines:
                anomaly_lines.append(ln[:500])
        time.sleep(args.poll)

    t_end = time.time()
    fo.close()
    fe.close()
    # settle: any surviving pattern_model children should be gone after taskkill /T
    time.sleep(2.0)
    recs, invalid = read_case_files(outdir)
    valid_keys = {(r.get("pattern"), tuple(r.get("rep", []))) for r in recs}
    missing_keys = sorted(expected_keys - valid_keys)
    found_now = [r for r in recs if r.get("FOUND")]
    st_counts = dict(sorted(Counter(r.get("status", "?") for r in recs).items()))
    summary_path = aroot / "cpsat" / f"{args.tag}_summary.json"
    drv_summary = None
    if summary_path.exists():
        try:
            drv_summary = json.loads(summary_path.read_text())
        except Exception:
            drv_summary = None
    solve_vals = [r["solve_s"] for r in recs if isinstance(r.get("solve_s"), (int, float))]
    proc_vals = [r.get("process_wall_measured") for r in drv_summary.get("cases", [])] if drv_summary else []
    proc_vals = [v for v in proc_vals if isinstance(v, (int, float))]
    boxed = dict(
        task="task-97 round22 a21 compact pattern suite (boxed run)",
        a=args.a, tag=args.tag, expected_cases=expected,
        parameters=dict(timeout=args.timeout, workers=args.workers, parallel=args.parallel,
                        seed=args.seed, n2_upper=args.n2_upper, max_wall_s=args.max_wall,
                        grace_final_wave_s=args.grace_final_wave),
        driver_pid=proc.pid, driver_cmd=cmd, driver_returncode=rc,
        start_time=start_iso, end_time=time.strftime("%Y-%m-%d %H:%M:%S"),
        elapsed_s=round(t_end - t0, 2),
        killed_by_timebox=killed, kill_reason=kill_reason, in_final_wave_grace=in_grace,
        grace_used_s=round(t_end - grace_start, 2) if grace_start is not None else 0.0,
        taskkill_output=taskkill_out,
        raw_case_json_count=len(recs), raw_status_counts=st_counts,
        invalid_or_incomplete_raw_files=invalid,
        remaining_count=len(missing_keys),
        remaining_cases=[dict(pattern=pn, rep=list(rep)) for pn, rep in missing_keys],
        driver_summary_present=drv_summary is not None,
        driver_summary_n_cases=drv_summary.get("n_cases") if drv_summary else None,
        driver_summary_total_wall_s=drv_summary.get("total_wall_s") if drv_summary else None,
        driver_summary_all_infeasible=drv_summary.get("all_infeasible") if drv_summary else None,
        driver_summary_any_found=drv_summary.get("any_found") if drv_summary else None,
        any_found=bool(found_now) or bool(drv_summary and drv_summary.get("any_found")),
        found_cases=[{k: r.get(k) for k in ("pattern", "rep", "status", "FOUND", "hex_A", "hex_R",
                                            "model_x_count", "verification")} for r in found_now],
        anomaly_lines=anomaly_lines,
        all_cases_complete=bool(len(missing_keys) == 0 and drv_summary is not None and rc == 0
                                and not killed and not invalid),
        solve_s_summary=(dict(n=len(solve_vals), min=round(min(solve_vals), 3), max=round(max(solve_vals), 3),
                              median=round(statistics.median(solve_vals), 3), sum=round(sum(solve_vals), 3))
                         if solve_vals else None),
        process_wall_measured_summary=(dict(n=len(proc_vals), min=round(min(proc_vals), 2), max=round(max(proc_vals), 2),
                                            median=round(statistics.median(proc_vals), 2), sum=round(sum(proc_vals), 2))
                                       if proc_vals else None),
        driver_log=driver_log.name, driver_err=driver_err.name, monitor_log=mon_path.name,
        driver_log_tail=tail_text(driver_log, 12), driver_err_tail=tail_text(driver_err, 12),
    )
    box_path.write_text(json.dumps(boxed, indent=1) + "\n", encoding="utf-8")
    log("BOXED_END " + json.dumps({k: boxed[k] for k in ("all_cases_complete", "raw_case_json_count",
                                                        "remaining_count", "driver_returncode",
                                                        "killed_by_timebox", "kill_reason", "elapsed_s",
                                                        "raw_status_counts", "any_found", "in_final_wave_grace")}))
    mon.close()
    if boxed["all_cases_complete"]:
        sys.exit(0)
    if killed:
        sys.exit(3)
    sys.exit(1)


if __name__ == "__main__":
    main()
