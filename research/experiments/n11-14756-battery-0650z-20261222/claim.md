# claim (0650z, 2026-12-22): class-14756 battery FROM-SCRATCH start (rank 105, u60 band)

- Selection: u60 ranks 95-100 are in flight under other sessions (11605,
  3717, 5947, 6397, 6419, 6475); ranks 101-103 (6532, 9450, 11172) were
  closed COMPLETE by the 0350z and 0550z sessions (all STOP_AT_WIN
  terminals); rank 104 = 11941 is in flight under the 0550z session
  (5/60 at 06:45Z, actively publishing). Next unclaimed per the published
  per-class-summary-r6-u60.csv is viable_rank 105 = class 14756@60
  (unknown, 0 winchild keys, groups_served 3). Claims listing re-checked
  at stake time: no 14756 claim exists.
- Keys machine-checked at staging (extracted from the published
  next-bracket-children-r6-u60.csv, not by hand; the extraction filter was
  validated by reproducing the published keys-11172.txt and keys-11941.txt
  byte-exact from the same CSV, after the same filter reproduced
  keys-6419.txt and keys-9450.txt in earlier stagings): 60 keys, priorities
  20..6140, 0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys.
  Mean legal 104.8167 (min 94, max 112). 5 dual-service keys:
  - 350122 (prio 20) also serves 12213 - PUBLISHED partner measurement
    LOSS(2) gate 6066594 / third 7159052/3688409 (cross-battery LOSS
    determinism target);
  - 265100 (prio 91) also serves 7397 - PUBLISHED partner measurement
    WIN(1) gate 7755941 / third 9117516/4739799 (expected STOP_AT_WIN
    terminal; cross-battery WIN reproduction target, same pattern as
    168462 in the 6532 closure);
  - 158665 (prio 93) also serves 4270 and 145084 (prio 96) also serves
    6490 - no published partner measurements (first cold-start records);
  - 252023 (prio 106) also serves 9450 - PUBLISHED partner measurement
    LOSS(2) gate 8004522 / third 9359519/4917539 (likely unreached if the
    stop marker fires at 265100).
- Kit: n11-14756-battery-0650z-20261222, staged from the closed 11172 kit
  by the machine sed path (11172->14756; same closed lineage as
  11941/11172/9450/6532/6419/3717/13811/34917/34885/34106/30599/29892/
  27514/22150; engines jsreplay.js 845856175d3c... / third_impl.js
  08ea958ff59c... staged byte-exact with git blob sha verification at
  staging, fail-closed in the drivers; input/k18.csv byte-exact
  ece228430fce...). Protocol unchanged: k18cal START bracket before
  measurement, per key legal probe -> gate 4 fresh-cold passes @15M ->
  4/4 INDET -> 30M battery -> third A/B at the resolving cap -> third
  INDET -> A30/B30 @30M, STOP_AT_WIN=1, maxpar=2.
- CPU budget note: this battery runs alone on this host (maxpar=2, 2-core
  host), within the ~4-parallel guideline; the other in-flight batteries
  belong to parallel sessions on separate hosts.
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately at
  the stop marker before any supplementary measurement. No k18cal done
  markers are published into output/raw (9450 closure lesson).
- Dual-driver avoidance: if a parallel session is found already measuring
  class 14756, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
