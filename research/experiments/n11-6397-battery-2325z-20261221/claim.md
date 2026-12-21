# claim (2325z): class-6397 battery FROM-SCRATCH start (u60 rank 98, 60 keys)

- Selection: 14620@58 COMPLETE 3/58 STOP_AT_WIN (2315z session closure,
  dd9572bb; WIN child 144838, adoption-pending, node-exact-identical to the
  prior 6345 battery measurement of the same dual-service key). In flight:
  11605@60 (2235z session), 3717@60 (2250z session), 5947@60 (2345z
  session; this session's earlier 5947 stake was yielded to it after the
  ~23:53Z env reset killed this session's slice - see the 5947 yield
  addendum). Claims listing re-checked at stake time: no 6397 claim exists.
  The next clean unclaimed fail-closed queue item is u60 band rank 98 =
  class 6397@60 (published per-class-summary-r6-u60.csv row
  98,6397,60,60,unknown,unknown,0,3; 0 winchild keys, groups_served 3).
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u60.csv, not by hand; the extraction procedure
  was validated EXACT_MATCH against the published keys-11605.txt before
  use): 60 keys, priorities 16..6165, 0 duplicate key ids, 0 duplicate
  keys, 0 1500z winchild keys. Mean legal 101.2333 (min 84, max 110).
  Dual-service keys: 2 (222945 also serves 13397, 179267 also serves 4763;
  both re-measured per the lane convention).
- Kit: n11-6397-battery-2325z-20261221, staged from the published 11605 kit
  (2235z, closed lineage) by the machine sed path (11605->6397, session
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
  class 6397, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
