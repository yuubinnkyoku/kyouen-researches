# claim (0750z, 2026-12-22): class-26516 battery FROM-SCRATCH start (rank 107, u60 band)

- Selection: u60 ranks 95-100 are in flight under other sessions (11605,
  3717, 5947, 6397, 6419, 6475); ranks 101-103 (6532, 9450, 11172) and 105
  (14756) were closed COMPLETE (STOP_AT_WIN terminals); rank 104 = 11941 is
  in flight under the 0550z session; rank 106 = 18134 is in flight under the
  0650z session (actively publishing, STOP_FIRST_WIN observed 07:37:52Z,
  closure pending). Next unclaimed per the published per-class-summary-r6-u60.csv
  is viable_rank 107 = class 26516@60 (unknown, 0 winchild keys, groups_served 3).
  Claims listing re-checked at stake time: no 26516 claim exists.
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u60.csv, not by hand; the extraction filter was
  validated by reproducing the published keys-18134.txt byte-exact from the
  same CSV, sixth consecutive validation after keys-6419/9450/11172/11941/
  14756): 60 keys, priorities 49..5710, 0 duplicate key ids, 0 duplicate keys,
  0 1500z winchild keys. Mean legal 100.8000 (min 74, max 111). 4
  dual-service keys (799986 prio 49 also serves 25487, 815927 prio 50 also
  serves 26060, 535040 prio 63 also serves 15831, 826476 prio 83 also
  serves 26776); 799986 and 815927 have published partner LOSS(2)
  measurements (closed 25487/26776 kit: 2232522 @15M; closed 26060 kit:
  2897094 @15M) and are re-measured here per the dual-service convention
  (cross-battery determinism checked at audit time); 535040 and 826476 have
  no published partner measurement (first cold-start records).
- Kit: n11-26516-battery-0750z-20261222, staged from the closed 14756 kit
  by the machine sed path (14756->26516; same closed lineage as
  18134/14756/11941/11172/9450/6532/6419/3717/13811/34917/34885/34106/30599/
  29892/27514/22150; engines jsreplay.js 845856175d3c... / third_impl.js
  08ea958ff59c... sha-verified byte-exact at staging, fail-closed in the
  drivers; input/k18.csv byte-exact ece228430fce...). Protocol unchanged:
  k18cal START bracket before measurement, per key legal probe -> gate 4
  fresh-cold passes @15M -> 4/4 INDET -> 30M battery -> third A/B at the
  resolving cap -> third INDET -> A30/B30 @30M, STOP_AT_WIN=1, maxpar=2.
- CPU budget note: this battery runs alone on this host (maxpar=2, 2-core
  host), within the ~4-parallel guideline; the other in-flight batteries
  belong to parallel sessions on separate hosts.
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately at
  the stop marker before any supplementary measurement. No k18cal done
  markers are published into output/raw (9450 closure lesson).
- Dual-driver avoidance: if a parallel session is found already measuring
  class 26516, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
