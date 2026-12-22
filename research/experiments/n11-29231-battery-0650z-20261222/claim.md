# claim (0650z, 2026-12-22): class-29231 battery FROM-SCRATCH start (rank 108, u60 band)

- Selection: u60 ranks 95-104 are in flight or closed under other sessions;
  ranks 105 = 14756 and 106 = 18134 were closed COMPLETE by this 0650z
  session (STOP_AT_WIN terminals 4/60 and 2/60); rank 107 = 26516 was taken
  by the 0750z session (in flight, actively publishing). Next unclaimed per
  the published per-class-summary-r6-u60.csv is viable_rank 108 = class
  29231@60 (unknown, 0 winchild keys, groups_served 3). Claims listing
  re-checked at stake time: no 29231 claim exists.
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u60.csv, not by hand; the extraction filter was
  validated by reproducing the published keys-18134.txt byte-exact from the
  same CSV, sixth consecutive validation after
  keys-6419/9450/11172/11941/14756/18134):
  60 keys, priorities 1..5534, 0 duplicate key ids, 0 duplicate keys,
  0 1500z winchild keys. Mean legal 99.6333 (min 82, max 109). 3
  dual-service keys (528637 prio 1 also serves 16982, 855593 prio 5 also
  serves 28003, 879232 prio 42 also serves 29046); 528637 and 855593 have
  published partner LOSS(2) two-impl @15M measurements (16982 kit: gate
  6432374 / third 7489031/3990943; 28003 kit: gate 2648299 / third
  3006390/1776287) = cross-battery LOSS reproduction opportunities;
  879232 is a first cold-start record.
- Kit: n11-29231-battery-0650z-20261222, staged from the closed 18134 kit
  by the machine sed path (18134->29231; same closed lineage as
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
  class 29231, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
