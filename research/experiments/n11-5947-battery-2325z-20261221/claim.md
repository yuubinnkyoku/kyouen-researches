# claim (2325z): class-5947 battery FROM-SCRATCH start (u60 rank 97, 60 keys)

- Selection: 13811@58 COMPLETE 5/58 STOP_AT_WIN (2250z session closure,
  d39b062a/9811ae9a; WIN child 221274, adoption-pending). In flight: 14620@58
  (2315z session, ck0 c322bda9), 11605@60 (2235z session, ck0 045cb8c7),
  3717@60 (2250z session, ck0 fd3ccee5). Claims listing re-checked at stake
  time: no 5947 claim exists. The next clean unclaimed fail-closed queue
  item is u60 band rank 97 = class 5947@60 (published
  per-class-summary-r6-u60.csv row 97,5947,60,60,unknown,unknown,0,3;
  0 winchild keys, groups_served 3).
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u60.csv, not by hand; the extraction procedure
  was validated EXACT_MATCH against the published keys-11605.txt before
  use): 60 keys, priorities 3837..5712, 0 duplicate key ids, 0 duplicate
  keys, 0 1500z winchild keys. Mean legal 99.9000 (min 82, max 109).
  Dual-service keys: 0.
- Kit: n11-5947-battery-2325z-20261221, staged from the published 11605 kit
  (2235z, closed lineage) by the machine sed path (11605->5947, session
  comment 2235z->2325z; same closed lineage as
  11605/34917/34885/34106/30599/29892/27514/22150; engines jsreplay.js
  845856175d3c... / third_impl.js 08ea958ff59c... sha-verified byte-exact
  at staging, fail-closed in the drivers; input/k18.csv byte-exact
  ece228430fce...).
- Protocol unchanged: k18cal START bracket before measurement, per key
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
  class 5947, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
