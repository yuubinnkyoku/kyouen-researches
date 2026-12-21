# n11-6490 battery (0400z, 2026-12-21) — class 6490@59 cost-child battery

Class 6490 (viable_rank 76 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `76,6490,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-0400z-6490-battery-claim.md, 7e30818e).
**Takeover resume by the 0545z session**
(research/claims/2026-12-21-0545z-6490-resume-claim.md, 43fd9ecf): the
0400z claimant went silent for ~1h40m across two env resets with zero
measured keys published; kit re-staged from published blobs (MANIFEST
sha256 10/10 OK on the takeover host), k18cal reset-recovery bracket
rr1/rr2+thirdRR run on the takeover host BEFORE the first key, both pins
node-exact.

## Keys

- input/keys-6490.txt: the 59 class-6490-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 24..5304),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  102.949 (min 92, max 110).
- Dual-service keys (3): 221610 (6490+7397), 158676 (4270+6490), 168519
  (6490+12213). No key serves the 34922/4364 batteries (machine-checked).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery. Pins: gate
  `88,0,15000000,2,2794769` (node-exact on every pass), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1, fail-closed against the keys-file
  expected legal), gate 4 fresh-cold passes @15M (node-exact on replay
  fields), 4/4 INDET -> 30M battery (b1..b4), third A/B pair at the
  resolving cap, third INDET at cap -> A30/B30 escalation @30M,
  STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a5
  3e8f34ed375e51febc3df) and third_impl.js (sha256 08ea958ff59c3234ec5ac55
  c5c40689bd0999a34e101a88ea0546800cc4a1998), staged byte-exact from the
  published 9478 kit (0215z closure 24301992, same closed lineage),
  sha-verified at staging and fail-closed in the driver.

## Status

- **COMPLETE 2/59 STOP_AT_WIN (halted at first WIN as claimed, 05:57:20Z).
  1 LOSS(2) two-impl + 1 WIN(1) two-impl. 0 INDET-unresolved.**
- 221610: LOSS(2) two-impl @15M (gate 4/4 fresh-cold node-exact 2,537,911;
  third A/B pair-identical 2,877,806/1,707,101 clean; legal 92 = expected).
- **158676: WIN(1) two-impl — WIN child.** gate 4/4 INDET @15M (nodes
  15,000,000 runlimit) -> 30M battery b1..b4 all WIN(1) node-exact
  19,399,480; third A/B @30M pair-identical WIN(1) 23,283,634/11,684,543
  clean ttOverwrites=19,089,330; legal 100 = expected. STOP_FIRST_WIN
  written, driver halted as claimed (2315z/2330z known gap: END bracket run
  manually at halt, below).
- **158676 cross-kit note (dual-service 4270+6490)**: the 0045z 4270
  battery's ck2 recorded a 158676 30M battery in flight, but no 158676 rows
  were ever published in the 4270 kit (only 158674/158684 done markers
  exist there at this closure). This battery's rows are therefore the
  first published determination of 158676; any future 4270 resume that
  re-measures 158676 must reproduce them node-exact (cross-session
  determinism obligation, disclosed here).
- k18cal brackets all PASS on the takeover host: START was 0400z-host
  (03:58:47Z); reset-recovery rr1/rr2+thirdRR PASS ~05:41Z; END
  er1/er2+thirdEND PASS ~06:0xZ (manual, at halt; all pins node-exact:
  gate 2794769 x4 passes this kit, third 3206199/1825665 ttOverwrites=66792
  x3 runs this kit).
- Verdict CSV: output/costchild-verdict-6490.csv, 2 rows, 0 gate==third
  mismatches, 0 pair mismatches; builder deterministic (2 runs byte
  identical, md5 2937ee65518b10b3bdbae0a467ea279f on the canonical output).
- MANIFEST-sha256 regenerated at closure: 22 entries covering every kit
  file (scripts sha-pinned, raws, done markers, legal probes, verdict CSV,
  console snapshot, per-key gate input CSVs).
- Class-level projection (adjudication chain-owner only): if adopted under
  ifadopted_r6, class 6490 is WIN-excluded via WIN child 158676 (the
  remaining 57 keys are not needed for exclusion under the protocol as
  claimed).
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
