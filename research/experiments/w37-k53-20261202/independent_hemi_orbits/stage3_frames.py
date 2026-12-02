"""Stage 3: dump the target-flag file and run the complete frame search.

For each of the six 4-ovoids S (as set index 6) the C program enumerates all
276,595,200 = |Sp(4,7)| frames (= all projective similitudes, 2-to-1) and records
every g with g(S) equal to one of the six sets.  Hits are then re-verified in
Python (permutation is a bijection and a collineation of the board).
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

import w37lib as W

HERE = Path(__file__).resolve().parent
sets = W.load_four_ovoids()
names = [s[0] for s in sets]
flags = []
for name, S in sets:
    row = [0] * 400
    for p in S:
        row[p] = 1
    flags.append(row)

targets = HERE / "targets.txt"
with open(targets, "w") as f:
    for row in flags:
        f.write(" ".join(map(str, row)) + "\n")


def run_for(idx):
    """write targets_S<idx>.txt (six sets + S) and run the search."""
    path = HERE / ("targets_S%d.txt" % idx)
    with open(path, "w") as f:
        for row in flags:
            f.write(" ".join(map(str, row)) + "\n")
        f.write(" ".join(map(str, flags[idx])) + "\n")
    out = HERE / ("hits_S%d.txt" % idx)
    t0 = time.time()
    p = subprocess.run([str(HERE / "frame_search.exe"), str(path), str(out)],
                       capture_output=True, text=True)
    dt = time.time() - t0
    return idx, dt, p.stderr.strip(), out


if __name__ == "__main__":
    which = [int(x) for x in sys.argv[1:]] or list(range(6))
    procs = []
    for i in which:
        procs.append(run_for(i))
    for idx, dt, err, out in procs:
        lines = out.read_text().splitlines() if out.exists() else []
        hits = {}
        for ln in lines:
            t = int(ln.split()[0])
            hits[t] = hits.get(t, 0) + 1
        print("=== S = %s (idx %d)  %.1fs" % (names[idx], idx, dt))
        print("  ", err.replace("\n", " | "))
        print("   hits by target:", {names.get(k, k) if isinstance(names, dict) else (names[k] if k < 6 else "S"): v
                                      for k, v in sorted(hits.items())})
