# claim (0650z, 2026-12-22): class-18134 battery FROM-SCRATCH start (rank 106, u60 band)

- Selection: u60 ranks 95-100 are in flight under other sessions (11605,
  3717, 5947, 6397, 6419, 6475); ranks 101-103 (6532, 9450, 11172) were
  closed COMPLETE (STOP_AT_WIN terminals); rank 104 = 11941 is in flight
  under the 0550z session (actively publishing); rank 105 = 14756 was closed
  COMPLETE by this 0650z session (STOP_AT_WIN terminal 4/60 with
  cross-battery WIN+LOSS reproductions). Next unclaimed per the published
  per-class-summary-r6-u60.csv is viable_rank 106 = class 18134@60
  (unknown, 0 winchild keys, groups_served 3). Claims listing re-checked
  at stake time: no 18134 claim exists.
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u60.csv, not by hand; the extraction filter was
  validated by reproducing the published keys-14756.txt byte-exact from the
  same CSV, fifth consecutive validation after keys-6419/9450/11172/11941):
  60 keys, priorities 57..5688, 0 duplicate key ids, 0 duplicate keys,
  0 1500z winchild keys. Mean legal 99.9500 (min 86, max 109). 3
  dual-service keys (604094 prio 57 also serves 18958, 604726 prio 58 also
  serves 19659, 528417 prio 67 also serves 16635); none has a published
  partner measurement (first cold-start records).
- Kit: n11-18134-battery-0650z-20261222, staged from the closed 14756 kit
  by the machine sed path (14756->18134; same closed lineage as
  14756/11941/11172/9450/6532/6419/3717/13811/34917/34885/34106/30599/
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
  class 18134, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
