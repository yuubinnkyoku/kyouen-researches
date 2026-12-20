# n11 class-11905 battery (1040z, 2026-12-20): direct df-pn
measurement of the 58 unknown cost children of class 11905 -
viable_rank 59 under ifadopted_r6, the next unclaimed r6
fail-closed queue item (from-scratch start, no prior claim)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- Any "11905 excluded_now" reading is a PROJECTION conditional on
  measurement adoption (WIN child found), not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 11905: viable_rank 59, unknown_now 58, u58 band,
groups_served 3 (per-class-summary row 59,11905,58,58). No prior
claim existed on this class (from-scratch start under
`research/claims/2026-12-20-1040z-11905-battery-claim.md`,
pushed claim-before-battery, 5d60bac2). Queue state at stake:
9274/34796/6271/13811/6345/14620/6439/10056/8316/12549
WIN-excluded projections, 13397/22886/33576/34217 COMPLETE,
9330 (0730z second task) / 11735 (0955z session) / 25487+26776
(1030z session) in flight.

Keys: the 58 class-11905-serving rows of the published u58 worklist
(`n11-next-bracket-r6-u58-worklist-0040z-20261220`,
`output/next-bracket-children-r6-u58.csv`; worklist priorities
27..3386), extracted in priority order with the s5_index as key id.
Machine-checked at staging: 0 duplicate keys, 0 1500z winchild
keys. Mean legal 102.0 (min 90, max 109).

**Dual-service disclosure**: 1 of the 58 keys serves 2 classes
each - 410455 (11905+13616, priority 27, legal 96). 13616 is an
untouched u58-band class (not claimed, not in flight), so
measuring it for 11905 disturbs no in-flight battery.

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
  published 11735 kit (0955z) lineage and sha-verified at staging
  (byte-exact against the lane pins).
- Resume-safe: per-key done markers + append-only raw transcripts,
  skip-grep per pass, maxpar=1. Background slices via
  setsid+nohup with a wall budget; state survives across slices.

## Layout

- `scripts/measure_11905.sh` - driver (gate/battery/third/k18cal,
  resume-safe, STOP_AT_WIN=1)
- `scripts/build_verdict_11905.py` - verdict CSV builder from raw
  transcripts (deterministic; md5-checked across rebuilds)
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `input/keys-11905.txt` - 58 keys (s5_index key legal), priority
  order
- `input/k18.csv` - k18cal probe rows
- `input/gate-<kid>.csv` - per-key gate probe rows
- `output/raw/` - append-only transcripts (raw-gate-passes.txt,
  raw-third.txt, raw-k18cal-gate.txt, raw-k18cal-third.txt),
  per-key done markers, legal probes
- `output/costchild-verdict-11905.csv` - verdict CSV (published at
  closure or halt; columns row,key,legal,cap,verdict,nodes,
  third_verdict,third_nodes,third_cap,third_pair)

## Status

COMPLETE (17/58 measured, STOP_AT_WIN halt). Session chain:
1040z (from-scratch claim, 10 keys) -> 1430z takeover (audit-first
re-parse, per-key parallel slice maxpar=2, +7 keys).

- **WIN child: 75621** - fully resolved WIN(1) two-impl @15M:
  gate 4/4 fresh-cold node-exact result=1 (nodes 9,963,876) +
  third A/B pair-identical result=1 (nodes 11,758,803,
  ttHits 6,095,522, clean). STOP_FIRST_WIN 14:52:27Z.
- 16 LOSS(2) two-impl children: 188693, 404570 (30M battery,
  third A30/B30), 405641, 407705, 408587, 409358, 409997,
  410036, 410092, 410144, 410189 (30M battery), 410282, 410298,
  410373 (30M battery), 410396, 410455.
- 41 keys unmeasured (adoption-pending; not re-queued here).
- k18cal brackets: start (rp3/rp4 + third5) and END (ep1/ep2 +
  third6, run manually at the halt) both node-exact against the
  pins (gate 2,794,769; third 3,206,199 / ttOverwrites 66,792).
- verdict CSV: `output/costchild-verdict-11905.csv` (17 rows,
  gate==third on all rows, 0 mismatches, all third pairs
  identical).
- **11x11 empty board: UNKNOWN.** "11905 WIN-excluded" is a
  PROJECTION conditional on measurement adoption by the chain
  owner; WIN/LOSS adjudication is the chain owner's only.

See `research/log/2026-12-20-n11-11905-battery-1040z.md` and
`research/log/2026-12-20-n11-11905-battery-1430z.md` for session
logs and MANIFEST-sha256 for content digests.
