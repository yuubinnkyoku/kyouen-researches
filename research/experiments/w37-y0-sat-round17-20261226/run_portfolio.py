"""Round17 dedicated fixed-Y0 SAT portfolio launcher with hard external deadline.

All jobs are independent single-thread worker processes (solve_one.py), each
in its own subprocess.  A job that returns SAT/UNSAT finishes early; its slot
then picks the next queued configuration.  Every process still alive at the
global deadline is externally killed and its Win32 user/kernel CPU and RSS are
sampled immediately before the kill.  A separate watchdog process
(watchdog_r17.py) provides an independent kill backstop if this launcher dies.
SAT models are validated inside the worker; the launcher records the witness
and stops every other worker immediately.
"""
from __future__ import annotations
import argparse
import atexit
import ctypes
from ctypes import wintypes
import json
import os
import subprocess
import sys
import time
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
ACTIVE = {}  # id -> info, shared with atexit emergency cleanup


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


def atomic_write(path: Path, text: str) -> bool:
    """Best-effort atomic replace that never crashes the launcher.

    On Windows os.replace onto a file that an external monitor briefly has
    open can raise PermissionError (the first round17 attempt aborted this
    way when status_r17.json was read through Python while being replaced).
    Status/telemetry writes are strictly optional, so retry, then fall back to
    a direct in-place write; return False only if both fail.
    """
    tmp = path.with_name(path.name + ".tmp")
    try:
        tmp.write_text(text, encoding="utf-8")
    except OSError:
        tmp = None
    if tmp is not None:
        for attempt in range(5):
            try:
                os.replace(tmp, path)
                return True
            except PermissionError:
                time.sleep(0.03 * (attempt + 1))
            except OSError:
                break
    try:
        path.write_text(text, encoding="utf-8")
        return True
    except OSError:
        return False


def emergency_kill():
    for jid, info in list(ACTIVE.items()):
        try:
            info["proc"].kill()
        except Exception:
            pass


