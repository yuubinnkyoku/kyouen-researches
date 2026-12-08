#!/usr/bin/env python3
# compile_r31.py — aggregate round30/31 SA hunt results from out/*.log into
# sa_negative_round31.json. Extends compile_r30.py with the round31 lanes:
#   laneEC/ED/EE tags e18_37_/g18_37_ ((2,7,18) T=37 — witness would DECIDE
#   K_circ(2,7,18)=37) and the gen-profile warm tags g14_33_ (laneDA/DB).
# Reads the LAST 'found' JSON line per log (logs are the source of truth;
# .done markers can catch node-exit warnings — since ~15:45Z node prints an
# UNDICI-EHPA experimental advisory as the final log line, so .done content
# alone is unreliable). Moot-skipped runs (MOOT_SKIPPED in .done, no log
# line) are recorded as skipped, not run.
# Usage: python3 compile_r31.py > ../sa_negative_round31.json
import json, glob, os, re, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/../out")
runs = []
for path in sorted(glob.glob("*.log")):
    tag = path[:-4]
    # round30+31-relevant logs: calibration + b=7 m=14..18 hunt + laneC/D/E
    if not re.match(r"^(calib_16_35|c17_36_|w17_36_|c14_32_|w14_33_|e17_36_|e14_33_|w15_34_|w14_32_|g14_33_|e18_37_|g18_37_)", tag):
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
    if found is None and best is None:
        continue  # incomplete/empty log
    runs.append({"tag": tag, "log": path, "found": bool(found),
                 "best": best, "iters": iters,
                 "status": "witness" if found else "negative"})

skipped = []
done_results = []
for done in sorted(glob.glob("*.done")):
    tag = done[:-5]
    txt = open(done, errors="replace").read().strip()
    if "MOOT_SKIPPED" in txt:
        skipped.append({"tag": tag, "reason": txt.strip()})
    elif txt.startswith('{"found":'):
        # log lost (env reset) but the result line survived in the .done marker
        if any(r["tag"] == tag for r in runs):
            continue  # log already covers this run
        try:
            d = json.loads(txt)
            done_results.append({"tag": tag, "log": None, "found": bool(d.get("found")),
                                  "best": d.get("best"), "iters": d.get("iters"),
                                  "status": "witness" if d.get("found") else "negative",
                                  "source": "done_marker (log lost in env reset)"})
        except Exception:
            pass
runs = runs + done_results

out = {
  "round": "round30+31 (2026-12-08): b=7 m=14..18 budget/intermediate SA hunt (r27 handover takeover + round31 lanes C/D/E incl. (2,7,18) T=37)",
  "method": "anneal_2bm_any2.js (0..3 row patterns, full feasible-pattern init or structured warm starts), catalog cat_2_7_{14..18}.json (m=14/17 calibration-matched, m=18 new 272,245 quads)",
  "note": "SA negativity is heuristic, not a proof. Witness+cap agreement is the only rigorous decision route. Logs are the source of truth (found line). MOOT_SKIPPED runs were skipped via .done markers after the cell was decided/mooted. e18_37_s12345 reached best=1 (single violation) without a witness at 4M iters — closest approach to a (2,7,18) T=37 witness so far.",
  "runs": runs, "moot_skipped": skipped,
  "summary": {
    "n_runs": len(runs),
    "n_witness": sum(1 for r in runs if r["found"]),
    "n_negative": sum(1 for r in runs if not r["found"]),
    "n_moot_skipped": len(skipped),
    "m18_runs": sum(1 for r in runs if r["tag"].startswith(("e18_37_", "g18_37_"))),
    "m18_best": min([r["best"] for r in runs if r["tag"].startswith(("e18_37_", "g18_37_")) and r["best"] is not None], default=None)
  }
}
json.dump(out, sys.stdout, indent=1)
