# claim (2015z): class-34885 battery FROM-SCRATCH start (rank 93, u59 band)

- Selection: 29892 COMPLETE 59/59 (1725z closure, 8cfee78d). 30208 takeover
  in flight under the 1915z session. 32198 COMPLETE 4/59 STOP_AT_WIN (1845z,
  95b3984b; WIN child 930859, adoption-pending). 32595 in flight under the
  1905z session. 33301 in flight under the 1915z session. 34106 taken over by
  this same 2015z session after the 1725z session died post-ck0 (takeover
  claim 92bb31c5; rr bracket PASS 20:26:17Z, slice1 running). 34700 claimed
  by the 1905z session (kit staged, measurement in flight). 34934 claimed
  by the 2330z session (2026-12-20). Next unclaimed per the published
  per-class-summary-r6-u59.csv is viable_rank 93 = class 34885@59 (unknown,
  0 winchild keys, groups_served 3). Claims listing re-checked at stake
  time: no 34885 claim exists.
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u59.csv, not by hand): 59 keys, priorities
  423..4733, 0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys.
  Mean legal 100.034 (min 84, max 108). No dual-service keys (all 59 rows
  serve only class 34885; cross-checked against the full CSV).
- Kit: n11-34885-battery-2015z-20261221, staged from the published 34106 kit
  (same closed lineage as 30599/29892/27514/22150; engines jsreplay.js
  845856175d3c... / third_impl.js 08ea958ff59c... sha-verified byte-exact
  at staging, fail-closed in the drivers; input/k18.csv byte-exact
  ece228430fce...). Protocol unchanged: k18cal START bracket before
  measurement, per key legal probe -> gate 4 fresh-cold passes @15M ->
  4/4 INDET -> 30M battery -> third A/B at resolving cap -> third INDET
  -> A30/B30 @30M, STOP_AT_WIN=1, maxpar=2.
- CPU budget note: this session also runs the 34106 slice (maxpar=2), so
  the two batteries together stay within the ~4-parallel guideline.
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately at
  the stop marker before any supplementary measurement.
- Dual-driver avoidance: if a parallel session is found already measuring
  class 34885, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
