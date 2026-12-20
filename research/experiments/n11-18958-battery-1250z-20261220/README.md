# n11 class-18958 battery (1250z, 2026-12-20): direct df-pn
measurement of the 58 unknown cost children of class 18958 -
viable_rank 64 under ifadopted_r6, the next unclaimed r6
fail-closed queue item (from-scratch start, no prior claim)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- Any "18958 excluded_now" reading is a PROJECTION conditional on
  measurement adoption (WIN child found), not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 18958: viable_rank 64, unknown_now 58, u58 band,
groups_served 3 (per-class-summary row 64,18958,58,58). No prior
claim existed on this class (from-scratch start under
`research/claims/2026-12-20-1250z-18958-battery-claim.md`,
pushed claim-before-battery, 1759845a). Queue state at stake:
9274/34796/6271/13811/6345/14620/6439/10056/8316/12549
WIN-excluded projections (8816 winchild flag carries over) plus
26776 (WIN child 831029) and 13616 (WIN child 319774, 1150z
session), 13397/22886/33576/34217/25487+26776 COMPLETE, 9330
(1100z takeover) / 11735 (0955z) / 11905 (1040z) / 17103 (1240z)
in flight.

Keys: the 58 class-18958-serving rows of the published u58 worklist
(`n11-next-bracket-r6-u58-worklist-0040z-20261220`,
`output/next-bracket-children-r6-u58.csv`; worklist priorities
15..3351), extracted in priority order with the s5_index as key id.
Machine-checked at staging: 0 duplicate keys, 0 1500z winchild
keys. Mean legal 96.0 (min 82, max 105).

**Dual-service disclosure**: 2 of the 58 keys serve 2 classes each
- 633849 (18958+19659, priority 15, legal 82) and 546835
(16635+18958, priority 19, legal 82). 19659 and 16635 are u57-band
classes whose batteries are measured or in flight
(adoption-pending); measuring the 18958 side here is an
independent re-measurement (append-only, separate kit) that
disturbs no in-flight battery.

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
  skip-grep per pass, maxpar=1. Slices via setsid+nohup or
  foreground with a wall budget; state survives across slices.

## ENV-RESET DISCLOSURE (important)

A first run of this battery (12:45:36-12:48:47Z, same engine pins,
k18cal START PASS, key 633849 WIN(1) two-impl @15M with gate 4/4
node-exact 5,580,909 and third A/B pair-identical
6,439,998/3,627,437, ttOverwrites=2,254,048, STOP_AT_WIN halt at
12:48:47Z) was lost unpublished in a sandbox environment reset
before its closure push. The published raw transcripts below are
the **deterministic re-measurement in the fresh environment**
(12:52:41-12:55:57Z): gate 4/4 node-exact WIN 5,580,909, third A/B
pair-identical WIN 6,439,998/3,627,437, ttOverwrites=2,254,048,
verdict CSV md5 b18ac8a3070fe04a4024af65fb6f40eb -- **every node
count byte-identical to the lost run's recorded values**. This is a
cross-environment determinism check for a WIN verdict (cf. the
0300z env-reset re-measurement lesson, which covered LOSS
verdicts). The lost run's numbers survive in this README and in
the driver header comment as the pre-registered expectation.

## Layout

- `scripts/measure_18958.sh` - driver (gate/battery/third/k18cal,
  resume-safe, STOP_AT_WIN=1; header carries the env-reset
  disclosure)
- `scripts/build_verdict_18958.py` - verdict CSV builder from raw
  transcripts (deterministic; md5-checked across rebuilds)
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `input/keys-18958.txt` - 58 keys (s5_index key legal), priority
  order
- `input/k18.csv` - k18cal probe rows
- `input/gate-<kid>.csv` - per-key gate probe rows
- `output/raw/` - append-only transcripts (raw-gate-passes.txt,
  raw-third.txt, raw-k18cal-gate.txt, raw-k18cal-third.txt),
  per-key done markers, legal probes
- `output/costchild-verdict-18958.csv` - verdict CSV (columns
  row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,
  third_cap,third_pair)

## Status

**COMPLETE 1/58 STOP_AT_WIN** (re-measurement slice 196 s,
foreground, zero kills). The very first key in priority order,
633849 (priority 15, `1153062448270409728:0`, legal 82, the
18958+19659 dual key), resolved **WIN(1) two-impl @15M**: gate 4/4
fresh-cold passes node-exact result 1 nodes 5,580,909; third A/B
pair node-identical WIN 6,439,998 / 3,627,437
(ttOverwrites=2,254,048) -> STOP_AT_WIN halt at 12:55:57Z.
**Class 18958 has a WIN cost child -> under ifadopted_r6 plus
measurement adoption it is a WIN-excluded projection. Because the
WIN child 633849 also serves class 19659 (u57 band), the same
single measurement gives 19659 a WIN-excluded projection as well
(disclosed; 19659's own battery state is unchanged and
adjudication remains the chain owner's).**

Verdict CSV: 1 row, 0 mismatches; builder deterministic (md5
b18ac8a3070fe04a4024af65fb6f40eb, 2 runs byte-identical). k18cal
brackets: START PASS (gate 2 passes `88,0,15000000,2,2794769`
node-exact, third pin ttOverwrites=66792) and END PASS (run
manually at the halt; gate pp3/pp4 same pin node-exact, third2
same pin ttOverwrites=66792). The remaining 57 class-18958 keys
stay unmeasured (adoption-pending queue items under the frozen r6
projection). See the session log and the MANIFEST-sha256 for
content digests.
