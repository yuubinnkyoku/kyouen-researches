# claim (2315z): class-14620 battery FROM-SCRATCH start (rank 62, u59 band scan)

- Selection: 34917 COMPLETE 5/59 STOP_AT_WIN (2150z closure, 06937ab; WIN
  child 528015, adoption-pending). 13811 in flight under the 2250z session
  (ck2 4ceaaa7c at 23:13Z: key 221274 measured WIN(1) two-impl @15M,
  adoption-pending, STOP_AT_WIN terminal expected under that session).
  11605 in flight under the 2235z session (k18cal START ck0 at 23:11Z).
  34106 in flight under the 2015z session (17/59 at 22:22Z). 34885 in
  flight under the 2015z session (5/59 at 22:21Z).
  30208/33301/32595/34700/29892/32198/34934 COMPLETE or closed. Next
  unclaimed per the published per-class-summary-r6-u59.csv is viable_rank
  62 = class 14620@58 (unknown, 0 winchild keys, groups_served 3). Claims
  listing re-checked at stake time: no 14620 claim exists.
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u59.csv, not by hand): 58 keys, priorities
  49..4861, 0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys,
  0 key collisions with other classes. Mean legal 98.9655 (min 80, max 106).
  Cross-checked against the u58 top-level children CSV: the same 58 rows
  byte-identical in (s5_index, key, legal) and priority order. 1
  dual-service key (144838 also serves 6345; the 6345 battery was claimed
  2026-12-20 and is COMPLETE, not in flight); the key is re-measured here
  per the dual-service convention.
- Kit: n11-14620-battery-2315z-20261221, staged from the published 13811 kit
  (commits fa48a36d/5f93fc8d) by the machine sed path (13811->14620; the
  2250z session tag in script comments corrected to 2315z; same closed
  lineage as 13811/34917/34885/34106/30599/29892/27514/22150; engines
  jsreplay.js 845856175d3c... / third_impl.js 08ea958ff59c... sha-verified
  byte-exact at staging, fail-closed in the drivers; input/k18.csv
  byte-exact ece228430fce...). Protocol unchanged: k18cal START bracket
  before measurement, per key legal probe -> gate 4 fresh-cold passes @15M
  -> 4/4 INDET -> 30M battery -> third A/B at resolving cap -> third INDET
  -> A30/B30 @30M, STOP_AT_WIN=1, maxpar=2.
- CPU budget note: this session runs only this battery (maxpar=2), within
  the ~4-parallel guideline; the other in-flight batteries belong to
  parallel sessions on separate hosts.
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately at
  the stop marker before any supplementary measurement.
- Dual-driver avoidance: if a parallel session is found already measuring
  class 14620, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
