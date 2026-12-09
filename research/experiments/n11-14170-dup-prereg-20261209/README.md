# 14170 lane remaining-queue dup-partner preregistration, third-party (2026-12-09 09:36Z)

Pinned BEFORE the 14170 driver reaches any of these rows. Driver
position at pin time: r5959 (START 09:29:24Z, still in flight at
09:35:23Z). All prediction rows r5960+ unmeasured in the 14170 lane.

Independent recomputation from the pinned probe-worklist
(sha256 202992f5... re-verified) shows the 14170 queue tail
r5959..r5969 contains exactly four dup-partner rows:

- r5960 == r5794 (14161 lane, measured): gate "2 11227634 15000000",
  third "2 13241289 15000000 pair-identical"
- r5964 == r5853 (14165 lane, OPEN: driver has not reached r5853;
  mutual obligation, first measurer creates the reproduction duty)
- r5967 == r5910 (14168 lane, measured): gate "2 14766033 15000000",
  third "2 17614366 30000000 pair-identical"
- r5969 == r2779 (14171 lane, measured): gate "2 7147849 15000000",
  third "2 8417208 15000000 pair-identical"

All other tail rows (r5959, r5961, r5962, r5963, r5965, r5966, r5968)
have unique keys: fresh measurement justified, no obligation.

Any result-code deviation (1 vs 2) on a dup row = WIN/LOSS conflict,
immediate report, do not merge. Any node-count deviation = node-exact
violation, investigate engine/pin mismatch before merge.

prereg_14170_dup.py (E1-E3): PREREG_OK=9 / BAD=0, two runs
byte-identical. Partner .done files read byte-exact at pin time.

Third-party session (same session as 14171 kit re-parse 94497b79 and
14165 dup-verify 2bcb3210). 11x11 UNKNOWN at all times; no verdicts
consumed; adoption-pending scratch; WIN/LOSS adjudication chain-owner
only; check.py/build.py not run; no repo checkout; computer unreachable.

## Files

- prereg_14170_dup.py - pinned prereg generator (E1-E3)
- output/prereg-output.txt - run 1
- output/prereg-output-run2.txt - run 2 (byte-identical)
- MANIFEST-sha256
