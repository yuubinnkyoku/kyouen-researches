# claim (0550z, 2026-12-22): class-11172 battery FROM-SCRATCH start (rank 103, u60 band)

- Selection: u60 ranks 95-100 are in flight under other sessions (11605,
  3717, 5947, 6397, 6419, 6475); rank 101 = 6532 was closed COMPLETE by
  the 0350z session and rank 102 = 9450 was closed COMPLETE by this 0550z
  session (both STOP_AT_WIN terminals, 3/60 and 8/60). Next unclaimed per
  the published per-class-summary-r6-u60.csv is viable_rank 103 = class
  11172@60 (unknown, 0 winchild keys, groups_served 3). Claims listing
  re-checked at stake time: no 11172 claim exists.
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u60.csv, not by hand; the extraction filter was
  validated by reproducing the published keys-9450.txt byte-exact from the
  same CSV, after the same check reproduced keys-6419.txt at the 9450
  staging): 60 keys, priorities 36..6153, 0 duplicate key ids, 0 duplicate
  keys, 0 1500z winchild keys. Mean legal 99.9500 (min 78, max 109).
  5 dual-service keys (349123 also serves 13811, 53753 also serves 1924,
  273233 also serves 8316, 167447 also serves 5231, 221289 also serves
  6271; no partner battery has a published measurement of the shared kid
  as of staging time, so all 5 are first cold-start records; re-measured
  here per the dual-service convention).
- Kit: n11-11172-battery-0550z-20261222, staged from the closed 9450 kit by
  the machine sed path (9450->11172; same closed lineage as
  9450/6532/6419/3717/13811/34917/34885/34106/30599/29892/27514/22150;
  engines jsreplay.js 845856175d3c... / third_impl.js 08ea958ff59c...
  sha-verified byte-exact at staging, fail-closed in the drivers;
  input/k18.csv byte-exact ece228430fce...). Protocol unchanged: k18cal
  START bracket before measurement, per key legal probe -> gate 4
  fresh-cold passes @15M -> 4/4 INDET -> 30M battery -> third A/B at the
  resolving cap -> third INDET -> A30/B30 @30M, STOP_AT_WIN=1, maxpar=2.
- CPU budget note: this battery runs alone on this host (maxpar=2), within
  the ~4-parallel guideline; the other in-flight batteries belong to
  parallel sessions on separate hosts.
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately at
  the stop marker before any supplementary measurement. No k18cal done
  markers are published into output/raw (9450 closure lesson).
- Dual-driver avoidance: if a parallel session is found already measuring
  class 11172, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
