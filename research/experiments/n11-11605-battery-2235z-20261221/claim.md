# claim (2235z): class-11605 battery FROM-SCRATCH start (u60 rank 95, 60 keys)

- Selection: 34917 COMPLETE 5/59 STOP_AT_WIN (2150z session closure, 06937ab;
  WIN child 528015, adoption-pending). In flight: 34106 (17/59, 2015z
  session), 34885 (5/59, 2015z session), 30208/33301 (1915z), 32595/34700
  (1905z). COMPLETE: 29892/32198/34934 and the full 12-20 u58/u59 queue.
  **Re-verification of the 2230z closure claim's candidate list**: ranks 61
  (13811@58) and 62 (14620@58) are unclaimed in the claims listing, BUT the
  1240z claim (2026-12-20) records that both were deliberately skipped as
  WIN-excluded projections ("Per-class-summary ranks 61 (13811) and 62
  (14620) are inside the WIN-excluded projection list, so the next
  unclaimed r6 fail-closed queue item after 13616 is viable_rank 63"), and
  no later session re-authorized them. Per the standing priority
  ("concentrate computation only on coordinator-selected certificate
  candidates"), this session does NOT stake them. The next clean
  fail-closed queue item is u60 band rank 95 = class 11605@60 (published
  per-class-summary-r6-u60.csv row 95,11605,60,60,unknown,unknown,0,4;
  0 winchild keys, groups_served 4). Claims listing re-checked at stake
  time: no 11605 claim exists.
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u60.csv, not by hand): 60 keys, priorities
  9..5550, 0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys.
  Mean legal 104.9000 (min 90, max 113). Dual-service keys: 2 (404251 also
  serves 11598, 404292 also serves 11602; both re-measured per the lane
  convention).
- Kit: n11-11605-battery-2235z-20261221, staged from the published 34917 kit
  (2150z, closed lineage) by the machine sed path (34917->11605, display
  /59->/60, session comment 2150z->2235z; same closed lineage as
  34917/34885/34106/30599/29892/27514/22150; engines jsreplay.js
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
  class 11605, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
