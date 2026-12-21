# n11 class-33072 battery (1355z, 2026-12-20): direct df-pn
measurement of the 58 unknown cost children of class 33072 -
viable_rank 66 under ifadopted_r6, the last unclaimed u58-band
r6 fail-closed queue item (from-scratch start)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- Any "33072 excluded_now" reading is a PROJECTION conditional on
  measurement adoption (WIN child found), not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 33072: viable_rank 66, unknown_now 58, u58 band, groups_served
3 (per-class-summary row 66,33072,58,58 of the published u58 worklist
kit 0040z). At stake time (~13:55Z) every other u58-band class is a
WIN-excluded projection (9274/34796/6271/6345/6439/8316/13811/14620/
13616/17103/18958 plus 26776 via WIN child 831029) or in flight
(9330 48/58 at ck9 12:29Z, 11735 45/58 resume-claimed by the 1240z
session at 13:42Z, 11905 10/58 at ck3 12:22Z, 22150 8/58 at ck2
13:15Z), so 33072 is the next unclaimed queue item. No prior claim on
this class exists (from-scratch start).

Keys: the 58 class-33072-serving rows of the published u58 worklist
(`n11-next-bracket-r6-u58-worklist-0040z-20261220`,
`output/next-bracket-children-r6-u58.csv`; worklist priorities
160..3678), extracted in priority order with the s5_index as key id.
Extraction validated by reproducing the published keys-11735.txt
byte-exact from the same CSV with the same logic. Machine-checked at
staging: 0 duplicate keys, 0 1500z winchild keys, mean legal 99.26
(min 84, max 107). **No dual-service keys**: all 58 keys serve 33072
only (verified serves_count==1 on all 58 rows), so this battery
disturbs no other class's measurement.

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  k18cal START run at staging on this host: both pins node-exact
  (raw-k18cal-gate.txt / raw-k18cal-third.txt). Observation: the
  0955z 11735 kit's published raw-k18cal-third.txt row has ttHits
  1825655 (engine field 8) while fresh runs of the same sha-pinned
  third_impl.js in the 1030z host and this host produce 1825665; all
  decision-relevant pins (legal 88, result 2, nodes 3206199,
  ttOverwrites 66792) match everywhere. ttHits appears
  environment-sensitive; flagged for the record, verdicts unaffected
  (pair identity is within-run).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields (legal,is_or,budget,result,nodes); 4/4 INDET -> 30M
  battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET
  (runlimit:cap) at the gate's resolving cap -> A30/B30 escalation
  @30M (mechanical in the driver).
- STOP_AT_WIN=1: halt at the first fully-resolved WIN (gate 4/4
  node-exact result 1 at the resolving cap AND third A/B
  pair-identical), then run the k18cal END bracket manually.
- Primary engine: jsreplay.js (sha256
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df),
  the published node-exact replica of the cpp exact-replay path.
  Third engine: third_impl.js (sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
  Both sha-pinned fail-closed in the driver; staged from the
  published 11735 kit (0955z) lineage, sha-verified byte-exact at
  staging (149/149 MANIFEST entries of that kit verified in this
  session's audit-first re-parse).
- Resume-safe: per-key done markers + append-only raw transcripts,
  skip-grep per pass, maxpar=1. Background slices via
  setsid+nohup with a wall budget; state survives across slices.

## Layout

- `scripts/measure_33072.sh` - driver (gate/battery/third/k18cal,
  resume-safe, STOP_AT_WIN=1)
- `scripts/build_verdict_33072.py` - verdict CSV builder from raw
  transcripts (deterministic; md5-checked across rebuilds)
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `input/keys-33072.txt` - 58 keys (s5_index key legal), priority
  order
- `input/k18.csv` - k18cal probe rows
- `input/gate-<kid>.csv` - per-key gate probe rows (driver-generated)
- `output/raw/` - append-only transcripts (raw-gate-passes.txt,
  raw-third.txt, raw-k18cal-gate.txt, raw-k18cal-third.txt),
  per-key done markers, legal probes
- `output/costchild-verdict-33072.csv` - verdict CSV (published at
  closure or halt; columns
  row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair)

## Status

**COMPLETE 3/58 STOP_AT_WIN.** The third measured key, 941399
(priority 3, legal 92), fully resolved WIN(1) two-impl: gate 4/4
fresh-cold node-exact result 1 @30M (nodes 20,037,979; 15M pp1-pp4
all INDET 15,000,000 -> 30M battery) AND third A/B pair-identical
WIN(1) @30M (nodes 23,946,512, ttHits 12,805,498, ttOverwrites
19,752,208). STOP_AT_WIN fired at 14:09:40Z; the k18cal END bracket
was run manually at halt (known stop-exit gap) and both pins are
node-exact. The other 2 measured keys (937853, 937084) are LOSS(2)
two-impl @15M. Verdict CSV: 3 rows, 0 gate==third mismatches, 0 pair
mismatches, builder deterministic (md5 feb64605da71c8aa4606242b7397d4df
twice). 55 keys remain unmeasured adoption-pending.

**33072 is a WIN-excluded projection under ifadopted_r6** (WIN child
941399 found; conditional on measurement adoption, adjudication is
the chain owner's only; NOT a class-level closure). See
`research/log/2026-12-20-n11-33072-battery-1355z.md` for the session
log and the MANIFEST-sha256 for content digests.
