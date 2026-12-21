# 11426 cross-read instrument post-restart re-validation (0455z, 2026-12-10)

Post-restart re-validation of the class-11426 reclaim cross-read
instruments (protocol R1-R9 of the ADDENDUM kit
`research/experiments/n11-11426-reclaim-crossread-prereg-addendum-0255z-20261210`,
commit 1193dfdb), executed by the n11 long-term lane on the second host
after the 03:58Z sandbox restart wiped all non-knowledge staging.

## Why

The 11426 reclaim completion kit (expected from the parallel b735ab3f
session, launch ~02:45Z, projected publication 04:10-04:30Z) had NOT
landed on main as of 04:45Z (HEAD 55951bd3; the only 11426 reclaim kit
on main remains the ADDENDUM itself). The expected publication window
is past, matching the mortality pattern already seen twice (b3532c44
and predecessors). The cross-read is therefore deferred to a future
run, and this kit records the state that de-risks it: the instruments
are re-staged, re-pinned, and confirmed functional on the current host,
and the frozen lane state is confirmed unchanged.

## What was done

1. All 10 cross-read instrument files (2 scripts, 3 inputs, 5 pinned
   outputs) were re-staged from the ADDENDUM kit and verified against
   its published git blob SHA-1s: 10/10 MATCH
   (`verify/instrument-pins.txt`; script pins crosscheck_reclaim_prereg_
   11426.py = 447e2485..., verify_closeout_ranks35.sh = 7250826f...,
   both equal to the pre-restart pins).
2. `bash scripts/verify_closeout_ranks35.sh 11426` was executed twice
   against the frozen lane copy (discovered by its own glob at
   `knowledge/kyouen-research/_n11-187th-class11426-lane`), exit 0 both
   times, ~1m11s and ~1m10s wall, stderr empty both runs.

## Result

- run1 == run2 == ADDENDUM-pinned verifier-midlane-run1 == ADDENDUM-
  pinned verifier-midlane-run2, all four byte-identical (sha256
  8ac79588764ce7d78bbefc414adfbcbf66bba91123a5c6669d57bebf4cbee9f0,
  400 lines / 13,895 B each).
- Frozen lane state confirmed unchanged and mid-lane: SUMMARY
  CLOSEOUT11426V1_OK=270 BAD=0; PENDING=35 INFLIGHT=0 gate-done=24
  third-done=24; LANE11426_DONE line not found (S6, correct for the
  r7805-pp1 frozen state); r7783 escalation decisive at 30M with the
  15M rung 4/4 INDET as preregistered; backward-dup pair B
  (r7788 == r7721) node-exact.

## Epistemic status

- No new s11 or reclaim claims; this is instrument readiness evidence
  only. The 11x11 empty board remains **UNKNOWN**; no verdicts
  consumed; WIN/LOSS rulings stay with the chain owner.
- When the reclaim completion kit lands, the next run can execute
  R1-R9 directly: instruments on this host are pre-validated, and the
  midlane baseline is re-confirmed byte-exact.
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention). Mount unreachable this session.

## Files

- `output/verifier-run1.txt`, `output/verifier-run2.txt` - fresh runs (raw stdout)
- `verify/instrument-pins.txt` - 10/10 git blob pins of the re-staged instruments
- `verify/determinism-check.txt` - 4-way comparison record
- `session-log.md` - chronological record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
