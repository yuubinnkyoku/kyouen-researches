"""Driver: complete CDCL sweep over the 86 triple orbits for k = 53 in W(3,7).

Each orbit is one *subprocess* (solve_one.py) so a per-instance wall/conflict budget can
be enforced by the driver as well.  Results are appended to results.jsonl as they arrive.

usage: python run_sweep.py --job NAME --wall 120 --conf-cap 3000000 --workers 7
                            [--only "0 3 7"] [--mode exact|plain] [--cap-k 4] [--overlap -1]
"""
import argparse
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sat_common import load_reps, HERE  # noqa: E402

PY = sys.executable


def run_one(idx, extras, a):
    cmd = [PY, os.path.join(HERE, "solve_one.py"),
           "--tag", "o%02d" % idx,
           "--extras", " ".join(str(p) for p in extras),
           "--wall", str(a.wall), "--conf-cap", str(a.conf_cap),
           "--solver", a.solver, "--max-chunk", str(a.max_chunk)]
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
        p = subprocess.run(cmd, capture_output=True, timeout=a.wall + 90, text=True)
        line = [ln for ln in p.stdout.splitlines() if ln.strip().startswith("{")]
        if not line:
            return {"tag": "o%02d" % idx, "status": "ERROR", "stderr": p.stderr[-800:],
                    "seconds": round(time.time() - t0, 3)}
        rec = json.loads(line[-1])
    except subprocess.TimeoutExpired:
        rec = {"tag": "o%02d" % idx, "status": "KILLED", "extras": extras,
               "seconds": round(time.time() - t0, 3)}
    rec["orbit"] = idx
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--job", required=True)
    ap.add_argument("--wall", type=float, default=120.0)
    ap.add_argument("--conf-cap", type=int, default=3000000)
    ap.add_argument("--max-chunk", type=int, default=100000)
    ap.add_argument("--workers", type=int, default=7)
    ap.add_argument("--solver", default="cadical153")
    ap.add_argument("--mode", default="exact", choices=["exact", "plain"])
    ap.add_argument("--use-cap", type=int, default=1)
    ap.add_argument("--cap-k", type=int, default=4)
    ap.add_argument("--overlap", type=int, default=-1)
    ap.add_argument("--cover-card", type=int, default=1)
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
    print("job %s: %d orbits, %d already done, workers=%d wall=%s conf_cap=%s"
          % (a.job, len(idxs), len(idxs) - len(todo), a.workers, a.wall, a.conf_cap),
          flush=True)
    t0 = time.time()
    with open(out_path, "a") as fout, ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(run_one, i, reps[i], a): i for i in todo}
        n = 0
        from concurrent.futures import as_completed
        for fut in as_completed(futs):
            rec = fut.result()
            fout.write(json.dumps(rec) + "\n")
            fout.flush()
            n += 1
            print("[%6.1fs] %3d/%d %s %s size=%s secs=%s conf=%s"
                  % (time.time() - t0, n, len(todo), rec.get("tag"), rec.get("status"),
                     rec.get("size"), rec.get("seconds"), rec.get("conf_budget_used")),
                  flush=True)
    print("done %s in %.1fs -> %s" % (a.job, time.time() - t0, out_path), flush=True)


if __name__ == "__main__":
    main()
