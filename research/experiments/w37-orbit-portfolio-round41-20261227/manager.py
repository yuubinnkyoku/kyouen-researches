"""Portfolio manager: launch diverse incremental CaDiCaL195 workers over the
286-orbit-blocked residual CNF, monitor shared registry/classifications/alerts,
then stop at the deadline and finalize.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import *  # noqa

WORKER_SPECS = [
    # id, chunk_mode, budget, phases, phase_p, config, rephase_each
    dict(worker_id="w01", chunk_mode="unbounded", budget=0, phases="y0", seed=0,
         config={"seed": 0}),
    dict(worker_id="w02", chunk_mode="unbounded", budget=0, phases="random", phase_p=0.20, seed=3,
         config={"seed": 3}),
    dict(worker_id="w03", chunk_mode="unbounded", budget=0, phases="random", phase_p=0.35, seed=7,
         config={"seed": 7, "shuffle": 1}),
    dict(worker_id="w04", chunk_mode="unbounded", budget=0, phases="inverse_y0", seed=11,
         config={"seed": 11, "polarity": -1}),
    dict(worker_id="w05", chunk_mode="unbounded", budget=0, phases="random_sign", seed=23,
         config={"seed": 23, "phase": 0}),
    dict(worker_id="w06", chunk_mode="unbounded", budget=0, phases="random", phase_p=0.10, seed=101,
         config={"seed": 101, "forcephase": 1, "phase": 0}),
    dict(worker_id="w07", chunk_mode="chunked", budget=30000, phases="y0", seed=17,
         config={"seed": 17}),
    dict(worker_id="w08", chunk_mode="chunked", budget=100000, phases="random", phase_p=0.258, seed=29,
         config={"seed": 29, "shuffle": 1}),
    dict(worker_id="w09", chunk_mode="chunked", budget=120000, phases="inverse_y0", seed=43,
         config={"seed": 43, "polarity": 1, "phase": 0}),
    dict(worker_id="w10", chunk_mode="chunked", budget=150000, phases="random", phase_p=0.10, seed=59,
         config={"seed": 59, "forcephase": 1, "walk": 0}),
    dict(worker_id="w11", chunk_mode="chunked", budget=180000, phases="random_sign", seed=71,
         config={"seed": 71, "warm": 1}),
    dict(worker_id="w12", chunk_mode="chunked", budget=200000, phases="random", phase_p=0.50, seed=89,
         config={"seed": 89, "walk": 1}),
    dict(worker_id="w13", chunk_mode="chunked", budget=250000, phases="y0", seed=131,
         config={"seed": 131, "phase": 0}),
    dict(worker_id="w14", chunk_mode="chunked", budget=300000, phases="random", phase_p=0.30, seed=173,
         config={"seed": 173, "shuffle": 1}, rephase_each=1),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stop-at", default=None,
                    help="ISO local time with offset, e.g. 2026-12-28T07:34:20+09:00")
    ap.add_argument("--duration", type=float, default=1740.0)
    ap.add_argument("--workers", default=None, help="comma-separated worker ids subset")
    args = ap.parse_args()
    RUN.mkdir(exist_ok=True)
    CLS.mkdir(exist_ok=True)
    logf = open(RUN / "manager.log", "a", encoding="utf-8", buffering=1, newline="\n")

    def mlog(msg):
        line = f"[manager {now_iso()}] {msg}"
        print(line, flush=True)
        logf.write(line + "\n")
        logf.flush()

    start = time.time()
    if args.stop_at:
        stop_dt = dt.datetime.fromisoformat(args.stop_at)
        if stop_dt.tzinfo is None:
            stop_dt = stop_dt.astimezone()
        stop = stop_dt.timestamp()
    else:
        stop = start + args.duration
    if stop <= start + 5:
        raise SystemExit(f"stop time {stop} too close/past; now={start}")
    specs = [dict(s) for s in WORKER_SPECS]
    if args.workers:
        wanted = set(args.workers.split(","))
        specs = [s for s in specs if s["worker_id"] in wanted]
    # Clean stale state from any prior launch (only our new scratch run dir).
    for p in [LOCKFILE, RUN / "STOP_CLASSIFIER"]:
        try:
            p.unlink()
        except FileNotFoundError:
            pass
    (RUN / "worker_specs.json").write_text(json.dumps(specs, indent=1), encoding="utf-8")
    known_summary = json.loads((EXP / "known_summary.json").read_text())
    n_known = int(known_summary["registry_rows_initial"])
    assert n_known == 286
    rows = read_registry()
    assert len(rows) == 286, len(rows)
    run_meta = {
        "start_epoch": start, "start_wall": dt.datetime.fromtimestamp(start).astimezone().isoformat(),
        "stop_epoch": stop, "stop_wall": dt.datetime.fromtimestamp(stop).astimezone().isoformat(),
        "duration_s": stop - start, "n_workers": len(specs),
        "registry_known_orbits": n_known, "registry_known_raw_blocks": 37296,
        "solver": "pysat Cadical195 incremental CaDiCaL 1.9.5", "python": sys.version,
        "host_cwd": os.getcwd(), "scratch": str(EXP), "combined_with_lead_generated286": True,
    }
    (RUN / "run_meta.json").write_text(json.dumps(run_meta, indent=1), encoding="utf-8")
    mlog(f"START stop_wall={run_meta['stop_wall']} duration_s={stop-start:.1f} workers={len(specs)} "
         f"known_orbits={n_known} known_raw_blocks=37296")

    env = dict(os.environ)
    env["PYTHONUNBUFFERED"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    procs = {}
    log_handles = []

    def launch(name, argv):
        logpath = RUN / f"{name}.stdout.log"
        fh = open(logpath, "ab", buffering=0)
        log_handles.append(fh)
        p = subprocess.Popen(argv, cwd=str(ROOT), env=env, stdout=fh, stderr=subprocess.STDOUT)
        procs[name] = {"proc": p, "log": str(logpath), "kind": "classifier" if name == "classifier" else "worker"}
        return p

    launch("classifier", [sys.executable, "-u", str(EXP / "classifier.py")])
    for s in specs:
        launch(s["worker_id"], [sys.executable, "-u", str(EXP / "worker.py"), "--worker-id", s["worker_id"]])
    mlog("LAUNCHED " + " ".join(s["worker_id"] for s in specs) + " classifier")

    seen_ids = set()
    seen_class = {}
    alerts_path = CLS / "alerts.log"
    seen_alert_lines = 0
    reported_exit = set()
    last_status = 0.0
    stop_file = RUN / "STOP_CLASSIFIER"
    while time.time() < stop:
        try:
            rows = read_registry_locked()
            for r in rows:
                oid = int(r["orbit_id"])
                if oid <= n_known or oid in seen_ids:
                    continue
                seen_ids.add(oid)
                mlog(f"NEW_ORBIT orbit_id={oid} worker={r['worker']} elapsed_s={r['elapsed_s']} "
                     f"orbit_size={r['orbit_size']} stab={r['stab_order']} raw_hex={r['raw_hex']}")
            for c in read_classification():
                oid = int(c["orbit_id"])
                if oid not in seen_class:
                    seen_class[oid] = c
                    mlog(f"CLASSIFIED orbit_id={oid} status={c['status']} direct_label={c['direct_label']} "
                         f"direct_hit={c['direct_hit_step']} spwalk_hit={c['spwalk_hit_step']} "
                         f"terminal_label={c['terminal_label']} wall_s={c['classifier_wall_s']}")
            if alerts_path.exists():
                lines = alerts_path.read_text(encoding="utf-8").splitlines()
                while seen_alert_lines < len(lines):
                    mlog("ALERT " + lines[seen_alert_lines])
                    seen_alert_lines += 1
            for name, info in procs.items():
                if name in reported_exit:
                    continue
                rc = info["proc"].poll()
                if rc is not None:
                    reported_exit.add(name)
                    mlog(f"EXIT {name} returncode={rc}")
            now = time.time()
            if now - last_status >= 30.0:
                last_status = now
                n_pending = sum(1 for r in rows if r.get("classification") == "PENDING")
                mlog(f"STATUS elapsed_s={now-start:.1f} new_orbits={len(seen_ids)} "
                     f"classified={len(seen_class)} pending={n_pending} "
                     f"live=" + ",".join(n for n in procs if n not in reported_exit))
        except Exception as e:
            mlog(f"MONITOR_EXCEPTION {type(e).__name__}: {e}")
        time.sleep(0.8)

    mlog("STOP_DEADLINE_REACHED terminating live workers")
    stop_file.write_text(now_iso() + "\n", encoding="utf-8")
    # Terminate workers first; classifier gets time to finish pending orbit(s).
    for name, info in procs.items():
        if name == "classifier":
            continue
        p = info["proc"]
        if p.poll() is None:
            try:
                p.terminate()
            except Exception:
                pass
    for name, info in procs.items():
        if name == "classifier":
            continue
        p = info["proc"]
        try:
            p.wait(timeout=4)
        except Exception:
            try:
                p.kill()
            except Exception:
                pass
        info["final_returncode"] = p.poll()
        mlog(f"WORKER_TERMINATED {name} final_returncode={p.poll()}")
    cp = procs["classifier"]["proc"]
    c_deadline = time.time() + 35
    while time.time() < c_deadline and cp.poll() is None:
        # Stop classifier only once nothing pending or grace nearly over.
        if time.time() > stop + 32:
            break
        time.sleep(0.3)
    if cp.poll() is None:
        mlog("CLASSIFIER_GRACE_EXPIRED terminating classifier")
        try:
            cp.terminate()
        except Exception:
            pass
        try:
            cp.wait(timeout=3)
        except Exception:
            try:
                cp.kill()
            except Exception:
                pass
    procs["classifier"]["final_returncode"] = cp.poll()
    mlog(f"CLASSIFIER_EXIT final_returncode={cp.poll()}")
    try:
        LOCKFILE.unlink()
    except FileNotFoundError:
        pass
    for fh in log_handles:
        try:
            fh.close()
        except Exception:
            pass
    # Finalize synchronously.
    try:
        cp2 = subprocess.run([sys.executable, "-u", str(EXP / "finalize.py")], cwd=str(ROOT),
                             env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
        mlog("FINALIZE stdout:\n" + cp2.stdout.strip()[-6000:])
        if cp2.stderr.strip():
            mlog("FINALIZE stderr:\n" + cp2.stderr.strip()[-3000:])
        mlog(f"FINALIZE returncode={cp2.returncode}")
    except Exception as e:
        mlog(f"FINALIZE_EXCEPTION {type(e).__name__}: {e}")
    mlog("MANAGER_DONE")
    logf.close()


if __name__ == "__main__":
    main()
