#!/usr/bin/env python3
"""Independent NumPy scan of a BFS raw 56-byte-mask file against actual tracked Y0."""
from __future__ import annotations
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
ROOT = BASE.parents[1]
RUNOUT = BASE / "run" / "out"

PC8 = np.array([bin(i).count("1") for i in range(256)], dtype=np.uint8)


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main():
    raw = Path(sys.argv[1])
    outp = Path(sys.argv[2])
    y0words = np.fromfile(RUNOUT / "start_y0.u64", dtype="<u8")
    assert y0words.shape == (7,)
    y0bytes = y0words.view(np.uint8)  # 56 bytes little-endian
    assert y0bytes.shape == (56,)
    t0 = time.time()
    size = raw.stat().st_size
    assert size % 56 == 0
    N = size // 56
    mm = np.memmap(raw, dtype=np.uint8, mode="r", shape=(N, 56))
    hist = np.zeros(101, dtype=np.int64)
    bad_pop = 0
    chunks = 0
    step = 1_000_000
    for st in range(0, N, step):
        a = mm[st:st + step]
        if not a.flags.c_contiguous:
            a = np.ascontiguousarray(a)
        pc = PC8[a].sum(axis=1, dtype=np.uint16)
        bad_pop += int(np.count_nonzero(pc != 100))
        # overlap using raw bytes
        ov = PC8[a & y0bytes[None, :]].sum(axis=1, dtype=np.uint16)
        hist += np.bincount(ov, minlength=101).astype(np.int64)
        chunks += 1
    del mm
    h = {str(k): int(v) for k, v in enumerate(hist) if v}
    res = {
        "raw": str(raw),
        "sha256": sha_file(raw),
        "masks": N,
        "bytes": size,
        "chunks": chunks,
        "popcount_not_100": bad_pop,
        "actual_y0_overlap_hist": h,
        "min": int(np.nonzero(hist)[0][0]),
        "max": int(np.nonzero(hist)[0][-1]),
        "count_overlap_0": int(hist[0]),
        "count_overlap_1": int(hist[1]),
        "total": int(hist.sum()),
        "seconds": round(time.time() - t0, 3),
    }
    outp.write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: res[k] for k in ["raw", "masks", "popcount_not_100", "min", "max",
                                         "count_overlap_0", "count_overlap_1", "total", "seconds"]}))
    print("HIST", h)


if __name__ == "__main__":
    main()
