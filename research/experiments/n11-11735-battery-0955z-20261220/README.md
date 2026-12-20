# n11 class-11735 battery (0955z, 2026-12-20): direct df-pn
measurement of the 58 unknown cost children of class 11735 -
viable_rank 58 under ifadopted_r6, the next unclaimed r6
fail-closed queue item (takeover of the 0600z sixth task's
claim-only stall, from-scratch start)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- Any "11735 excluded_now" reading is a PROJECTION conditional on
  measurement adoption (WIN child found), not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 11735: viable_rank 58, unknown_now 58, u58 band,
groups_served 3 (per-class-summary row 58,11735,58,58). The 0600z
continuation sixth task staked this battery at 07:58Z
(`research/claims/2026-12-20-0600z-11735-battery-claim.md`) but
never started it: no experiment dir, no raw, no checkpoint (~2h
claim-only silence). The 0955z session took it over from scratch
under `research/claims/2026-12-20-0955z-11735-battery-claim.md`;
the 0600z claim stays OPEN as the chain root.

Keys: the 58 class-11735-serving rows of the published u58 worklist
(`n11-next-bracket-r6-u58-worklist-0040z-20261220`,
`output/next-bracket-children-r6-u58.csv`; worklist priorities
1..3384), extracted in priority order with the s5_index as key id.
Extraction validated by reproducing the published keys-8316.txt
byte-exact from the same CSV with the same logic. Machine-checked
at staging: 0 duplicate keys, 0 1500z winchild keys. Mean legal
100.5 (min 74, max 109).

**Dual-service disclosure**: 2 of the 58 keys serve 2 classes each
- 203505 (5473+11735, priority 1, legal 74) and 407265
(11735+13995, priority 28, legal 98). Both other classes are
already WIN-excluded projections (5473 per the WIN-excluded list;
13995 battery halted at first WIN, verdict CSV has verdict=1 rows),
so measuring them for 11735 disturbs no in-flight battery.

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  END bracket run manually at a stop-at-first-WIN halt (known
  2315z/2330z stop-exit gap).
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
  published 33576 kit lineage and sha-verified at staging.
- Resume-safe: per-key done markers + append-only raw transcripts,
  skip-grep per pass, maxpar=1. Background slices via
  setsid+nohup with a wall budget; state survives across slices.

## Layout

- `scripts/measure_11735.sh` - driver (gate/battery/third/k18cal,
  resume-safe, STOP_AT_WIN=1)
- `scripts/build_verdict_11735.py` - verdict CSV builder from raw
  transcripts (deterministic; md5-checked across rebuilds)
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `input/keys-11735.txt` - 58 keys (s5_index key legal), priority
  order
- `input/k18.csv` - k18cal probe rows
- `input/gate-<kid>.csv` - per-key gate probe rows
- `output/raw/` - append-only transcripts (raw-gate-passes.txt,
  raw-third.txt, raw-k18cal-gate.txt, raw-k18cal-third.txt),
  per-key done markers, legal probes
- `output/costchild-verdict-11735.csv` - verdict CSV (published at
  closure or halt; columns row,key,legal,cap,verdict,nodes,
  third_verdict,third_nodes,third_cap,third_pair)

## Status

IN PROGRESS at publication of this README (checkpoint 1). See
`research/log/2026-12-20-n11-11735-battery-0955z.md` for the session
log and the MANIFEST-sha256 for content digests.