atexit.register(emergency_kill)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--wall", type=float, default=1200.0)
    ap.add_argument("--max-parallel", type=int, default=16)
    ap.add_argument("--config", default=str(HERE / "configs_r17.json"))
    ap.add_argument("--tag", default="r17")
    ap.add_argument("--sample-every", type=float, default=10.0)
    ap.add_argument("--heartbeat", type=float, default=30.0)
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
    # active: id -> dict(proc, fo, fe, start, pid)
    ACTIVE.clear()
    finished = {}
    killed = {}
    samples = {}   # id -> {n, first_cpu_s, last_cpu_s, peak_cpu_s, peak_rss_mb, last, at}
    sat_found = None
    launcher_log = HERE / f"launcher_{args.tag}.out"
    if launcher_log.exists():
        launcher_log.unlink()
    launcher_fh = open(launcher_log, "a", encoding="utf-8")

    def emit(msg):
        line = f"[{time.strftime('%H:%M:%S')} +{time.time()-start:7.1f}s] {msg}"
        print(line, flush=True)
        launcher_fh.write(line + "\n")
        launcher_fh.flush()

    def sample_active(now, reason="periodic"):
        for jid, info in list(ACTIVE.items()):
            proc = info["proc"]
            if proc.poll() is not None:
                continue
            s = sample_windows_process(info["pid"])
            if s is None:
                continue
            rec = samples.setdefault(jid, {"n": 0, "first_at_elapsed_s": None,
                                           "peak_cpu_s": 0.0, "peak_rss_mb": 0.0,
                                           "last": None, "last_at_elapsed_s": None,
                                           "peak_cpu_s_at_elapsed_s": None})
            rec["n"] += 1
            el = round(now - start, 2)
            if rec["first_at_elapsed_s"] is None:
                rec["first_at_elapsed_s"] = el
            rec["last"] = s
            rec["last_at_elapsed_s"] = el
            if s.get("cpu_s", 0.0) >= rec["peak_cpu_s"]:
                rec["peak_cpu_s"] = s.get("cpu_s", 0.0)
                rec["peak_cpu_s_at_elapsed_s"] = el
            rec["peak_rss_mb"] = max(rec["peak_rss_mb"], s.get("peak_rss_mb", s.get("rss_mb", 0.0)))
            rec["last_reason"] = reason
        return {jid: samples[jid]["last"] for jid in ACTIVE if jid in samples}

    def write_active_file():
        lines = "".join(f"{info['pid']} {jid}\n" for jid, info in ACTIVE.items())
        atomic_write(activefile, lines)

    statusfile = HERE / f"status_{args.tag}.json"
    activefile = HERE / "active_pids_r17.txt"
    donefile = HERE / "done_r17.flag"
    for old in (statusfile, activefile, donefile, HERE / "watchdog_r17.log"):
        if old.exists():
            old.unlink()
    atomic_write(activefile, "")
    watchdog_proc = subprocess.Popen(
        [sys.executable, str(HERE / "watchdog_r17.py"), "--parent-pid", str(os.getpid()),
         "--active", str(activefile), "--done", str(donefile), "--deadline", str(deadline),
         "--log", str(HERE / "watchdog_r17.log")],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd=str(HERE))
    meta = {"tag": args.tag, "launcher_pid": os.getpid(), "watchdog_pid": watchdog_proc.pid,
            "start_epoch": start, "start_local": time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime(start)),
            "deadline_epoch": deadline, "wall_budget_s": args.wall, "max_parallel": args.max_parallel,
            "n_jobs": len(jobs), "config": str(args.config)}
    atomic_write(HERE / f"launcher_meta_{args.tag}.json", json.dumps(meta, indent=1) + "\n")

    def write_status(now, phase):
        act = []
        for jid, info in ACTIVE.items():
            rec = samples.get(jid, {})
            act.append({"id": jid, "pid": info["pid"], "wall_s": round(now - info["start"], 2),
                        "last_sample": rec.get("last"), "peak_cpu_s": rec.get("peak_cpu_s"),
                        "peak_rss_mb": rec.get("peak_rss_mb"), "n_samples": rec.get("n", 0)})
        status = {
            "tag": args.tag, "phase": phase,
            "now_local": time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime(now)),
            "now_epoch": round(now, 2), "start_epoch": start, "deadline_epoch": deadline,
            "wall_budget_s": args.wall, "max_parallel": args.max_parallel,
            "elapsed_s": round(now - start, 2), "remaining_s": round(max(0.0, deadline - now), 2),
            "active": act, "queued": list(queued),
            "finished_statuses": {k: v.get("status") for k, v in finished.items()},
            "sat_found": sat_found,
        }
        try:
            atomic_write(statusfile, json.dumps(status, indent=1) + "\n")
        except Exception:
            # Telemetry must never terminate the portfolio.
            pass

    def close_proc(info):
        try:
            info["fo"].close()
        except Exception:
            pass
        try:
            info["fe"].close()
        except Exception:
            pass

    def record_completed(jid, r, wall):
        rec = {"status": r.get("status"), "wall_s": wall, "solve_wall_s": r.get("solve_wall_s"),
               "stats": r.get("stats"), "VALID": r.get("VALID"), "error": r.get("error"),
               "witness": f"witnesses/{jid}.json" if r.get("VALID") else None}
        if jid in samples:
            rec["peak_rss_mb_sampled"] = samples[jid].get("peak_rss_mb")
            rec["peak_cpu_s_sampled"] = samples[jid].get("peak_cpu_s")
        finished[jid] = rec
        return rec

    emit(f"START tag={args.tag} wall={args.wall}s max_parallel={args.max_parallel} jobs={len(jobs)} launcher_pid={os.getpid()} watchdog_pid={watchdog_proc.pid}")
    emit(f"CONFIG_ORDER {ids}")
    error_text = None
    last_beat = 0.0
    last_sample = time.time()
    last_status_write = 0.0
    try:
        while True:
            now = time.time()
            # Launch as many as allowed.
            while queued and len(ACTIVE) < args.max_parallel and now < deadline and sat_found is None:
                jid = queued.pop(0)
                fo = open(logdir / f"{jid}.out", "w", encoding="utf-8")
                fe = open(logdir / f"{jid}.err", "w", encoding="utf-8")
                env = dict(os.environ)
                env["PYTHONUNBUFFERED"] = "1"
                proc = subprocess.Popen(
                    [sys.executable, str(HERE / "solve_one.py"), "--config", str(Path(args.config).resolve()), "--id", jid],
                    stdout=fo, stderr=fe, env=env, cwd=str(HERE))
                ACTIVE[jid] = {"proc": proc, "fo": fo, "fe": fe, "start": time.time(), "pid": proc.pid}
                emit(f"LAUNCH {jid} pid={proc.pid}")
            write_active_file()
            # Reap finished jobs.
            for jid in list(ACTIVE):
                info = ACTIVE[jid]
                proc = info["proc"]
                rp = resdir / f"{jid}.json"
                if rp.exists():
                    r = read_result(rp)
                    if r is not None:
                        try:
                            proc.wait(timeout=10)
                        except Exception:
                            pass
                        wall = round(time.time() - info["start"], 2)
                        close_proc(info)
                        del ACTIVE[jid]
                        record_completed(jid, r, wall)
                        emit(f"RESULT {jid} status={r.get('status')} wall={wall}s solve={r.get('solve_wall_s')}s stats={r.get('stats')}")
                        if r.get("status") == "SAT" and r.get("VALID"):
                            sat_found = jid
                            emit(f"*** SAT_VALID *** {jid} witness=witnesses/{jid}.json mask={r['model']['mask_hex']} full_lines={r['model']['full_lines']}")
                        write_active_file()
                        continue
                rc = proc.poll()
                if rc is not None:
                    time.sleep(0.2)
                    r = read_result(rp)
                    wall = round(time.time() - info["start"], 2)
                    close_proc(info)
                    del ACTIVE[jid]
                    if r is not None:
                        record_completed(jid, r, wall)
                        emit(f"RESULT(exit) {jid} status={r.get('status')} wall={wall}s")
                        if r.get("status") == "SAT" and r.get("VALID"):
                            sat_found = jid
                            emit(f"*** SAT_VALID *** {jid} witness=witnesses/{jid}.json mask={r['model']['mask_hex']}")
                    else:
                        try:
                            err_tail = (logdir / f"{jid}.err").read_text(encoding="utf-8", errors="replace")[-500:]
                        except Exception:
                            err_tail = ""
                        finished[jid] = {"status": "CRASH_NO_RESULT", "rc": rc, "wall_s": wall, "stderr_tail": err_tail}
                        emit(f"CRASH {jid} rc={rc} wall={wall}s stderr_tail={err_tail!r}")
                    write_active_file()
            if sat_found is not None:
                # Stop every other running job immediately; problem solved positively.
                for jid in list(ACTIVE):
                    info = ACTIVE[jid]
                    proc = info["proc"]
                    wall = round(time.time() - info["start"], 2)
                    s = sample_windows_process(info["pid"]) if proc.poll() is None else None
                    try:
                        proc.kill()
                    except Exception:
                        pass
                    try:
                        proc.wait(timeout=10)
                    except Exception:
                        pass
                    close_proc(info)
                    del ACTIVE[jid]
                    killed[jid] = "KILLED_AFTER_SAT"
                    finished[jid] = {"status": "KILLED_AFTER_SAT", "wall_s": wall, "process_sample_at_kill": s}
                    emit(f"KILL_AFTER_SAT {jid} wall={wall}s sample={s}")
                write_active_file()
                break
            if not queued and not ACTIVE:
                emit("NO_ACTIVE_AND_NO_QUEUE: all jobs completed before deadline")
                break
            now = time.time()
            if now - last_sample >= args.sample_every:
                sample_active(now, reason="periodic")
                last_sample = now
                write_active_file()
            if now - last_beat >= args.heartbeat:
                last_beat = now
                act_info = []
                for jid, info in ACTIVE.items():
                    rec = samples.get(jid, {})
                    last = rec.get("last") or {}
                    act_info.append(f"{jid}[pid={info['pid']} wall={round(now-info['start'],1)} cpu={last.get('cpu_s')} rss={last.get('rss_mb')}]")
                emit(f"HEARTBEAT elapsed={round(now-start,1)}s active={len(ACTIVE)} queued={len(queued)} finished={len(finished)} " + " ".join(act_info))
            if now - last_status_write >= 5.0 or (now - last_beat) < 0.5:
                write_status(now, "running")
                last_status_write = now
            now = time.time()
            if now >= deadline:
                # External hard kill at global deadline, sampling each live process first.
                for jid in list(ACTIVE):
                    info = ACTIVE[jid]
                    proc = info["proc"]
                    rp = resdir / f"{jid}.json"
                    r = read_result(rp) if rp.exists() else None
                    wall = round(time.time() - info["start"], 2)
                    proc_sample = sample_windows_process(info["pid"]) if proc.poll() is None else None
                    if proc_sample is not None:
                        rec = samples.setdefault(jid, {"n": 0, "first_at_elapsed_s": None,
                                                       "peak_cpu_s": 0.0, "peak_rss_mb": 0.0,
                                                       "last": None, "last_at_elapsed_s": None,
                                                       "peak_cpu_s_at_elapsed_s": None})
                        rec["n"] += 1
                        el = round(time.time() - start, 2)
                        if rec["first_at_elapsed_s"] is None:
                            rec["first_at_elapsed_s"] = el
                        rec["last"] = proc_sample
                        rec["last_at_elapsed_s"] = el
                        rec["peak_cpu_s"] = max(rec["peak_cpu_s"], proc_sample.get("cpu_s", 0.0))
                        rec["peak_rss_mb"] = max(rec["peak_rss_mb"], proc_sample.get("peak_rss_mb", proc_sample.get("rss_mb", 0.0)))
                        rec["last_reason"] = "deadline"
                    try:
                        proc.kill()
                    except Exception:
                        pass
                    try:
                        proc.wait(timeout=10)
                    except Exception:
                        pass
                    close_proc(info)
                    del ACTIVE[jid]
                    rec = samples.get(jid, {})
                    if r is not None:
                        record_completed(jid, r, wall)
                        emit(f"RESULT(at deadline) {jid} status={r.get('status')} wall={wall}s")
                        if r.get("status") == "SAT" and r.get("VALID"):
                            sat_found = jid
                            emit(f"*** SAT_VALID *** {jid} witness=witnesses/{jid}.json")
                    else:
                        timeout_rec = {
                            "id": jid, "status": "TIMEOUT", "wall_s": wall,
                            "note": "externally killed by launcher at global wall deadline; no solver result; UNKNOWN not UNSAT",
                            "pid": info["pid"],
                            "process_sample_at_timeout": proc_sample,
                            "sampled_peak_cpu_s": rec.get("peak_cpu_s"),
                            "sampled_peak_rss_mb": rec.get("peak_rss_mb"),
                            "sample_count": rec.get("n"),
                        }
                        atomic_write(rp, json.dumps(timeout_rec, indent=1) + "\n")
                        finished[jid] = {"status": "TIMEOUT", "wall_s": wall,
                                         "process_sample_at_timeout": proc_sample,
                                         "sampled_peak_cpu_s": rec.get("peak_cpu_s"),
                                         "sampled_peak_rss_mb": rec.get("peak_rss_mb"),
                                         "sample_count": rec.get("n")}
                        emit(f"TIMEOUT {jid} wall={wall}s sample={proc_sample} -> externally killed, recorded UNKNOWN/TIMEOUT")
                write_active_file()
                break
            time.sleep(0.2)
    except BaseException as e:
        error_text = f"{type(e).__name__}: {e}\n{traceback.format_exc()}"
        emit(f"LAUNCHER_EXCEPTION {error_text!r}")
    finally:
        # Emergency cleanup of any worker still tracked.
        for jid in list(ACTIVE):
            info = ACTIVE[jid]
            try:
                proc_sample = sample_windows_process(info["pid"]) if info["proc"].poll() is None else None
                info["proc"].kill()
                info["proc"].wait(timeout=10)
            except Exception:
                proc_sample = None
            close_proc(info)
            del ACTIVE[jid]
            killed[jid] = "KILLED_LAUNCHER_FINALLY"
            finished[jid] = {"status": "KILLED_LAUNCHER_FINALLY", "wall_s": round(time.time() - info["start"], 2),
                             "process_sample_at_kill": proc_sample}
            emit(f"KILL_FINALLY {jid} metadata={finished[jid]}")
        write_active_file()
        # Tell guardian this was a normal shutdown.
        atomic_write(donefile, f"done {time.strftime('%Y-%m-%dT%H:%M:%S%z')} pid={os.getpid()}\n")
        wd_rc = None
        try:
            wd_rc = watchdog_proc.wait(timeout=8)
        except Exception:
            try:
                watchdog_proc.kill()
            except Exception:
                pass
        now = time.time()
        summary = {
            "tag": args.tag, "wall_budget_s": args.wall, "max_parallel": args.max_parallel,
            "n_jobs": len(jobs),
            "start_local": time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime(start)),
            "end_local": time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime(now)),
            "elapsed_s": round(now - start, 2), "sat_found": sat_found,
            "finished": finished, "killed_after_sat": killed,
            "queued_never_started": queued, "config_order": ids,
            "launcher_pid": os.getpid(), "watchdog_pid": watchdog_proc.pid, "watchdog_exit_code": wd_rc,
            "launcher_error": error_text,
            "samples": samples,
            "verdict_note": "SAT only if VALID true and independently reverified from witnesses. UNSAT solver-reported unless proof verification present. TIMEOUT/CRASH are UNKNOWN.",
        }
        atomic_write(HERE / f"summary_{args.tag}.json", json.dumps(summary, indent=1) + "\n")
        try:
            write_status(time.time(), "finished")
        except Exception:
            pass
        emit(f"ALL_DONE elapsed={summary['elapsed_s']}s sat_found={sat_found} finished_statuses={ {k: v['status'] for k, v in finished.items()} } queued={len(queued)} watchdog_rc={wd_rc} launcher_error={error_text is not None}")
        launcher_fh.close()
    return 0 if error_text is None and sat_found is None else 0


if __name__ == "__main__":
    sys.exit(main())
