#!/usr/bin/env python3
# build-verification.py : assemble completion-verification.json from verify-complete.sh outputs
import json, hashlib, os
os.chdir('/home/user/work/1920z')
def load(p):
    return json.load(open(p))
def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()
prog = load('progress-complete.json')          # progress65 on complete record
merge = load('merge-stats.json')               # merge-dedup.js output
inc2 = load('inc2-stats.json')                 # extract-inc2.js output
xv = load('xcheck-verify.json')                # slice_partition.js verify (16/16)
pysum = load('py-sum.json')                    # independent python sum
sample = load('xcheck-sample.json')            # sample slices
sha_all = dict(l.split()[::-1] for l in open('sha256-all.txt').read().strip().split('\n'))  # file -> sha256
file_sha = sha_all
rerun_summary = load('xcheck-rerun.summary.json') if os.path.exists('xcheck-rerun.summary.json') else None

E = "1343013188128"
expected = {  # 1st-grind proof values (sandbox clock, pre-reset), re-grind must reproduce
    "leaves": "25376138524", "closed": "305646564", "closedMultSum": "1222586186",
    "cyclic": "0", "nodes": "93788540983"}
match = {k: prog.get(k) == v for k, v in expected.items()}
out = {
 "mode": "whale-96599-completion-verification",
 "rep": 96599, "k": 3, "h": 4, "e": E,
 "claim": "maxCircle-rep-96599 grind COMPLETE: doneC==e, pendC==0, cyclic 0 (first whale-band orbit of 46 closed)",
 "progress65": prog,
 "proofValuesFirstGrindMatch": match,
 "allProofFieldsMatchFirstGrind": all(match.values()),
 "merge": merge,
 "increment2": inc2,
 "independentPythonSum": pysum,
 "pythonSumMatchesProgress65": all(str(pysum[k]) == prog[k] for k in ["leaves", "closed", "closedMultSum", "cyclic", "nodes"]),
 "crossCheck": {
   "method": "16 done slices (4 from the 1430z seed + 12 fresh, deterministic evenly-spaced pick) re-executed from scratch (canon65par.js canon-slice65 --thresh 1e9 --budget-ms 270000 --only xcheck-only.txt), then slice_partition.js verify per-record byte comparison vs the complete record",
   "rerunEngineSummary": rerun_summary,
   "verify": xv},
 "gate": {
   "rep": 273223, "claim": "canon-slice65 --thresh 1e8 byte-identical to published gate record",
   "sha256": "8f2ca366fbbcd95e723207c529953cdaa928892df556c2b5f7ec3183960ef42b",
   "note": "reproduced twice (pre- and post-reset, this session)"},
 "resetRecovery": {
   "resetsThisDay": 8,
   "resetTiming": "~20:19Z sandbox clock, between 1st-grind completion (20:14Z) and publication; complete record lost pre-publication",
   "persistentLoss": 0,
   "reconstruction": "published 1430z seed (957,251B, no trailing LF, +LF applied) + progress-push-2 increment (741,125B, 1405 dones) + phase A (deterministic, seconds) reproduced the 51.46% checkpoint with all digits matching the pushed snapshot: doneC=691,186,233,523, pendC=651,826,954,605, invariant OK",
   "regrind": "remaining 48.53% (1,472 work leaves, partition 736/736) re-ground with 2 workers; slice execution is a pure function of the slice prefix, so the re-grind reproduces the same proof values (verified field-by-field in proofValuesFirstGrindMatch)"},
 "rebuildProcedure": [
   "1. fetch research/experiments/circle-65-canon-slice-whale-1430z-20261217/output/whale-96599.jsonl (seed; append trailing LF: it is published without one)",
   "2. fetch output/whale-96599-increment.jsonl (this kit, progress push 2: 1405 dones) and output/whale-96599-increment2.jsonl (this kit: remaining dones)",
   "3. cat seed+LF increment increment2 > record.jsonl (done-set union is idempotent; 3,673 unique done slices)",
   "4. node canon65par.js canon-slice65 --plan plan65.jsonl --rep 96599 --out record.jsonl --thresh 1000000000 --budget-ms 30000 --only <empty file>  (phase A, pure DP, seconds) to regenerate the 3,872-split tree",
   "5. node progress65.js record.jsonl 1343013188128  -> must print doneC==e, pendC==0, cyclic 0, and the proof values above",
   "6. optional byte cross-check of any done slice: re-execute with --only <slice> and compare records"],
 "supersedes": "research/experiments/circle-65-canon-slice-whale-1500z-20261217/output/whale-96599.jsonl (64KB truncated prefix, unverifiable 1500z completion claim of the same orbit); the 1500z file remains a byte-prefix of this completion's record content for the covered range",
 "files": {f: {"sha256": sha(f), "bytes": os.path.getsize(f)} for f in
   ["whale-96599-complete.jsonl", "whale-96599-increment.jsonl", "whale-96599-increment2.jsonl",
    "xcheck-rerun.jsonl", "xcheck-sample.json"] if os.path.exists(f)},
 "disclosure": "11x11 empty board remains UNKNOWN; maxCircle(65)<=64 open; these are single-orbit grind totals, not game outcomes; verdicts not consumed",
}
open('completion-verification.json', 'w').write(json.dumps(out, indent=1) + '\n')
print(json.dumps({"allProofFieldsMatchFirstGrind": out["allProofFieldsMatchFirstGrind"], "pythonSumMatches": out["pythonSumMatchesProgress65"], "verify": xv}, indent=1))
