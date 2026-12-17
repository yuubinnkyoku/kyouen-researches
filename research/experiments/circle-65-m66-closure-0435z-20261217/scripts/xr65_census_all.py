#!/usr/bin/env python3
"""X1 census over all 1009 assignments (resumable via xr65-census-all.log)."""
import os, sys, time
import xr65_verify as X
recs, cens = X.load_records()
LOG = "xr65-census-all.log"
done = set()
if os.path.exists(LOG):
    for line in open(LOG):
        if line.strip():
            done.add(int(line.split()[0].split("=")[1]))
out = open(LOG, "a")
ok = bad = 0
t0 = time.time()
for i in range(1009):
    if i in done: continue
    k, ex = X.CASES[i]
    t = X.xr2_count_indep(ex, k)
    m = t == cens[i]
    out.write(f"idx={i} e={t} match={'PASS' if m else 'FAIL'}\n")
    out.flush()
    if m: ok += 1
    else:
        bad += 1
        print("MISMATCH", i, t, cens[i])
out.close()
print(f"X1 census: {ok} PASS / {bad} FAIL this run ({time.time()-t0:.1f}s); log={LOG}")
