# n11 class-6271 battery (0600z second task, 2026-12-20): direct df-pn
# measurement of the 58 unknown cost children of class 6271 - viable_rank
# 54 under ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item
# after the 34796 WIN-excluded projection (0600z) - long-lane, HALTED at
# first WIN (key 1 of 58)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "6271 excluded_now" (and, via the dual key, "13811 excluded_now")
  would be PROJECTIONS conditional on measurement adoption, not
  class-level closures.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 6271: viable_rank 54, unknown_now 58, u58 band (groups_served
3, dual-hub), per the published u58 worklist kit (0040z,
`n11-next-bracket-r6-u58-worklist-0040z-20261220`, per-class-summary
row 54,6271,58,58,unknown,unknown,0,3). Claimed by this session under
`research/claims/2026-12-20-0600z-6271-battery-claim.md` (commit
b8cc6a7c; verified at stake time: no prior n11-6271 experiment dir,
raw, or battery claim on main).

Keys: the 58 class-6271-serving rows of
`output/next-bracket-children-r6-u58.csv` (worklist priorities
29..3693). **Dual-service disclosure (6271 is a dual-hub)**: 4 of the
58 keys serve 2 classes each - 221274 (6271+13811), 83419
(1924+6271), 221301 (6271+8316), 195968 (5231+6271). The other 54
keys are class-exclusive. Machine-checked at staging: 0 duplicate
keys, 0 1500z winchild keys. Mean legal 95.0 (min 78, max 104).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792). The
  START bracket was run BEFORE the first key; the END bracket was run
  manually at the stop-at-first-win halt (known 2315z/2330z stop-exit
  gap).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at
  the gate's resolving cap -> A30/B30 escalation @30M (mechanized
  in-driver).
- STOP_AT_WIN=1 only. Engines: same pins as all prior batteries
  (jsreplay.js 845856175d3c793a..., third_impl.js 08ea958ff59c3234...),
  staged from the published 9330 kit (0520z), sha-verified before any
  measurement (same staged copies as the 34796 battery, same session).
- Stop-exit gap disclosure: key 83419 was already launched in flight
  when the STOP_FIRST_WIN marker for 221274 was written, so it ran to
  completion (LOSS(2) two-impl @15M) after the halt trigger. Same
  known gap as the 9274/34796 halts; disclosed rather than hidden.

## Status (HALTED at first WIN - 2/58 measured, 1 WIN child at key 1)

- k18cal START bracket: PASS (both pins node-exact) into
  `output/raw/raw-k18cal-gate.txt` / `raw-k18cal-third.txt`, run
  BEFORE the first key. k18cal END bracket: PASS (both pins
  node-exact; gate pe1 pass and thirdend run appended to the same
  k18cal raw files).
- 2 keys measured (verdict CSV 2 rows, 0 gate==third verdict
  mismatches, 0 pair mismatches, 0 legal mismatches; builder
  deterministic md5 947d8c8f88a2d4e375207ecff5c7aa70 twice):
  - **221274 WIN(1) two-impl @15M (worklist priority 29, dual-service
    6271+13811)**: gate 4/4 WIN(1) node-exact @4,794,086; third A/B
    pair WIN(1) node-identical @5,542,846 (3,110,038),
    ttOverwrites=1,400,222. **First key of the battery -> STOP_AT_WIN
    halt at 2/58.**
  - 83419 LOSS(2) two-impl @15M (priority 30, dual-service 1924+6271,
    in-flight at halt; see the stop-exit gap disclosure): gate 4/4
    @5,746,990; third pair-identical @6,574,175.
- **Class 6271 WIN-excluded projection**: under measurement adoption
  (adoption-pending, chain owner's adjudication only), class 6271 has
  a WIN cost child. **Dual-key propagation: 221274 also serves class
  13811 (viable_rank 61, u58 band), so the same WIN(1) two-impl row
  gives class 13811 a WIN cost child under the same adoption
  condition - 13811 WIN-excluded projection as well, from a single
  measurement (the worklist's measurement-order optimization fact
  realized).** Neither is a class-level closure and neither is a
  verdict consumption.
- Remaining 56 keys unmeasured; the battery is halted, not complete.
  Resumption would need a fresh claim (the stop marker is part of the
  published state).

## Files

- `scripts/measure_one_6271.sh`, `scripts/parallel_slice_6271.sh`,
  `scripts/merge_raw_6271.sh`, `scripts/build_verdict_6271.py` --
  per-key driver / slice launcher / raw merge / verdict builder
  (adapted from the lane-standard 9330/34796 scripts).
- `scripts/jsreplay.js`, `scripts/third_impl.js` -- pinned engines
  (sha256 in MANIFEST, identical to all prior batteries).
- `input/keys-6271.txt` -- 58 keys in published priority order.
- `input/k18.csv` -- k18cal pin input.
- `input/gate-<kid>.csv` -- per-key gate replay inputs (2 measured
  keys).
- `output/costchild-verdict-6271.csv` -- 2-row verdict CSV.
- `output/raw/` -- append-only ground truth: per-key
  gate/third/legal/done files, k18cal bracket raw, merged
  raw-gate-passes.txt / raw-third.txt, stop-first-win.txt.

## Reproduce

Stage the engines (sha-verified), then:

```sh
python3 scripts/build_verdict_6271.py   # rebuild + check verdict CSV
bash scripts/merge_raw_6271.sh          # rebuild shared raw files
```
