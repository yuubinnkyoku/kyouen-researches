#!/usr/bin/env python3
"""Independent NumPy/raw-byte audit of one BFS raw orbit binary against C++ log/TSV."""
from __future__ import annotations
import json
import re
import sys
import time
from collections import Counter
from pathlib import Path
import numpy as np

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "out"


def main():
    orbit_dir = sys.argv[1] if len(sys.argv) > 1 else "out_p8"
    log_path = BASE / (sys.argv[2] if len(sys.argv) > 2 else "out/bfs_run_p8_big35_t4.log")
    raw = BASE / orbit_dir / "orbit_masks_56.bin"
    N = raw.stat().st_size // 56
    assert raw.stat().st_size == N * 56
    t0 = time.time()
    arr = np.memmap(raw, dtype="<u8", mode="r", shape=(N, 7))
    # Independent popcount and overlap-with-seed scan in chunks.
    pop_bad = 0
    hist = Counter()
    for a in range(0, N, 250_000):
        b = min(N, a + 250_000)
        pop = np.bitwise_count(arr[a:b]).sum(axis=1)
        pop_bad += int((pop != 100).sum())
        ov = np.bitwise_count(arr[a:b] & arr[0]).sum(axis=1)
        hist.update(map(int, ov))
    scan_s = time.time() - t0
    hist = {str(k): int(v) for k, v in sorted(hist.items())}
    # Parse C++ histogram and compare exactly.
    txt = log_path.read_text()
    m = re.search(r"Y0_OVERLAP_HIST((?: \d+:\d+)+)", txt)
    cpp_hist = {k: int(v) for k, v in (x.split(":") for x in m[1].split())}
    hist_match = hist == cpp_hist
    # Independent raw-byte membership scan against target-56 file.
    targets = np.fromfile(OUT / "targets_56.bin", dtype=np.uint8).reshape(-1, 56)
    td = {}
    for i, row in enumerate(targets):
        td.setdefault(row.tobytes(), []).append(i)
    found = set()
    t1 = time.time()
    for a in range(0, N, 100_000):
        b = min(N, a + 100_000)
        rawb = arr[a:b].tobytes()
        for off in range(0, len(rawb), 56):
            ids = td.get(rawb[off:off + 56])
            if ids is not None:
                found.update(ids)
    member_s = time.time() - t1
    cflags = [int(x.split("\t")[1]) for x in (BASE / orbit_dir / "targets_membership.tsv").read_text().splitlines()[1:]]
    rowwise = all(bool(cflags[i]) == (i in found) for i in range(len(cflags)))
    man = json.loads((OUT / "inputs_manifest.json").read_text())
    per_group = {}
    for g in man["groups"]:
        a = g["offset"]
        z = a + g["count"]
        per_group[g["name"]] = sum(1 for i in found if a <= i < z)
    res = dict(raw=str(raw.relative_to(BASE)), masks=int(N), popcount100_bad=int(pop_bad),
               overlap_with_seed_hist=hist, cpp_histogram_exact_match=bool(hist_match),
               membership_python_found=len(found), membership_cpp_found=sum(cflags),
               row_wise_flags_exact_match=bool(rowwise), per_group=per_group,
               scan_seconds=round(scan_s, 2), membership_seconds=round(member_s, 2))
    (BASE / orbit_dir / "independent_numpy_scan.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
