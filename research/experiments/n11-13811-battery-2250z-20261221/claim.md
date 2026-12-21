# claim (2250z): class-13811 battery FROM-SCRATCH start (rank 61, u59 band scan)

- Selection: 34917 COMPLETE 5/59 STOP_AT_WIN (2150z closure, 06937ab; WIN
  child 528015, adoption-pending). 34106 in flight under the 2015z session
  (17/59 at 22:22Z). 34885 in flight under the 2015z session (5/59 at
  21:21Z). 30208/33301/32595/34700/29892/32198/34934 COMPLETE or closed.
  Next unclaimed per the published per-class-summary-r6-u59.csv is
  viable_rank 61 = class 13811@58 (unknown, 0 winchild keys, groups_served
  3). Claims listing re-checked at stake time: no 13811 claim exists.
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u59.csv, not by hand): 58 keys, priorities
  26..5294, 0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys,
  0 key collisions with other classes. Mean legal 96.5690 (min 80, max 105).
  4 dual-service keys (29727 also serves 1924, 251002 also serves 8316,
  144007 also serves 5231, 221274 also serves 6271; all four partner
  batteries were claimed on 2026-12-19/20 and none is in flight); the four
  keys are re-measured here per the dual-service convention.
- Kit: n11-13811-battery-2250z-20261221, staged from the published 34917 kit
  (commit 93449460) by the machine sed path (34917->13811; the 2150z session
  tag in script comments corrected to 2250z; the hardcoded /59 in the slice
  launcher's SLICE_END line corrected to /58; same closed lineage as
  34917/34885/34106/30599/29892/27514/22150; engines jsreplay.js
  845856175d3c... / third_impl.js 08ea958ff59c... sha-verified byte-exact at
  staging, fail-closed in the drivers; input/k18.csv byte-exact
  ece228430fce...). Protocol unchanged: k18cal START bracket before
  measurement, per key legal probe -> gate 4 fresh-cold passes @15M -> 4/4
  INDET -> 30M battery -> third A/B at resolving cap -> third INDET ->
  A30/B30 @30M, STOP_AT_WIN=1, maxpar=2.
- CPU budget note: this session runs only this battery (maxpar=2), within
  the ~4-parallel guideline; the other in-flight batteries belong to
  parallel sessions on separate hosts.
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately at
  the stop marker before any supplementary measurement.
- Dual-driver avoidance: if a parallel session is found already measuring
  class 13811, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
