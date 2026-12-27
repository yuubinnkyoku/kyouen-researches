"""Hard-timeout wrapper around orbit_all_sat.py for bounded probes."""
import subprocess, sys, time, os, json, argparse
OUT = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("--solver", default="cadical195")
ap.add_argument("--tag", required=True)
ap.add_argument("--phases", default="y0")
ap.add_argument("--seed", type=int, default=None)
ap.add_argument("--preblock-baseline", type=int, default=0)
ap.add_argument("--max-orbits", type=int, default=0)
ap.add_argument("--time", type=float, default=0)
ap.add_argument("--hard", type=float, default=30)
ap.add_argument("--config", default=None)
ap.add_argument("--outdir", default=None)
a = ap.parse_args()
cmd = [sys.executable, os.path.join(OUT, "orbit_all_sat.py"), "--solver", a.solver, "--tag", a.tag,
       "--phases", a.phases, "--preblock-baseline", str(a.preblock_baseline), "--max-orbits", str(a.max_orbits), "--time", str(a.time)]
if a.seed is not None: cmd += ["--seed", str(a.seed)]
if a.config: cmd += ["--config", a.config]
if a.outdir: cmd += ["--outdir", a.outdir]
t0 = time.time()
p = subprocess.Popen(cmd, cwd=OUT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
out = ""
try:
    out, _ = p.communicate(timeout=a.hard); rc = p.returncode; timedout = False
except subprocess.TimeoutExpired:
    p.kill()
    try: out, _ = p.communicate(timeout=10)
    except Exception: out = ""
    rc = None; timedout = True
wall = time.time() - t0
print(f"[{a.tag}] solver={a.solver} phases={a.phases} preblock={a.preblock_baseline} maxorb={a.max_orbits} hard={a.hard} wall={wall:.2f} rc={rc} timedout={timedout}")
lines = out.strip().splitlines()
for l in lines[-8:]:
    print(l[:500])
res = os.path.join(a.outdir or OUT, f"{a.tag}_result.json")
if os.path.exists(res):
    r = json.load(open(res))
    print("RESULT", {k: r.get(k) for k in ("status", "new_orbits", "preblocked_orbits", "raw_total", "elapsed_s", "orbit_size_hist", "rate_raw_models_per_s")})
