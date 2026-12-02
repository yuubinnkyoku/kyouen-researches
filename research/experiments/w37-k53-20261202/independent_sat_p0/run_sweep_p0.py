"""Driver (COPY of ../../independent_sat/run_sweep.py) for the p0 symmetry-break sweep.

One subprocess per orbit (solve_one_p0.py); results appended to results_<job>.jsonl.

usage: python run_sweep_p0.py --job NAME --wall 45 --conf-cap 1000000 --workers 10
                              [--force-points "0"] [--only "0 3 7"] [--mode exact|plain]
                              [--cap-k 4]

`--force-points ""` reproduces the original (unbroken) encoding, which makes an A/B
comparison possible with the identical driver and accounting.
"""
import argparse
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sat_common_p0 import load_reps, Geom, HERE  # noqa: E402

PY = sys.executable
GEOM = None


def resolve_force(extras, mode):
    """Points to force true.  Returns list of point ids."""
    global GEOM
    if mode == "none":
        return []
    if mode == "point0":
        return [0]
    if GEOM is None:
        GEOM = Geom()
    g = GEOM
    if mode == "class0rep":
        # canonical representative of spread class 0: smallest non-extra point of it
        cand = [p for p in g.class_points[0] if p not in extras]
        out = [min(cand)]
        if 0 not in extras:
            out.insert(0, 0)
        return out
    if mode == "class1rep":
        cand = [p for p in g.class_points[1] if p not in extras]
        out = [min(cand)]
        if 0 not in extras:
            out.insert(0, 0)
        return out
    raise SystemExit("bad --force-mode %r" % mode)


def run_one(idx, extras, a):
    cmd = [PY, os.path.join(HERE, "solve_one_p0.py"),
           "--tag", "%s%02d" % (a.prefix, idx),
           "--extras", " ".join(str(p) for p in extras),
           "--wall", str(a.wall), "--conf-cap", str(a.conf_cap),
           "--solver", a.solver, "--max-chunk", str(a.max_chunk)]
    F = resolve_force(extras, a.force_mode)
    if F:
        cmd += ["--force-points", " ".join(str(p) for p in F)]
    if a.mode == "exact":
        cmd.append("--exact")
    if a.cover_card:
        cmd.append("--cover-card")
    if a.use_cap:
        cmd += ["--cap", "--cap-k", str(a.cap_k)]
    if a.overlap >= 0:
        cmd += ["--overlap", str(a.overlap)]
    t0 = time.time()
    try:
        p = subprocess.run(cmd, capture_output=True, timeout=a.wall + 120, text=True)
        line = [ln for ln in p.stdout.splitlines() if ln.strip().startswith("{")]
        if not line:
            return {"tag": "%s%02d" % (a.prefix, idx), "status": "ERROR",
                    "stderr": p.stderr[-800:], "seconds": round(time.time() - t0, 3)}
        rec = json.loads(line[-1])
    except subprocess.TimeoutExpired:
        rec = {"tag": "%s%02d" % (a.prefix, idx), "status": "KILLED", "extras": extras,
               "seconds": round(time.time() - t0, 3)}
    rec["orbit"] = idx
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--job", required=True)
    ap.add_argument("--prefix", default="o")
    ap.add_argument("--wall", type=float, default=45.0)
    ap.add_argument("--conf-cap", type=int, default=1000000)
    ap.add_argument("--max-chunk", type=int, default=100000)
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--solver", default="cadical153")
    ap.add_argument("--mode", default="exact", choices=["exact", "plain"])
    ap.add_argument("--use-cap", type=int, default=1)
    ap.add_argument("--cap-k", type=int, default=4)
    ap.add_argument("--overlap", type=int, default=-1)
    ap.add_argument("--cover-card", type=int, default=1)
    ap.add_argument("--force-points", default="")
    ap.add_argument("--force-mode", default="none",
                    choices=["none", "point0", "class0rep", "class1rep"])
    ap.add_argument("--only", default="")
    a = ap.parse_args()

    reps = load_reps()
    idxs = ([int(t) for t in a.only.split()] if a.only.strip()
            else list(range(len(reps))))
    out_path = os.path.join(HERE, "results_%s.jsonl" % a.job)
    done = set()
    if os.path.exists(out_path):
        with open(out_path) as f:
            for ln in f:
                try:
                    done.add(json.loads(ln)["orbit"])
                except Exception:
                    pass
    todo = [i for i in idxs if i not in done]
    print("job %s: %d orbits (%d todo), workers=%d wall=%s conf_cap=%s force_mode=%r"
          % (a.job, len(idxs), len(todo), a.workers, a.wall, a.conf_cap,
             a.force_mode), flush=True)
    t0 = time.time()
    n = 0
    with open(out_path, "a") as fout, ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(run_one, i, reps[i], a): i for i in todo}
        for fut in as_completed(futs):
            rec = fut.result()
            fout.write(json.dumps(rec) + "\n")
            fout.flush()
            n += 1
            print("[%6.1fs] %3d/%d o%02d %-7s size=%s secs=%s conf=%s"
                  % (time.time() - t0, n, len(todo), rec.get("orbit", -1),
                     rec.get("status"), rec.get("size"), rec.get("seconds"),
                     rec.get("conf_budget_used")), flush=True)
    print("done %s in %.1fs -> %s" % (a.job, time.time() - t0, out_path), flush=True)


if __name__ == "__main__":
    main()
