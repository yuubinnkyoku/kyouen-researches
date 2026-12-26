"""Short bounded calibration of every config: 2000-conflict budget, 30 s timeout."""
import json, subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
cfgs = json.loads((HERE / "configs.json").read_text())["jobs"]
calib = HERE / "calib"
calib.mkdir(exist_ok=True)
procs = {}
for c in cfgs:
    out = calib / f"{c['id']}.json"
    if out.exists():
        out.unlink()
    args = [sys.executable, str(HERE / "solve_one.py"), "--id", c["id"], "--budget", "2000", "--out", str(out)]
    procs[c["id"]] = (subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True), out, time.time())
pending = set(procs)
while pending:
    for jid in list(pending):
        p, out, t = procs[jid]
        rc = p.poll()
        if rc is None and time.time() - t > 30:
            p.kill(); p.wait()
        elif rc is not None:
            pending.discard(jid)
            if out.exists():
                r = json.loads(out.read_text())
                st = r.get("status"); ss = r.get("solve_wall_s"); cf = r.get("stats", {}).get("conflicts")
                print(f"{jid:36s} {st:18s} wall={ss} conf={cf} rc={rc}", flush=True)
            else:
                print(f"{jid:36s} NO_RESULT rc={rc} err={p.stderr.read()[-200:]}", flush=True)
    time.sleep(0.1)
