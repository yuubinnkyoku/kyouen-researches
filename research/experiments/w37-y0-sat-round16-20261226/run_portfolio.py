"""Launch the round15 fixed-Y0 SAT portfolio with a hard global wall deadline.

All jobs are independent worker processes (solve_one.py).  A job that returns
UNSAT/SAT finishes early; its slot then picks the next queued configuration.
Every process still alive at the global deadline is killed.  Results are
validated inside each worker; this launcher adds a second summary audit.
"""
from __future__ import annotations
import argparse
import ctypes
from ctypes import wintypes
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


class _FILETIME(ctypes.Structure):
    _fields_ = [("lo", wintypes.DWORD), ("hi", wintypes.DWORD)]


class _PMC(ctypes.Structure):
    _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD),
                ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
                ("QuotaPeakPagedPoolUsage", ctypes.c_size_t), ("QuotaPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t), ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t)]


def sample_windows_process(pid):
    """Return user/kernel CPU seconds and working-set MB for a live pid."""
    try:
        k32 = ctypes.windll.kernel32
        h = k32.OpenProcess(0x1000, False, int(pid))  # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return None
        try:
            c, e, ki, u = _FILETIME(), _FILETIME(), _FILETIME(), _FILETIME()
            ok = k32.GetProcessTimes(h, ctypes.byref(c), ctypes.byref(e), ctypes.byref(ki), ctypes.byref(u))
            if not ok:
                return None
            def ft(f):
                return (f.hi * 2**32 + f.lo) * 1e-7
            out = {"user_s": round(ft(u), 2), "kernel_s": round(ft(ki), 2)}
            out["cpu_s"] = round(out["user_s"] + out["kernel_s"], 2)
            pmc = _PMC(); pmc.cb = ctypes.sizeof(_PMC)
            try:
                if ctypes.windll.psapi.GetProcessMemoryInfo(h, ctypes.byref(pmc), pmc.cb):
                    out["rss_mb"] = round(pmc.WorkingSetSize / 1048576, 1)
                    out["peak_rss_mb"] = round(pmc.PeakWorkingSetSize / 1048576, 1)
            except Exception:
                pass
            return out
        finally:
            k32.CloseHandle(h)
    except Exception:
        return None


def read_result(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--wall", type=float, default=1380.0)
    ap.add_argument("--max-parallel", type=int, default=22)
    ap.add_argument("--config", default=str(HERE / "configs.json"))
    ap.add_argument("--tag", default="")
    args = ap.parse_args()
    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    jobs = cfg["jobs"]
    ids = [j["id"] for j in jobs]
    resdir = HERE / "results"
    logdir = HERE / "logs"
    resdir.mkdir(exist_ok=True)
    logdir.mkdir(exist_ok=True)
    for jid in ids:
        p = resdir / f"{jid}.json"
        if p.exists():
            p.unlink()
    start = time.time()
    deadline = start + args.wall
    queued = list(ids)
    active = {}  # id -> dict(proc, fo, fe, start)
    finished = {}
    killed = {}
    sat_found = None
    last_beat = 0.0
    def emit(msg):
        print(f"[{time.strftime('%H:%M:%S')} +{time.time()-start:7.1f}s] {msg}", flush=True)
    emit(f"START wall={args.wall}s max_parallel={args.max_parallel} jobs={len(jobs)}; first={queued[:args.max_parallel]}")
    while True:
        now = time.time()
        # launch as many as allowed
        while queued and len(active) < args.max_parallel and now < deadline and sat_found is None:
            jid = queued.pop(0)
            fo = open(logdir / f"{jid}.out", "w", encoding="utf-8")
            fe = open(logdir / f"{jid}.err", "w", encoding="utf-8")
            env = dict(os.environ)
            env["PYTHONUNBUFFERED"] = "1"
            proc = subprocess.Popen([sys.executable, str(HERE / "solve_one.py"), "--config", args.config, "--id", jid],
                                    stdout=fo, stderr=fe, env=env)
            active[jid] = {"proc": proc, "fo": fo, "fe": fe, "start": time.time()}
            emit(f"LAUNCH {jid} pid={proc.pid}")
        # reap
        for jid in list(active):
            info = active[jid]
            proc = info["proc"]
            rp = resdir / f"{jid}.json"
            if rp.exists():
                r = read_result(rp)
                if r is not None:
                    proc.wait()
                    info["fo"].close(); info["fe"].close()
                    del active[jid]
                    wall = round(time.time() - info["start"], 2)
                    finished[jid] = {
                        "status": r.get("status"), "wall_s": wall, "solve_wall_s": r.get("solve_wall_s"),
                        "stats": r.get("stats"), "VALID": r.get("VALID"), "error": r.get("error"),
                        "witness": f"witnesses/{jid}.json" if r.get("VALID") else None,
                    }
                    emit(f"RESULT {jid} status={r.get('status')} wall={wall}s solve={r.get('solve_wall_s')}s stats={r.get('stats')}")
                    if r.get("status") == "SAT" and r.get("VALID"):
                        sat_found = jid
                        emit(f"*** SAT_VALID *** {jid} witness=witnesses/{jid}.json mask={r['model']['mask_hex']} full_lines={r['model']['full_lines']}")
                    continue
            rc = proc.poll()
            if rc is not None:
                # give a just-finished process a moment to flush its result file
                time.sleep(0.15)
                r = read_result(rp)
                info["fo"].close(); info["fe"].close()
                del active[jid]
                wall = round(time.time() - info["start"], 2)
                if r is not None:
                    finished[jid] = {"status": r.get("status"), "wall_s": wall, "solve_wall_s": r.get("solve_wall_s"),
                                     "stats": r.get("stats"), "VALID": r.get("VALID"), "error": r.get("error")}
                    emit(f"RESULT(exit) {jid} status={r.get('status')} wall={wall}s")
                    if r.get("status") == "SAT" and r.get("VALID"):
                        sat_found = jid
                        emit(f"*** SAT_VALID *** {jid} witness=witnesses/{jid}.json mask={r['model']['mask_hex']}")
                else:
                    finished[jid] = {"status": "CRASH_NO_RESULT", "rc": rc, "wall_s": wall}
                    emit(f"CRASH {jid} rc={rc} wall={wall}s stderr_tail={(logdir / f'{jid}.err').read_text(errors='replace')[-300:]!r}")
        if sat_found is not None:
            # stop all other running jobs immediately; problem is solved positively
            for jid in list(active):
                info = active[jid]
                try:
                    info["proc"].kill()
                except Exception:
                    pass
            for jid in list(active):
                info = active[jid]
                try:
                    info["proc"].wait(timeout=10)
                except Exception:
                    pass
                info["fo"].close(); info["fe"].close()
                killed[jid] = "KILLED_AFTER_SAT"
                del active[jid]
            break
        now = time.time()
        if now >= deadline:
            for jid in list(active):
                info = active[jid]
                proc = info["proc"]
                rp = resdir / f"{jid}.json"
                r = read_result(rp) if rp.exists() else None
                wall = round(time.time() - info["start"], 2)
                proc_sample = sample_windows_process(proc.pid) if proc.poll() is None else None
                try:
                    proc.kill()
                except Exception:
                    pass
                try:
                    proc.wait(timeout=10)
                except Exception:
                    pass
                info["fo"].close(); info["fe"].close()
                if r is not None:
                    finished[jid] = {"status": r.get("status"), "wall_s": wall, "solve_wall_s": r.get("solve_wall_s"),
                                     "stats": r.get("stats"), "VALID": r.get("VALID")}
                    emit(f"RESULT(at deadline) {jid} status={r.get('status')}")
                else:
                    timeout_rec = {
                        "id": jid, "status": "TIMEOUT", "wall_s": wall,
                        "note": "killed by launcher at global wall deadline; no solver result; UNKNOWN not UNSAT",
                        "pid": proc.pid,
                        "process_sample_at_timeout": proc_sample,
                    }
                    rp.write_text(json.dumps(timeout_rec, indent=1) + "\n", encoding="utf-8")
                    finished[jid] = {"status": "TIMEOUT", "wall_s": wall, "process_sample_at_timeout": proc_sample}
                    emit(f"TIMEOUT {jid} wall={wall}s sample={proc_sample} -> killed, recorded UNKNOWN/TIMEOUT")
                del active[jid]
            break
        if now - last_beat >= 30.0:
            last_beat = now
            emit(f"HEARTBEAT elapsed={round(now-start,1)}s active={len(active)} queued={len(queued)} finished={len(finished)} alive={sorted(active)}")
        time.sleep(0.25)
    summary = {
        "wall_budget_s": args.wall, "max_parallel": args.max_parallel, "n_jobs": len(jobs),
        "elapsed_s": round(time.time() - start, 2), "sat_found": sat_found,
        "finished": finished, "killed_after_sat": killed, "queued_never_started": queued,
        "config_order": ids,
        "verdict_note": "SAT only if VALID true and independently reverified from witnesses. UNSAT solver-reported unless proof verification present. TIMEOUT/CRASH are UNKNOWN.",
    }
    (HERE / f"summary{('_' + args.tag) if args.tag else ''}.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    emit(f"ALL_DONE elapsed={summary['elapsed_s']}s sat_found={sat_found} finished_statuses={ {k: v['status'] for k, v in finished.items()} } queued={len(queued)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
