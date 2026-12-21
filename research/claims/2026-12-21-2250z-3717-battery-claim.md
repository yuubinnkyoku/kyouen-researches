# claim (2250z): class-3717 battery FROM-SCRATCH start (rank 96, u60 band)

- Selection: 13811 COMPLETE 5/58 STOP_AT_WIN (2250z closure, d39b062a +
  CSV CRLF fixup 9811ae9a; WIN child 221274, adoption-pending). 14620 in
  flight under the 2315z session (claim
  2026-12-21-2315z-14620-battery-claim.md). 11605 in flight under the 2235z
  session (ck0 published). 34106/34885 in flight under the 2015z session.
  30208/33301/32595/34700/29892/32198/34934/34917 COMPLETE or closed. Next
  unclaimed per the published per-class-summary-r6-u60.csv is viable_rank
  96 = class 3717@60 (unknown, 0 winchild keys, groups_served 3). Claims
  listing re-checked at stake time: no 3717 claim exists.
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u60.csv, not by hand): 60 keys, priorities
  70..6157, 0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys.
  Mean legal 103.7500 (min 84, max 111). 1 dual-service key (132397 also
  serves 12549; the 12549 battery was claimed on 2026-12-19/20 and is not
  in flight); the key is re-measured here per the dual-service convention.
- Kit: n11-3717-battery-2250z-20261221, staged from the published 13811 kit
  (the 2250z session's own closed kit) by the machine sed path (13811->3717;
  the slice launcher's SLICE_END count corrected /58->/60; same closed
  lineage as 13811/34917/34885/34106/30599/29892/27514/22150; engines
  jsreplay.js 845856175d3c... / third_impl.js 08ea958ff59c... sha-verified
  byte-exact at staging, fail-closed in the drivers; input/k18.csv
  byte-exact ece228430fce...). Protocol unchanged: k18cal START bracket
  before measurement, per key legal probe -> gate 4 fresh-cold passes @15M
  -> 4/4 INDET -> 30M battery -> third A/B at resolving cap -> third INDET
  -> A30/B30 @30M, STOP_AT_WIN=1, maxpar=2.
- CPU budget note: this session's 13811 battery is complete; this battery
  runs alone on this host (maxpar=2), within the ~4-parallel guideline; the
  other in-flight batteries belong to parallel sessions on separate hosts.
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately at
  the stop marker before any supplementary measurement.
- Dual-driver avoidance: if a parallel session is found already measuring
  class 3717, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
