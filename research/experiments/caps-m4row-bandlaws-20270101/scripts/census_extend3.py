#!/usr/bin/env python3
"""Adaptive band-census extension: for each k, scan rows a=k+1.. with
v in {1,2,3} until the first v=1-clean row (w), then verify the next 3 rows
are v=1-clean (boundary hole check). Records w, depth2, depth3, row signs.
Incremental JSONL output; resumable; deterministic apart from 'secs' timing
(strip 'secs' for canonical artifacts)."""
import json, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) or ".")
from engine import diff

K_LO, K_HI = int(sys.argv[1]), int(sys.argv[2])
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "..", "output", "band_census_ext3.jsonl")
done = set()
if os.path.exists(OUT):
    with open(OUT) as f:
        for line in f:
            if line.strip():
                done.add(json.loads(line)["k"])

def sign(d): return -1 if d < 0 else (0 if d == 0 else 1)

with open(OUT, "a") as f:
    for k in range(K_LO, K_HI + 1):
        if k in done:
            continue
        t0 = time.time()
        w = 0; d2 = 0; d3 = 0; a = k + 1
        rows = {}
        while True:
            s = [sign(diff(k, 0, a, v)) for v in (1, 2, 3)]
            rows[a - k] = s
            if s[0] == -1:
                w += 1
                if s[1] == -1:
                    d2 += 1
                    if s[2] == -1:
                        d3 += 1
            else:
                break
            a += 1
        holes = []
        for extra in (1, 2, 3):
            if sign(diff(k, 0, k + w + 1 + extra, 1)) == -1:
                holes.append(w + 1 + extra)
        rec = {"k": k, "w": w, "depth2": d2, "depth3": d3, "holes": holes,
               "rows": {str(o): rows[o] for o in sorted(rows)},
               "secs": round(time.time() - t0, 3)}
        f.write(json.dumps(rec, sort_keys=True) + "\n")
        f.flush()
        print("k=%d w=%d d2=%d d3=%d holes=%s (%.1fs)"
              % (k, w, d2, d3, holes, rec["secs"]), flush=True)
