"""Tiny parallel job runner (no pipes; child output -> files).

Usage: python runner.py jobs.json
jobs.json: {"jobs":[{"name":..., "args":[...], "env":{...}}, ...]}
"""
import json
import os
import subprocess
import sys
import time

cfg = json.load(open(sys.argv[1]))
jobs = cfg["jobs"]
procs = []
t0 = time.time()
for job in jobs:
    env = os.environ.copy()
    for k, v in job.get("env", {}).items():
        env[str(k)] = str(v)
    out = open(job["name"] + ".stdout.txt", "wb")
    err = open(job["name"] + ".stderr.txt", "wb")
    p = subprocess.Popen(job["args"], env=env, stdout=out, stderr=err,
                         cwd=os.getcwd(), creationflags=0)
    procs.append((job["name"], p, out, err))
rc_bad = 0
for name, p, out, err in procs:
    rc = p.wait()
    out.close()
    err.close()
    if rc != 0:
        rc_bad += 1
        print(f"FAIL rc={rc}: {name}")
print(f"all done in {time.time()-t0:.1f}s, failures={rc_bad}")
