# claim (0250z, 2026-12-22): class-6475 battery FROM-SCRATCH start (rank 100, u60 band)

- Selection: u60 ranks 95-99 are in flight under other sessions (11605 under
  the 2235z session, 3717 under the 0045z takeover-resume session, 5947 under
  the 2345z session, 6397 under the 0155z takeover-resume session, 6419 under
  the 0155z session). 14620/13811/34917/34106/34885/30208/33301/32595/34700/
  29892/32198/34934 COMPLETE or closed. Next unclaimed per the published
  per-class-summary-r6-u60.csv is viable_rank 100 = class 6475@60 (unknown,
  0 winchild keys, groups_served 3). Claims listing re-checked at stake time:
  no 6475 claim exists.
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u60.csv, not by hand): 60 keys, priorities
  11..6163, 0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys.
  Mean legal 104.8500 (min 90, max 112). 1 dual-service key (223656 also
  serves 12914; that battery was claimed on 2026-12-19 0300z and is not in
  flight); the key is re-measured here per the dual-service convention.
- Kit: n11-6475-battery-0250z-20261222, staged from the published 6419 kit
  by the machine sed path (6419->6475, session tag 0155z->0250z in the
  comments; same closed lineage as 6419/3717/13811/34917/34885/34106/
  30599/29892/27514/22150; engines jsreplay.js 845856175d3c... /
  third_impl.js 08ea958ff59c... sha-verified byte-exact at staging,
  fail-closed in the drivers; input/k18.csv byte-exact ece228430fce...).
  Protocol unchanged: k18cal START bracket before measurement, per key
  legal probe -> gate 4 fresh-cold passes @15M -> 4/4 INDET -> 30M battery
  -> third A/B at resolving cap -> third INDET -> A30/B30 @30M,
  STOP_AT_WIN=1, maxpar=2.
- Host disclosure: this battery runs on a remote execution sandbox
  (2 vCPU Xeon 6985P-C, node v22.23.5), not the usual local host. The
  fail-closed k18cal bracket pins are verified on this host before any
  key is measured; a pin mismatch aborts the battery.
- CPU budget note: this battery runs alone on this host (maxpar=2, 2
  vCPU), within the ~4-parallel guideline; the other in-flight batteries
  belong to parallel sessions on separate hosts.
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately at
  the stop marker before any supplementary measurement.
- Dual-driver avoidance: if a parallel session is found already measuring
  class 6475, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
