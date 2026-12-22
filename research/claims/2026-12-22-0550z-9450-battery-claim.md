# claim (0550z, 2026-12-22): class-9450 battery FROM-SCRATCH start (rank 102, u60 band)

- Selection: u60 ranks 95-100 are in flight under other sessions (11605 under
  the 0250z takeover-resume session, 3717 under the 0045z takeover-resume
  session, 5947 under the 0250z takeover-resume session, 6397 under the 0350z
  takeover-resume session, 6419 under the 0450z takeover-resume session, 6475
  under the 0250z session); rank 101 = 6532 was closed COMPLETE by the 0350z
  session (STOP_AT_WIN terminal 3/60). Next unclaimed per the published
  per-class-summary-r6-u60.csv is viable_rank 102 = class 9450@60 (unknown,
  0 winchild keys, groups_served 3). Claims listing re-checked at stake
  time: no 9450 claim exists.
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u60.csv, not by hand; the extraction filter was
  validated by reproducing the published keys-6419.txt byte-exact from the
  same CSV): 60 keys, priorities 105..6169, 0 duplicate key ids, 0 duplicate
  keys, 0 1500z winchild keys. Mean legal 102.9000 (min 86, max 112).
  5 dual-service keys (274269 also serves 12213, 252023 also serves 14756,
  265096 also serves 7397, 158663 also serves 4270, 199224 also serves 6490;
  none of those batteries is in flight; the keys are re-measured here per
  the dual-service convention).
- Kit: n11-9450-battery-0550z-20261222, staged from the published 6419 kit
  by the machine sed path (6419->9450, session tag 0155z->0550z in the .sh
  comments; same closed lineage as 6532/6419/3717/13811/34917/34885/34106/
  30599/29892/27514/22150; engines jsreplay.js 845856175d3c... /
  third_impl.js 08ea958ff59c... sha-verified byte-exact at staging,
  fail-closed in the drivers; input/k18.csv byte-exact ece228430fce...).
  Protocol unchanged: k18cal START bracket before measurement, per key
  legal probe -> gate 4 fresh-cold passes @15M -> 4/4 INDET -> 30M battery
  -> third A/B at the resolving cap -> third INDET -> A30/B30 @30M,
  STOP_AT_WIN=1, maxpar=2.
- CPU budget note: this battery runs alone on this host (maxpar=2), within
  the ~4-parallel guideline; the other in-flight batteries belong to
  parallel sessions on separate hosts.
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately at
  the stop marker before any supplementary measurement.
- Dual-driver avoidance: if a parallel session is found already measuring
  class 9450, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
