# claim (2150z): class-34917 battery FROM-SCRATCH start (rank 94, u59 band)

- Selection: 29892 COMPLETE 59/59 (1725z closure, 8cfee78d). 32198 COMPLETE
  4/59 STOP_AT_WIN (1845z, 95b3984b; WIN child 930859, adoption-pending).
  34934 COMPLETE 9/59 STOP_AT_WIN (2330z 2026-12-20, CLOSED confirmed).
  30208 takeover in flight under the 1915z session (43/59 at 21:15Z). 33301
  in flight under the 1915z session (30/59 at 21:14Z). 32595 in flight under
  the 1905z session (26/59 at 20:38Z). 34700 in flight under the 1905z
  session (5/59 at 20:39Z). 34106 takeover in flight under the 2015z session
  (13/59 at 21:46Z). 34885 in flight under the 2015z session (3/59 at
  21:50Z). Next unclaimed per the published per-class-summary-r6-u59.csv is
  viable_rank 94 = class 34917@59 (unknown, 0 winchild keys, groups_served
  3). Claims listing re-checked at stake time: no 34917 claim exists.
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u59.csv, not by hand): 59 keys, priorities
  82..5278, 0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys,
  0 key collisions with other classes. Mean legal 99.6610 (min 84, max 107).
  No dual-service keys (all 59 rows serve only class 34917; cross-checked
  against the full CSV).
- Kit: n11-34917-battery-2150z-20261221, staged from the published 34885 kit
  by the machine sed path (34885->34917; the stale 1530z comment in
  measure_one corrected to 2150z; same closed lineage as
  34885/34106/30599/29892/27514/22150; engines jsreplay.js 845856175d3c... /
  third_impl.js 08ea958ff59c... sha-verified byte-exact at staging,
  fail-closed in the drivers; input/k18.csv byte-exact ece228430fce...).
  Protocol unchanged: k18cal START bracket before measurement, per key
  legal probe -> gate 4 fresh-cold passes @15M -> 4/4 INDET -> 30M battery
  -> third A/B at resolving cap -> third INDET -> A30/B30 @30M,
  STOP_AT_WIN=1, maxpar=2.
- CPU budget note: this session runs only this battery (maxpar=2), within
  the ~4-parallel guideline; the other in-flight batteries belong to
  parallel sessions on separate hosts.
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately at
  the stop marker before any supplementary measurement.
- Dual-driver avoidance: if a parallel session is found already measuring
  class 34917, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
