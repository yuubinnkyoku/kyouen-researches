#!/usr/bin/env python3
# fullperm_chunk.py <m> <sigma> <perm> [chunk] [wall_seconds]
# Runs census_stage2_q6.py fullperm for the given perm in outer-index chunks
# (default 100).  Each chunk's verdict line is appended to
# out/fullperm_m{m}_s{sigma}.jsonl with its i_range; completed i-ranges are
# skipped on resume.  rc!=0 of a chunk is an immediate FAIL; running out of
# wall time exits 2 with progress recorded.
# NOTE: census_stage2_q6.py is a flat script (no __main__ guard), so the
# arrangement profile is recomputed locally here (same nested-loop order as
# the Node/Python arrangements functions).
import sys, os, json, subprocess, time, math

m, sigma, perm = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
chunk = int(sys.argv[4]) if len(sys.argv) > 4 else 100
wall = float(sys.argv[5]) if len(sys.argv) > 5 else 240.0

def arrangements(sigma):
    out = []
    for a0 in range(6):
        for a1 in range(6):
            for a2 in range(6):
                for a3 in range(6):
                    if a0 + a1 + a2 + a3 == sigma:
                        out.append([a0, a1, a2, a3])
    return out

prof = arrangements(sigma)[perm]
# fix rows: two smallest by (size, row index), then sorted by row index;
# A0 = placements of fix[0] (the LOWER-INDEXED fixed row), as in the JS/Python engines
order = sorted(range(4), key=lambda r: (prof[r], r))
fix = sorted(order[:2])
n0 = math.comb(m, prof[fix[0]])

outfn = f"out/fullperm_m{m}_s{sigma}.jsonl"
done = []
if os.path.exists(outfn):
    for line in open(outfn):
        try:
            d = json.loads(line)
            if d.get("verdict") == "PASS" and d.get("perm") == perm and "i_range" in d:
                done.append(d["i_range"])
        except Exception:
            pass

def covered(i):
    return any(a <= i < b for a, b in done)

t0 = time.time()
i = 0
rc = 0
while i < n0:
    if covered(i):
        i += 1
        continue
    if time.time() - t0 > wall:
        print(json.dumps({"chunk": f"m{m}_s{sigma}_p{perm}", "status": "WALL", "next_i": i, "n0": n0}))
        rc = 2
        break
    j = min(i + chunk, n0)
    r = subprocess.run(
        [sys.executable, "census_stage2_q6.py", "fullperm", str(m), str(sigma), str(perm), str(i), str(j)],
        capture_output=True, text=True, timeout=270)
    out = r.stdout.strip().split("\n")[-1] if r.stdout.strip() else ""
    try:
        d = json.loads(out)
    except Exception:
        print(json.dumps({"chunk": f"m{m}_s{sigma}_p{perm}", "i": i, "verdict": "CRASH",
                          "rc": r.returncode, "stderr": r.stderr[-500:]}))
        rc = 1
        break
    d["perm"] = perm
    with open(outfn, "a") as f:
        f.write(json.dumps(d) + "\n")
    print(f"m{m}_s{sigma} p{perm} i[{i},{j}): {d['verdict']} py={d['py_solutions']} node={d['node_solutions']} ({time.time()-t0:.0f}s)", flush=True)
    if d["verdict"] != "PASS":
        rc = 1
        break
    i = j
if rc == 0 and i >= n0:
    print(json.dumps({"chunk": f"m{m}_s{sigma}_p{perm}", "status": "COMPLETE", "n0": n0}))
sys.exit(rc)
