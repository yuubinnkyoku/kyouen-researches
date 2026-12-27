"""Launch and supervise the multi-family full286-block SAT portfolio."""
from __future__ import annotations
import argparse, json, os, subprocess, sys, time
from pathlib import Path

EXP = Path(__file__).resolve().parent
EVENTS = EXP / "events"; ALERTS = EXP / "alerts"; LOGS = EXP / "logs"; TMP = EXP / "tmp"

def now_iso():
    return __import__("datetime").datetime.now().astimezone().isoformat(timespec="milliseconds")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--duration", type=int, default=2340)
    ap.add_argument("--grace", type=int, default=20)
    args = ap.parse_args()
    for d in (EVENTS, ALERTS, LOGS, TMP):
        d.mkdir(parents=True, exist_ok=True)
    specs = [s for s in json.loads((EXP / "portfolio.json").read_text()) if s.get("enabled", True)]
    start_epoch = time.time()
    stop_epoch = start_epoch + args.duration
    (EXP / "run_meta.json").write_text(json.dumps({
        "start_epoch": start_epoch, "stop_epoch": stop_epoch, "duration_s": args.duration,
        "start_time": now_iso(), "planned_stop_time": __import__("datetime").datetime.fromtimestamp(stop_epoch).astimezone().isoformat(timespec="milliseconds"),
        "n_workers": len(specs),
    }, indent=1))
    mlog = open(LOGS / "manager.log", "a", encoding="utf-8", buffering=1, newline="\n")
    def log(msg):
        line = f"[{now_iso()} elapsed={time.time()-start_epoch:7.1f}s] {msg}"
        mlog.write(line + "\n"); print(line, flush=True)
    log(f"MANAGER_START duration={args.duration}s nworkers={len(specs)}")

    procs = {}
    handles = {}
    for spec in specs:
        wid = spec["id"]
        d = TMP / wid; d.mkdir(parents=True, exist_ok=True)
        env = dict(os.environ)
        env["TMP"] = str(d); env["TEMP"] = str(d); env["PYTHONUNBUFFERED"] = "1"
        out = open(LOGS / f"{wid}.stdout.log", "w", encoding="utf-8")
        err = open(LOGS / f"{wid}.stderr.log", "w", encoding="utf-8")
        p = subprocess.Popen([sys.executable, str(EXP / "worker.py"), "--id", wid],
                             stdout=out, stderr=err, stdin=subprocess.DEVNULL, env=env, cwd=str(EXP))
        procs[wid] = p; handles[wid] = (out, err)
        log(f"LAUNCHED {wid} pid={p.pid} solver={spec['solver']} proof={spec.get('with_proof', False)} phases={spec.get('phases')} chunk={spec.get('chunk_budget', 0)}")
        time.sleep(0.15)

    last_report = 0.0
    alert_stop = None
    forced = False
    while True:
        now = time.time()
        alive = [w for w, p in procs.items() if p.poll() is None]
        # Early stop on evidence.
        if alert_stop is None:
            if (EXP / "STOP_NOW.txt").exists():
                alert_stop = now; reason = (EXP / "STOP_NOW.txt").read_text().strip()
                log(f"ALERT_TRIGGERED {reason}; allowing 5s grace before terminating remaining workers")
            else:
                hits = sorted([p.name for p in ALERTS.glob("*.json")])
                if hits:
                    alert_stop = now; log(f"ALERT_FILES_TRIGGERED {hits}; allowing 5s grace")
        if alert_stop is not None and not forced and now >= alert_stop + 5:
            for w in alive:
                try: procs[w].terminate()
                except Exception: pass
            forced = True
        if (alert_stop is None and now >= stop_epoch + args.grace) or (forced and now >= alert_stop + 15) or (forced and not alive):
            for w in alive:
                try: procs[w].terminate()
                except Exception: pass
            break
        if not alive:
            break
        if now - last_report >= 60:
            last_report = now
            parts = []
            for w in procs:
                evp = EVENTS / f"{w}.jsonl"
                lastkind = "LAUNCHING"; conflicts = None; chunks = 0
                if evp.exists():
                    try:
                        for ln in evp.read_text(encoding="utf-8").splitlines():
                            if not ln.strip(): continue
                            r = json.loads(ln); lastkind = r.get("kind", "?")
                            if lastkind == "CHECKPOINT_UNKNOWN":
                                chunks = r.get("chunk_idx", chunks); conflicts = r.get("conflicts_total", conflicts)
                    except Exception:
                        pass
                parts.append(f"{w}:{'alive' if procs[w].poll() is None else 'exit'+str(procs[w].poll())}:{lastkind}" + (f":conf={conflicts}" if conflicts is not None else ""))
            log("PROGRESS " + " | ".join(parts))
        time.sleep(2.0)

    # Ensure all terminated and collect returncodes.
    deadline = time.time() + 20
    for w, p in procs.items():
        while p.poll() is None and time.time() < deadline:
            try: p.terminate()
            except Exception: pass
            time.sleep(0.2)
        if p.poll() is None:
            try: p.kill()
            except Exception: pass
    for w, (out, err) in handles.items():
        try: out.close()
        except Exception: pass
        try: err.close()
        except Exception: pass
    raw = {w: p.poll() for w, p in procs.items()}
    summary = {"start_epoch": start_epoch, "stop_epoch": stop_epoch, "end_epoch": time.time(),
               "duration_planned_s": args.duration, "wall_s": round(time.time() - start_epoch, 3),
               "returncodes": raw, "alerts": sorted(p.name for p in ALERTS.glob("*.json")),
               "stop_now": (EXP / "STOP_NOW.txt").read_text().strip() if (EXP / "STOP_NOW.txt").exists() else None,
               "forced_alert_stop": forced}
    (EXP / "manager_summary_raw.json").write_text(json.dumps(summary, indent=1))
    log(f"MANAGER_EXIT wall_s={summary['wall_s']} returncodes={raw} alerts={summary['alerts']}")
    mlog.close()

if __name__ == "__main__":
    main()
