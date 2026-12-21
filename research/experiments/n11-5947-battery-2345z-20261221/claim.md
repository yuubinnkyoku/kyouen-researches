# claim (2345z): class-5947 battery FROM-SCRATCH start (u60 rank 97, 60 keys)

- Selection: 14620 COMPLETE 3/58 STOP_AT_WIN (2315z session closure, dd9572bb;
  WIN child 144838, adoption-pending, node-exact-identical to the prior 6345
  battery measurement of the same dual-service key). In flight: 11605 (2235z
  session, k18cal ck0 at 23:11Z), 3717 (2250z session, per-key raws batch3 at
  23:39Z), 13811 STOP_AT_WIN terminal under the 2250z session (WIN child
  221274, adoption-pending), 34106 (2015z session, 17/59 at 22:22Z), 34885
  (2015z session, 5/59 at 22:21Z). COMPLETE or closed: 30208/33301/32595/
  34700/29892/32198/34934/34917 and the 12-20 u58/u59 queue. The next clean
  unclaimed fail-closed queue item per the published
  per-class-summary-r6-u60.csv is u60 rank 97 = class 5947@60 (row
  97,5947,60,60,unknown,unknown,0,3; 0 winchild keys, groups_served 3).
  Claims listing re-checked at stake time: no 5947 claim exists.
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u60.csv, not by hand): 60 keys, priorities
  3837..5712, 0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys,
  0 dual-service keys (all serves_count=1; no overlap with any in-flight
  kit or WIN-excluded class measurement). Mean legal 99.9000 (min 82, max
  109). Extraction method validated against the published keys-11605.txt
  (byte-exact reproduction of the 11605 rows from the same CSV).
- Kit: n11-5947-battery-2345z-20261221, staged from the published 11605 kit
  (2235z session, closed lineage) by the machine sed path (11605->5947, the
  2235z session tag in script comments corrected to 2345z, README/claim
  class-specific facts rewritten from the machine extraction; same closed
  lineage as 11605/13811/14620/34917/34885/34106/30599/29892/27514/22150;
  engines jsreplay.js 845856175d3c... / third_impl.js 08ea958ff59c...
  sha-verified byte-exact at staging, fail-closed in the drivers;
  input/k18.csv byte-exact ece228430fce...).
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
