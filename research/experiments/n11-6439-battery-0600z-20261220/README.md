# n11 class-6439 battery (0600z fourth task, 2026-12-20): direct df-pn
# measurement of the 58 unknown cost children of class 6439 - viable_rank
# 56 under ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item
# after the 6345 WIN-excluded projection (0600z third task) - long-lane,
# HALTED at first WIN (key 1 of 58)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "6439 excluded_now" (and, via the dual key, "10056 excluded_now")
  would be PROJECTIONS conditional on measurement adoption, not
  class-level closures.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 6439: viable_rank 56, unknown_now 58, u58 band (groups_served
3), per the published u58 worklist kit (0040z,
`n11-next-bracket-r6-u58-worklist-0040z-20261220`, per-class-summary
row 56,6439,58,58,unknown,unknown,0,3). Claimed by this session under
`research/claims/2026-12-20-0600z-6439-battery-claim.md` (commit
9f8dede3; verified at stake time: no prior n11-6439 experiment dir,
raw, or battery claim on main).

Keys: the 58 class-6439-serving rows of
`output/next-bracket-children-r6-u58.csv` (worklist priorities
3..3390). **Dual-service disclosure**: 1 of the 58 keys serves 2
classes - 223358 (6439+10056, u57 side measured per the worklist).
The other 57 keys are class-exclusive. Machine-checked at staging:
0 duplicate keys, 0 1500z winchild keys. Mean legal 96.7 (min 76,
max 104).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792). The
  START bracket was run BEFORE the first key; the END bracket was run
  manually at the stop-at-first-win halt.
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at
  the gate's resolving cap -> A30/B30 escalation @30M (mechanized
  in-driver).
- STOP_AT_WIN=1 only. Engines: same pins as all prior batteries
  (jsreplay.js 845856175d3c793a..., third_impl.js 08ea958ff59c3234...),
  staged from the published 9330 kit (0520z), sha-verified before any
  measurement (same staged copies as the 34796/6271/6345 batteries
  this session).
- No stop-exit gap this time: the halt fired at key 1 with no other
  worker in flight (the slice call was tool-cap-killed at the halt
  boundary; the done marker and stop marker both landed before the
  kill).

## Status (HALTED at first WIN - 1/58 measured, 1 WIN child at key 1)

- k18cal START bracket: PASS (both pins node-exact) into
  `output/raw/raw-k18cal-gate.txt` / `raw-k18cal-third.txt`, run
  BEFORE the first key. k18cal END bracket: PASS (both pins
  node-exact).
- 1 key measured (verdict CSV 1 row, 0 gate==third verdict
  mismatches, 0 pair mismatches, 0 legal mismatches):
  - **223358 WIN(1) two-impl @15M (worklist priority 3, dual-service
    6439+10056)**: gate 4/4 WIN(1) node-exact @5,843,954; third A/B
    pair WIN(1) node-identical @6,817,328 (3,879,495),
    ttOverwrites=2,627,791. **First key of the battery ->
    STOP_AT_WIN halt at 1/58.**
- **Class 6439 WIN-excluded projection**: under measurement adoption
  (adoption-pending, chain owner's adjudication only), class 6439 has
  a WIN cost child. **Dual-key propagation: 223358 also serves class
  10056 (u57 band, viable_rank 3 in the u57 worklist), so the same
  WIN(1) two-impl row gives class 10056 a WIN cost child under the
  same adoption condition - 10056 WIN-excluded projection as well,
  from a single measurement.** Neither is a class-level closure and
  neither is a verdict consumption.
- Remaining 57 keys unmeasured; the battery is halted, not complete.
  Resumption would need a fresh claim (the stop marker is part of the
  published state).

## Files

- `scripts/measure_one_6439.sh`, `scripts/parallel_slice_6439.sh`,
  `scripts/merge_raw_6439.sh`, `scripts/build_verdict_6439.py` --
  per-key driver / slice launcher / raw merge / verdict builder
  (adapted from the lane-standard 9330/34796 scripts).
- `scripts/jsreplay.js`, `scripts/third_impl.js` -- pinned engines
  (sha256 in MANIFEST, identical to all prior batteries).
- `input/keys-6439.txt` -- 58 keys in published priority order.
- `input/k18.csv` -- k18cal pin input.
- `input/gate-223358.csv` -- per-key gate replay input (1 measured
  key).
- `output/costchild-verdict-6439.csv` -- 1-row verdict CSV.
- `output/raw/` -- append-only ground truth: per-key
  gate/third/legal/done files, k18cal bracket raw, merged
  raw-gate-passes.txt / raw-third.txt, stop-first-win.txt.

## Reproduce

Stage the engines (sha-verified), then:

```sh
python3 scripts/build_verdict_6439.py   # rebuild + check verdict CSV
bash scripts/merge_raw_6439.sh          # rebuild shared raw files
```
