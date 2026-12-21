"""Parallel driver for search.exe: splits a seed range into chunks, runs one
process per chunk, captures logs, and writes a JSON record per seed.

usage: python runner.py <m> <seed0> <nseeds> <max_steps> <weighted> <chunks> <tag>
"""
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(HERE, "search.exe")
SOL = os.path.join(HERE, "sols")
LOG = os.path.join(HERE, "logs")
os.makedirs(SOL, exist_ok=True)
os.makedirs(LOG, exist_ok=True)

LINE_RE = re.compile(
    r"m=(\d+) seed=(\d+) steps=(\d+) bestF=(-?\d+) bestF_recomputed=(-?\d+) time=([\d.]+)"
)


def run_chunk(args):
    m, lo, cnt, steps, weighted = args
    cmd = [EXE, str(m), str(lo), str(cnt), str(steps), str(weighted), SOL]
    t0 = time.time()
    p = subprocess.run(cmd, capture_output=True, text=True)
    dt = time.time() - t0
    return lo, cnt, p.stdout, p.stderr, dt, p.returncode


def main():
    m = int(sys.argv[1])
    seed0 = int(sys.argv[2])
    nseeds = int(sys.argv[3])
    max_steps = int(sys.argv[4])
    weighted = int(sys.argv[5])
    chunks = int(sys.argv[6])
    tag = sys.argv[7]

    sizes = [nseeds // chunks + (1 if i < nseeds % chunks else 0) for i in range(chunks)]
    jobs, lo = [], seed0
    for c in sizes:
        if c:
            jobs.append((m, lo, c, max_steps, weighted))
            lo += c

    t0 = time.time()
    with ThreadPoolExecutor(max_workers=len(jobs)) as ex:
        results = list(ex.map(run_chunk, jobs))
    wall = time.time() - t0

    records, logtext = [], []
    for lo, cnt, out, err, dt, rc in results:
        logtext.append(f"### chunk seed {lo}..{lo+cnt-1} rc={rc} wall={dt:.2f}s")
        logtext.append(out.rstrip())
        if err.strip():
            logtext.append("STDERR: " + err.strip())
    with open(os.path.join(LOG, f"{tag}.log"), "w") as f:
        f.write("\n".join(logtext) + "\n")

    for lo, cnt, out, err, dt, rc in results:
        for ln in out.splitlines():
            mt = LINE_RE.search(ln)
            if mt:
                records.append({
                    "m": int(mt.group(1)),
                    "seed": int(mt.group(2)),
                    "steps": int(mt.group(3)),
                    "bestF": int(mt.group(4)),
                    "bestF_recomputed": int(mt.group(5)),
                    "seconds": float(mt.group(6)),
                    "chunk_wall": round(dt, 3),
                })
    records.sort(key=lambda r: r["seed"])
    solved = [r for r in records if r["bestF"] == 0]
    summary = {
        "m": m,
        "seed0": seed0,
        "nseeds": nseeds,
        "max_steps": max_steps,
        "weighted": weighted,
        "chunks": chunks,
        "wall_seconds": round(wall, 3),
        "seeds_solved": len(solved),
        "seeds_tried": len(records),
        "solved_seeds": [r["seed"] for r in solved],
        "steps_to_solve": {str(r["seed"]): r["steps"] for r in solved},
        "best_penalty_overall": min(r["bestF"] for r in records) if records else None,
        "best_penalty_unsolved": min([r["bestF"] for r in records if r["bestF"] > 0], default=None),
        "records": records,
    }
    with open(os.path.join(HERE, f"runs_{tag}.json"), "w") as f:
        json.dump(summary, f, indent=1)
    print(json.dumps({k: v for k, v in summary.items() if k != "records"}, indent=2))


if __name__ == "__main__":
    main()
