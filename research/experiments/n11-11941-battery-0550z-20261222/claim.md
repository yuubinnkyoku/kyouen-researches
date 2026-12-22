# claim (0550z, 2026-12-22): class-11941 battery FROM-SCRATCH start (rank 104, u60 band)

- Selection: u60 ranks 95-100 are in flight under other sessions (11605,
  3717, 5947, 6397, 6419, 6475); ranks 101-103 (6532, 9450, 11172) were
  closed COMPLETE by the 0350z and 0550z sessions (all STOP_AT_WIN
  terminals, 3/60, 8/60 and 6/60). Next unclaimed per the published
  per-class-summary-r6-u60.csv is viable_rank 104 = class 11941@60
  (unknown, 0 winchild keys, groups_served 3). Claims listing re-checked
  at stake time: no 11941 claim exists.
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u60.csv, not by hand; the extraction filter was
  validated by reproducing the published keys-11172.txt byte-exact from
  the same CSV, after the same check reproduced keys-6419.txt and
  keys-9450.txt in the two previous stagings): 60 keys, priorities
  8..5548, 0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys.
  Mean legal 103.7833 (min 83, max 113). 1 dual-service key (295055 also
  serves 8176; no published partner measurement exists, first cold-start
  record; re-measured here per the dual-service convention).
- Kit: n11-11941-battery-0550z-20261222, staged from the closed 11172 kit
  by the machine sed path (11172->11941; same closed lineage as
  11172/9450/6532/6419/3717/13811/34917/34885/34106/30599/29892/27514/
  22150; engines jsreplay.js 845856175d3c... / third_impl.js
  08ea958ff59c... sha-verified byte-exact at staging, fail-closed in the
  drivers; input/k18.csv byte-exact ece228430fce...). Protocol unchanged:
  k18cal START bracket before measurement, per key legal probe -> gate 4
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
  class 11941, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
