#!/usr/bin/env python3
# fullperm_driver.py <m> <sigma> [perm_from] [perm_to] [wall_seconds]
# Runs census_stage2_q6.py fullperm per perm as subprocesses, appends each
# result JSON line to out/fullperm_m{m}_s{sigma}.jsonl.  Resume-safe: perms
# already recorded with verdict PASS are skipped.  Wall-time guard: stops
# before starting a perm that would likely exceed the budget; exit 2 if
# unfinished perms remain.
import sys, os, json, subprocess, time

m, sigma = int(sys.argv[1]), int(sys.argv[2])
perm_from = int(sys.argv[3]) if len(sys.argv) > 3 else 0
wall = float(sys.argv[5]) if len(sys.argv) > 5 else 250.0

# perm count from the Node census perm lines
nperm = 0
for line in open(f"out/census_m{m}_s{sigma}.json"):
    if line.startswith('{"perm"'):
        nperm = max(nperm, json.loads(line)["perm"] + 1)
perm_to = int(sys.argv[4]) if len(sys.argv) > 4 else nperm

outfn = f"out/fullperm_m{m}_s{sigma}.jsonl"
done = set()
if os.path.exists(outfn):
    for line in open(outfn):
        try:
            d = json.loads(line)
            if d.get("verdict") == "PASS":
                done.add(d["perm"])
        except Exception:
            pass

t0 = time.time()
rc = 0
for perm in range(perm_from, perm_to):
    if perm in done:
        continue
    if time.time() - t0 > wall:
        print(json.dumps({"driver": f"m{m}_s{sigma}", "status": "WALL", "next_perm": perm}))
        rc = 2
        break
    r = subprocess.run(
        [sys.executable, "census_stage2_q6.py", "fullperm", str(m), str(sigma), str(perm)],
        capture_output=True, text=True, timeout=max(60.0, wall - (time.time() - t0) + 30))
    out = r.stdout.strip().split("\n")[-1] if r.stdout.strip() else ""
    try:
        d = json.loads(out)
    except Exception:
        print(json.dumps({"driver": f"m{m}_s{sigma}", "perm": perm, "verdict": "CRASH",
                          "rc": r.returncode, "stderr": r.stderr[-500:]}))
        rc = 1
        break
    d["perm"] = perm
    with open(outfn, "a") as f:
        f.write(json.dumps(d) + "\n")
    print(f"m{m}_s{sigma} perm {perm}: {d['verdict']} py={d['py_solutions']} node={d['node_solutions']}", flush=True)
    if d["verdict"] != "PASS":
        rc = 1
        break
sys.exit(rc)
