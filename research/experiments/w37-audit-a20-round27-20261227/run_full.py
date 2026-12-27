#!/usr/bin/env python3
"""Round26: launch the UNMODIFIED independently-compiled tracked enumerator over all
16,807 a-tuples of a target, partitioned into contiguous explicit index ranges.

The tracked source has no range syntax: it takes an explicit list of indices on the
command line.  Each worker is the exact same executable called with a contiguous
block of indices (about 1,050 args, well below the Windows command-line limit).
No source patch, no OpenMP, no shared output state: one stdout log per worker.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXE = HERE / "indep_unmodified.exe"
GEOM = HERE / "geom.txt"
N_TUPLES = 16807


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["a20", "a21", "a22", "a23", "a24"])
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--outdir", default=None)
    args = ap.parse_args()
    mode = args.mode
    nw = args.workers
    outdir = Path(args.outdir) if args.outdir else HERE / f"runs_{mode}"
    outdir.mkdir(parents=True, exist_ok=True)

    assert EXE.exists() and GEOM.exists()
    exe_sha = sha256(EXE)
    geom_sha = sha256(GEOM)

    # Balanced contiguous partition of [0, N_TUPLES).
    base, rem = divmod(N_TUPLES, nw)
    ranges = []
    lo = 0
    for w in range(nw):
        hi = lo + base + (1 if w < rem else 0)
        ranges.append((lo, hi))
        lo = hi
    assert lo == N_TUPLES and ranges[0][0] == 0 and ranges[-1][1] == N_TUPLES
    total_args = sum(hi - lo for lo, hi in ranges)
    assert total_args == N_TUPLES
    max_args = max(hi - lo for lo, hi in ranges)
    assert max_args < 1600, "keep command lines far below the 32k Windows limit"

    procs = []
    t_global0 = time.perf_counter()
    utc_start = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    for w, (lo, hi) in enumerate(ranges):
        idxs = [str(i) for i in range(lo, hi)]
        out_path = outdir / f"worker_{w:02d}.tsv"
        err_path = outdir / f"worker_{w:02d}.err.log"
        out_f = open(out_path, "wb")
        err_f = open(err_path, "wb")
        # cwd is the scratch dir; paths passed explicitly so no cwd dependency.
        cmd = [str(EXE), str(GEOM), mode] + idxs
        t0 = time.perf_counter()
        p = subprocess.Popen(cmd, stdout=out_f, stderr=err_f, cwd=str(HERE))
        procs.append(dict(worker=w, lo=lo, hi=hi, idx_count=hi - lo, pid=p.pid,
                          t0=t0, proc=p, out_f=out_f, err_f=err_f,
                          out_path=str(out_path), err_path=str(err_path)))
        print(f"launched worker {w:02d} pid={p.pid} range=[{lo},{hi}) count={hi-lo}", flush=True)

    # Wait for all workers; record completion order and per-worker wall time.
    remaining = set(range(nw))
    while remaining:
        for w in sorted(remaining):
            p = procs[w]["proc"]
            rc = p.poll()
            if rc is not None:
                procs[w]["t1"] = time.perf_counter()
                procs[w]["exit_code"] = rc
                procs[w]["wall_s"] = procs[w]["t1"] - procs[w]["t0"]
                procs[w]["out_bytes"] = os.path.getsize(procs[w]["out_path"])
                procs[w]["err_bytes"] = os.path.getsize(procs[w]["err_path"])
                procs[w]["out_f"].close()
                procs[w]["err_f"].close()
                remaining.discard(w)
                print(f"done worker {w:02d} rc={rc} wall={procs[w]['wall_s']:.3f}s out_bytes={procs[w]['out_bytes']}", flush=True)
        if remaining:
            time.sleep(0.25)
    wall_total = time.perf_counter() - t_global0
    utc_end = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

    meta = dict(mode=mode, n_tuples=N_TUPLES, workers=nw,
                exe=str(EXE), exe_sha256=exe_sha, geom=str(GEOM), geom_sha256=geom_sha,
                source_note="unmodified tracked indep_enumerator.cpp compiled into scratch; explicit index args per worker; no patch",
                utc_start=utc_start, utc_end=utc_end,
                wall_seconds=wall_total,
                worker_wall_seconds_sum=sum(p["wall_s"] for p in procs),
                max_worker_wall_seconds=max(p["wall_s"] for p in procs),
                min_worker_wall_seconds=min(p["wall_s"] for p in procs),
                all_exit_zero=all(p["exit_code"] == 0 for p in procs),
                all_err_empty=all(p["err_bytes"] == 0 for p in procs),
                workers_detail=[{k: v for k, v in p.items() if k not in ("proc", "out_f", "err_f", "t0", "t1")} for p in procs])
    meta_path = HERE / f"run_{mode}.json"
    meta_path.write_text(json.dumps(meta, indent=1) + "\n")
    print(f"mode={mode} workers={nw} wall_total={wall_total:.3f}s all_exit_zero={meta['all_exit_zero']} all_err_empty={meta['all_err_empty']}")
    print(f"metadata -> {meta_path}")
    return 0 if meta["all_exit_zero"] and meta["all_err_empty"] else 1


if __name__ == "__main__":
    sys.exit(main())
