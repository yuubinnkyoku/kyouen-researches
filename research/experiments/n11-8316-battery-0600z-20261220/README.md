# n11 class-8316 battery (0600z fifth task, 2026-12-20): direct df-pn
# measurement of the 58 unknown cost children of class 8316 - viable_rank
# 57 under ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item
# after the 6439 WIN-excluded projection (0600z fourth task) - long-lane,
# HALTED at first WIN (key 2 of 58; a second in-flight WIN completed)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "8316 excluded_now" would be a PROJECTION conditional on
  measurement adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 8316: viable_rank 57, unknown_now 58, u58 band (groups_served
3, dual-hub), per the published u58 worklist kit (0040z,
`n11-next-bracket-r6-u58-worklist-0040z-20261220`, per-class-summary
row 57,8316,58,58,unknown,unknown,0,3). Claimed by this session under
`research/claims/2026-12-20-0600z-8316-battery-claim.md` (commit
3b290c1f; verified at stake time: no prior n11-8316 experiment dir,
raw, or battery claim on main).

Keys: the 58 class-8316-serving rows of
`output/next-bracket-children-r6-u58.csv` (worklist priorities
8..3690). **Dual-service disclosure (8316 is a dual-hub)**: 4 of the
58 keys serve 2 classes each - 251002 (8316+13811), 83363
(1924+8316), 195904 (5231+8316), 221301 (6271+8316). The other 54
keys are class-exclusive. Machine-checked at staging: 0 duplicate
keys, 0 1500z winchild keys. Mean legal 94.0 (min 76, max 104).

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
  measurement (same staged copies as the 34796/6271/6345/6439
  batteries this session).
- Stop-exit gap disclosure: key 195904 was already launched in flight
  when the STOP_FIRST_WIN marker for 83363 was written, so it ran to
  completion - and itself resolved WIN(1) two-impl @15M, adding a
  second STOP_FIRST_WIN line to the marker file. Both WIN children
  are published; the battery is halted at 3/58.

## Status (HALTED at first WIN - 3/58 measured, 2 WIN children)

- k18cal START bracket: PASS (both pins node-exact) into
  `output/raw/raw-k18cal-gate.txt` / `raw-k18cal-third.txt`, run
  BEFORE the first key. k18cal END bracket: PASS (both pins
  node-exact).
- 3 keys measured (verdict CSV 3 rows, 0 gate==third verdict
  mismatches, 0 pair mismatches, 0 legal mismatches; builder
  deterministic md5 bf26e11481412630d754a20ffb1b89b8 twice):
  - 251002 LOSS(2) two-impl @15M (priority 8, dual-service
    8316+13811): gate 4/4 @1,949,894; third pair-identical
    @2,185,651.
  - **83363 WIN(1) two-impl @30M (priority 9, dual-service
    1924+8316)**: gate 4/4 INDET @15M (cap) -> 30M battery b1-b4 all
    WIN(1) node-exact @18,401,720; third A/B pair WIN(1)
    node-identical @21,638,643 (12,010,120), ttOverwrites=17,444,339.
    **First WIN -> STOP_AT_WIN halt.**
  - **195904 WIN(1) two-impl @15M (priority 23, dual-service
    5231+8316, in-flight at halt)**: gate 4/4 WIN(1) node-exact
    @2,938,150; third A/B pair WIN(1) node-identical @3,366,401
    (1,903,008), ttOverwrites=91,145. Second WIN child.
- **Class 8316 WIN-excluded projection**: under measurement adoption
  (adoption-pending, chain owner's adjudication only), class 8316 has
  (two) WIN cost children.
- **Cross-battery determinism confirmation (notable)**: the published
  class-1924 battery (0500z, 2026-12-19,
  `n11-1924-battery-0500z-20261219`) already measured 83363 as its
  WIN child with the verdict row
  `83363,...,30000000,1,18401720,1,21638643,30000000,identical` -
  **this session's independent re-measurement reproduces that row
  field-for-field (same verdict, same gate/third node counts, same
  cap, same pair status), a cross-session, cross-day,
  cross-environment-reset determinism confirmation of the pinned
  engines.** No WIN/LOSS conflict. Likewise 195904's WIN is consistent
  with (and additional to) the published class-5231 battery's WIN
  child 188330 (1000z, 2026-12-19), so classes 1924 and 5231 were
  already WIN-excluded under their own measurements; the rows here
  are independent two-impl confirmations, not new exclusions for
  them.
- Remaining 55 keys unmeasured; the battery is halted, not complete.
  Resumption would need a fresh claim (the stop markers are part of
  the published state).

## Files

- `scripts/measure_one_8316.sh`, `scripts/parallel_slice_8316.sh`,
  `scripts/merge_raw_8316.sh`, `scripts/build_verdict_8316.py` --
  per-key driver / slice launcher / raw merge / verdict builder
  (adapted from the lane-standard 9330/34796 scripts).
- `scripts/jsreplay.js`, `scripts/third_impl.js` -- pinned engines
  (sha256 in MANIFEST, identical to all prior batteries).
- `input/keys-8316.txt` -- 58 keys in published priority order.
- `input/k18.csv` -- k18cal pin input.
- `input/gate-<kid>.csv` -- per-key gate replay inputs (3 measured
  keys).
- `output/costchild-verdict-8316.csv` -- 3-row verdict CSV.
- `output/raw/` -- append-only ground truth: per-key
  gate/third/legal/done files, k18cal bracket raw, merged
  raw-gate-passes.txt / raw-third.txt, stop-first-win.txt (2 lines).

## Reproduce

Stage the engines (sha-verified), then:

```sh
python3 scripts/build_verdict_8316.py   # rebuild + check verdict CSV
bash scripts/merge_raw_8316.sh           # rebuild shared raw files
```
