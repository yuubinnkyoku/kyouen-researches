# n11 class-13616 battery (1150z, 2026-12-20): direct df-pn
measurement of the 58 unknown cost children of class 13616 -
viable_rank 60 under ifadopted_r6, the next unclaimed r6
fail-closed queue item (from-scratch start, no prior claim)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- Any "13616 excluded_now" reading is a PROJECTION conditional on
  measurement adoption (WIN child found), not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 13616: viable_rank 60, unknown_now 58, u58 band,
groups_served 3 (per-class-summary row 60,13616,58,58). No prior
claim existed on this class (from-scratch start under
`research/claims/2026-12-20-1150z-13616-battery-claim.md`,
pushed claim-before-battery, 31c7b66b). Queue state at stake:
9274/34796/6271/13811/6345/14620/6439/10056/8316/12549
WIN-excluded projections (8816 winchild flag carries over) plus
26776 (WIN child 831029), 13397/22886/33576/34217/25487+26776
COMPLETE, 9330 (1100z takeover) / 11735 (0955z session) / 11905
(1040z session) in flight.

Keys: the 58 class-13616-serving rows of the published u58 worklist
(`n11-next-bracket-r6-u58-worklist-0040z-20261220`,
`output/next-bracket-children-r6-u58.csv`; worklist priorities
27..3421), extracted in priority order with the s5_index as key id.
Machine-checked at staging: 0 duplicate keys, 0 1500z winchild
keys. Mean legal 100.6 (min 80, max 109).

**Dual-service disclosure**: 1 of the 58 keys serves 2 classes
each - 410455 (11905+13616, priority 27, legal 96). 11905 is IN
FLIGHT (1040z session, which already published this key LOSS(2)
two-impl @15M at its ck1 f4d89289); measuring it here is an
independent re-measurement (append-only, separate kit) that
cross-checks the in-flight battery and disturbs nothing.
**Cross-session node-exactness observed for 410455**: this
session's gate rows (result 2, nodes 6,695,435, 4/4 node-exact)
and third A/B rows (7,808,173/4,196,259, ttOverwrites=3,614,362,
pair-identical) match the 1040z session's published raw rows
node-for-node (only wall times differ).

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
  published 11905 kit (1040z) lineage and sha-verified at staging
  (byte-exact against the lane pins).
- Resume-safe: per-key done markers + append-only raw transcripts,
  skip-grep per pass, maxpar=1. Background slices via
  setsid+nohup with a wall budget; state survives across slices.

## Layout

- `scripts/measure_13616.sh` - driver (gate/battery/third/k18cal,
  resume-safe, STOP_AT_WIN=1)
- `scripts/build_verdict_13616.py` - verdict CSV builder from raw
  transcripts (deterministic; md5-checked across rebuilds)
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `input/keys-13616.txt` - 58 keys (s5_index key legal), priority
  order
- `input/k18.csv` - k18cal probe rows
- `input/gate-<kid>.csv` - per-key gate probe rows
- `output/raw/` - append-only transcripts (raw-gate-passes.txt,
  raw-third.txt, raw-k18cal-gate.txt, raw-k18cal-third.txt),
  per-key done markers, legal probes
- `output/costchild-verdict-13616.csv` - verdict CSV (published at
  closure or halt; columns row,key,legal,cap,verdict,nodes,
  third_verdict,third_nodes,third_cap,third_pair)

## Status

**COMPLETE 13/58 STOP_AT_WIN** (single 2732 s detached slice,
zero kills). Key 319774 (priority 1540,
`1152925919833227296:262144`, legal 80) resolved **WIN(1)
two-impl @15M**: gate 4/4 fresh-cold passes node-exact result 1
nodes 5,330,885; third A/B pair node-identical WIN 6,232,952 /
3,471,439 (ttOverwrites=2,055,813) -> STOP_AT_WIN halt at
12:39:29Z. **Class 13616 has a WIN cost child -> under ifadopted_r6
plus measurement adoption it is a WIN-excluded projection (same
shape as 26776 via child 831029). Not a class-level closure;
adjudication is the chain owner's only.**

The other 12 measured keys are all LOSS(2) two-impl @15M, except
469061 (third-INDET at the 15M gate cap -> mechanical A30/B30
escalation @30M, resolved LOSS(2) pair-identical, nodes
15,685,070 / 8,000,910). Verdict CSV: 13 rows, 0 gate==third
mismatches, 0 pair mismatches, 0 legal mismatches; builder
deterministic (md5 b671bfaf581d35d0bcbb6717ea02a916, 2 runs
byte-identical). k18cal brackets: START PASS (gate 2 passes
`88,0,15000000,2,2794769` node-exact, third
`third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792) and
END PASS (run manually at the halt per the known stop-exit gap;
gate pp3/pp4 same pin node-exact, third2 same pin
ttOverwrites=66792). The remaining 45 keys stay unmeasured
(adoption-pending queue items under the frozen r6 projection).
See the session log and the MANIFEST-sha256 for content digests.
