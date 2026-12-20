# n11 class-6345 battery (0600z third task, 2026-12-20): direct df-pn
# measurement of the 58 unknown cost children of class 6345 - viable_rank
# 55 under ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item
# after the 6271 WIN-excluded projection (0600z second task) - long-lane,
# HALTED at first WIN (key 2 of 58)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "6345 excluded_now" (and, via the dual key, "14620 excluded_now")
  would be PROJECTIONS conditional on measurement adoption, not
  class-level closures.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 6345: viable_rank 55, unknown_now 58, u58 band (groups_served
3), per the published u58 worklist kit (0040z,
`n11-next-bracket-r6-u58-worklist-0040z-20261220`, per-class-summary
row 55,6345,58,58,unknown,unknown,0,3). Claimed by this session under
`research/claims/2026-12-20-0600z-6345-battery-claim.md` (commit
0f3d7aa4; verified at stake time: no prior n11-6345 experiment dir,
raw, or battery claim on main).

Keys: the 58 class-6345-serving rows of
`output/next-bracket-children-r6-u58.csv` (worklist priorities
5..3397). **Dual-service disclosure**: 2 of the 58 keys serve 2
classes each - 222318 (6345+13248, u57 side measured per the
worklist), 144838 (6345+14620, both u58 unmeasured at stake time).
The other 56 keys are class-exclusive. Machine-checked at staging:
0 duplicate keys, 0 1500z winchild keys. Mean legal 94.9 (min 80,
max 104).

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
  measurement (same staged copies as the 34796/6271 batteries this
  session).
- Stop-exit gap disclosure: key 200350 was already launched in flight
  when the STOP_FIRST_WIN marker for 144838 was written, so it ran to
  completion (LOSS(2) two-impl @15M) after the halt trigger. Same
  known gap as the 9274/34796/6271 halts; disclosed rather than
  hidden.

## Environment-reset recovery (disclosed, 0300z lane lesson)

The sandbox environment reset at ~07:03Z, after the first k18cal
START bracket and the first measurement of 222318 (LOSS(2) @15M)
but before any publication. The tree was re-staged from the
surviving local 34796 kit copies (sha-verified), the k18cal START
bracket was re-run (PASS, both pins node-exact, same values), and
222318 was re-measured deterministically: identical verdict LOSS(2)
@15M, identical node count @2,233,493 (engine determinism across an
environment reset, consistent with the 0300z session's cross-reset
determinism observation). The pre-reset slice's second in-flight key
(144838) had not started before the reset; no other state existed.
All published raw in this kit is post-reset.

## Status (HALTED at first WIN - 3/58 measured, 1 WIN child at key 2)

- k18cal START bracket (post-reset re-run): PASS (both pins
  node-exact). k18cal END bracket: PASS (both pins node-exact).
- 3 keys measured (verdict CSV 3 rows, 0 gate==third verdict
  mismatches, 0 pair mismatches, 0 legal mismatches; builder
  deterministic md5 cf8ef429bf0eb4c667eba202b03ceb8b twice):
  - 222318 LOSS(2) two-impl @15M (priority 5, dual-service
    6345+13248): gate 4/4 @2,233,493; third pair-identical
    @2,524,596.
  - **144838 WIN(1) two-impl @15M (priority 20, dual-service
    6345+14620)**: gate 4/4 WIN(1) node-exact @11,967,237; third A/B
    pair WIN(1) node-identical @14,229,945 (7,491,270),
    ttOverwrites=10,035,641. **Second key of the battery ->
    STOP_AT_WIN halt at 3/58.**
  - 200350 LOSS(2) two-impl @15M (priority 7, class-exclusive,
    in-flight at halt; see the stop-exit gap disclosure): gate 4/4
    @3,140,165; third pair-identical @3,610,563.
- **Class 6345 WIN-excluded projection**: under measurement adoption
  (adoption-pending, chain owner's adjudication only), class 6345 has
  a WIN cost child. **Dual-key propagation: 144838 also serves class
  14620 (viable_rank 62, u58 band), so the same WIN(1) two-impl row
  gives class 14620 a WIN cost child under the same adoption
  condition - 14620 WIN-excluded projection as well, from a single
  measurement.** Neither is a class-level closure and neither is a
  verdict consumption.
- Remaining 55 keys unmeasured; the battery is halted, not complete.
  Resumption would need a fresh claim (the stop marker is part of the
  published state).

## Files

- `scripts/measure_one_6345.sh`, `scripts/parallel_slice_6345.sh`,
  `scripts/merge_raw_6345.sh`, `scripts/build_verdict_6345.py` --
  per-key driver / slice launcher / raw merge / verdict builder
  (adapted from the lane-standard 9330/34796 scripts).
- `scripts/jsreplay.js`, `scripts/third_impl.js` -- pinned engines
  (sha256 in MANIFEST, identical to all prior batteries).
- `input/keys-6345.txt` -- 58 keys in published priority order.
- `input/k18.csv` -- k18cal pin input.
- `input/gate-<kid>.csv` -- per-key gate replay inputs (3 measured
  keys).
- `output/costchild-verdict-6345.csv` -- 3-row verdict CSV.
- `output/raw/` -- append-only ground truth: per-key
  gate/third/legal/done files, k18cal bracket raw, merged
  raw-gate-passes.txt / raw-third.txt, stop-first-win.txt.

## Reproduce

Stage the engines (sha-verified), then:

```sh
python3 scripts/build_verdict_6345.py   # rebuild + check verdict CSV
bash scripts/merge_raw_6345.sh          # rebuild shared raw files
```
