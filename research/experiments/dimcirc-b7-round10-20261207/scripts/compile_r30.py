#!/usr/bin/env python3
# compile_r30.py — aggregate round30 SA hunt results from out/*.log into
# sa_negative_round30.json. Reads the LAST 'found' JSON line per log (logs are
# the source of truth; .done markers can catch node-exit warnings). Moot-skipped
# runs (MOOT_SKIPPED in .done, no log line) are recorded as skipped, not run.
# Usage: python3 compile_r30.py > ../sa_negative_round30.json
import json, glob, os, re, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/../out")
runs = []
for path in sorted(glob.glob("*.log")):
    tag = path[:-4]
    # round30-relevant logs only: calibration + b=7 m=14..17 hunt + laneC
    if not re.match(r"^(calib_16_35|c17_36_|w17_36_|c14_32_|w14_33_|e17_36_|e14_33_|w15_34_|w14_32_)", tag):
        continue
    found = None; best = None; iters = None
    for line in open(path, errors="replace"):
        line = line.strip()
        if line.startswith('{"found":'):
            try:
                d = json.loads(line)
                found = d.get("found"); iters = d.get("iters")
            except Exception:
                pass
        m = re.search(r"best=(\d+)", line)
        if m:
            best = int(m.group(1))
        m2 = re.search(r"it=(\d+) ", line)
        if m2:
            iters = max(iters or 0, 0) or None
    if found is None and best is None:
        continue  # incomplete/empty log
    runs.append({"tag": tag, "log": path, "found": bool(found),
                 "best": best, "iters": iters,
                 "status": "witness" if found else "negative"})

skipped = []
for done in sorted(glob.glob("*.done")):
    tag = done[:-5]
    txt = open(done, errors="replace").read()
    if "MOOT_SKIPPED" in txt:
        skipped.append({"tag": tag, "reason": txt.strip()})

out = {
  "round": "round30 (2026-12-08): r27 handover takeover — b=7 m=14..17 budget/intermediate SA hunt",
  "method": "anneal_2bm_any2.js (0..3 row patterns, full feasible-pattern init), catalog cat_2_7_{14..17}.json (regenerated, quad counts match r27 published values)",
  "note": "SA negativity is heuristic, not a proof. Witness+cap agreement is the only rigorous decision route. Logs are the source of truth (found line). MOOT_SKIPPED runs were skipped via .done markers after the cell was decided/mooted.",
  "runs": runs, "moot_skipped": skipped,
  "summary": {
    "n_runs": len(runs),
    "n_witness": sum(1 for r in runs if r["found"]),
    "n_negative": sum(1 for r in runs if not r["found"]),
    "n_moot_skipped": len(skipped)
  }
}
json.dump(out, sys.stdout, indent=1)