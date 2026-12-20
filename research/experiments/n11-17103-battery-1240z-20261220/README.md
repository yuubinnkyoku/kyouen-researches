# n11 class-17103 battery (1240z, 2026-12-20): direct df-pn
measurement of the 58 unknown cost children of class 17103 -
viable_rank 63 under ifadopted_r6, the next unclaimed r6
fail-closed queue item (from-scratch start, no prior claim)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- Any "17103 excluded_now" reading is a PROJECTION conditional on
  measurement adoption (WIN child found), not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 17103: viable_rank 63, unknown_now 58, u58 band,
groups_served 3 (per-class-summary row 63,17103,58,58). No prior
claim existed on this class (from-scratch start under
`research/claims/2026-12-20-1240z-17103-battery-claim.md`,
pushed claim-before-battery). Queue state at stake:
9274/34796/6271/13811/6345/14620/6439/10056/8316/12549
WIN-excluded projections (8816 winchild flag carries over; ranks
61=13811 and 62=14620 are inside that list) plus 26776 (WIN child
831029), 13397/22886/33576/34217/25487+26776 COMPLETE,
9330 (1100z takeover) / 11735 (0955z session) / 11905 (1040z
session) / 13616 (1150z session) in flight.

Keys: the 58 class-17103-serving rows of the published u58 worklist
(`n11-next-bracket-r6-u58-worklist-0040z-20261220`,
`output/next-bracket-children-r6-u58.csv`; worklist priorities
1577..3424), extracted in priority order with the s5_index as key
id. Machine-checked at staging: 0 duplicate keys, 0 1500z winchild
keys, 0 dual-service keys (all serves_count=1). Mean legal 98.7
(min 86, max 105).

**Dual-service disclosure: none.** No key of this battery serves
another class, so it overlaps no in-flight kit.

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
  published 13616 kit (1150z) lineage and sha-verified at staging
  (byte-exact against the lane pins).
- Resume-safe: per-key done markers + append-only raw transcripts,
  skip-grep per pass, maxpar=1. Background slices via
  setsid+nohup with a wall budget; state survives across slices.
- **1240z manual third escalation (disclosed)**: when the gate
  resolves at 30M (capres=30M) and the third pair is INDET
  (runlimit:cap) at 30M, the driver's mechanical A30/B30 branch
  re-runs the same 30M cap (a no-op escalation). For the STOP_AT_WIN
  key 507785 the third needed 30,323,735 nodes > 30M, so a manual
  A60/B60 pair at 60M was run after the halt (rows
  `507785,60000000,A60/B60` in raw-third.txt) and resolved WIN(1)
  pair-identical, giving the two-impl WIN confirmation. The verdict
  builder was extended mechanically to pick up A60/B60 when A30/B30
  is also INDET (note third-INDET-at-30M-escalated-60M-manual).

## Layout

- `scripts/measure_17103.sh` - driver (gate/battery/third/k18cal,
  resume-safe, STOP_AT_WIN=1)
- `scripts/build_verdict_17103.py` - verdict CSV builder from raw
  transcripts (deterministic; md5-checked across rebuilds)
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `input/keys-17103.txt` - 58 keys (s5_index key legal), priority
  order
- `input/k18.csv` - k18cal probe rows
- `input/gate-<kid>.csv` - per-key gate probe rows
- `output/raw/` - append-only transcripts (raw-gate-passes.txt,
  raw-third.txt, raw-k18cal-gate.txt, raw-k18cal-third.txt),
  per-key done markers, legal probes
- `output/costchild-verdict-17103.csv` - verdict CSV (published at
  closure or halt; columns row,key,legal,cap,verdict,nodes,
  third_verdict,third_nodes,third_cap,third_pair)

## Status

**COMPLETE 5/58 STOP_AT_WIN** (closure at the first fully-resolved
WIN, as claimed): class 17103 is a **WIN-excluded projection under
ifadopted_r6** via WIN child **507785 two-impl** (gate 4/4 WIN(1)
node-exact @30M, nodes 25,229,113; third A60/B60 @60M
pair-identical WIN(1), nodes 30,323,735; A/B/A30/B30 @30M all
runlimit:cap INDET). The other 4 measured keys (511504/550156 @15M
both engines, 536466/557161 gate @15M + third A30/B30 @30M
pair-identical) are all LOSS(2) two-impl. k18cal START and END
brackets both PASS (pins node-exact). Verdict CSV: 5 rows, 0
gate==third verdict mismatches, 0 pair mismatches, builder
deterministic (md5 b52cd66c across rebuilds).

This is a projection conditional on measurement adoption, NOT a
class-level closure; WIN/LOSS adjudication is the chain owner's
only. The 53 unmeasured keys remain unknown_now under the same
projection convention as the other WIN-excluded classes (26776
precedent).
