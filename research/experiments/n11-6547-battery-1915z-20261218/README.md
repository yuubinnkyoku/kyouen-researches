# n11 class-6547 battery (1915z + 2230z resume, 2026-12-18/19) - closure
published 1600z 2026-12-19: WIN child 224751 found unpublished in the
published raw, independently re-verified (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "6547 excluded_now" is a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 6547: viable_rank 8 under ifadopted_r6/r6w, unknown_now 56,
groups_served 4 (u56 worklist kit `n11-next-bracket-r6-worklist-1700z-
20261218`). Keys: the 55 remaining unknown cost children (the 56th
key, dual-service 116023, was measured LOSS(2) two-impl by the 1745z
session and is banked outside this kit). All 55 are 6547-exclusive
(serves_count 1), priorities 297..~1200, mean legal 98.1 (min 86, max
105). Claims: 1915z (commit 818efc4d), 2230z resume.

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded).
- Engines: same pins as all prior batteries (jsreplay.js
  845856175d3c793a..., third_impl.js 08ea958ff59c3234...).

## Status (COMPLETE - 49/55 measured: 48 LOSS(2) + 1 WIN(1), both
two-impl; closure published by the 1600z session)

- History: the 1915z session banked 23/55 (all LOSS); the 2230z
  resume session banked 26 more, ending 00:21:42Z 2026-12-19 right
  after key 49 (224751). That key is a WIN child; the session ended
  without a closure and every later claim carried 6547 as
  "in-flight". The 1600z session found it by re-parsing the published
  raw (see the 1600z closure claim), re-verified it independently, and
  publishes this closure. No further 6547 battery is needed under
  measurement adoption (stop-at-first-WIN; the remaining 6 keys
  119501/224747/224748/224749/224750/224769 are serves_count 1
  class-exclusive, no frontier value).
- **WIN child 224751** (`1441151880758558721:70368744177666`, legal
  88, keys-file position 49/55): gate 4/4 fresh-cold node-exact
  WIN(1) @5,438,390 nodes @15M cap; third A/B pair-identical WIN(1)
  @6,315,907 clean (ttOverwrites=2,131,306). Independent 1600z
  re-verification: gate rv1 fresh-cold node-exact (result 1, nodes
  5,438,390); third rvA/rvB node-exact pair-identical vs the
  published A/B rows on all fields except wallS
  (`output/raw/raw-reverify-1600z.txt`).
- 48 LOSS(2) two-impl keys, zero 30M escalations, zero INDET.
- k18cal brackets: START (1915z) PASS, resume (2230z) PASS, END
  (1600z, manual at closure - the 1915z driver runs END only at
  55/55 done) PASS; all pins byte-exact
  (`output/raw/raw-k18cal-gate.txt`, `raw-k18cal-resume-2230z.txt`,
  `raw-k18cal-end-1600z.txt`).
- Verdict CSV: `output/costchild-verdict-6547.csv` (49 rows, 0
  gate==third mismatches, 0 pair mismatches; builder
  `scripts/build_verdict.py` run twice byte-identical, sha256
  900d34ef0cca532e24bc6d2ee6b643568c50221d665bf6376e73e1bc600edce5).
- Cross-kit audit (1600z, read-only): no other unnoticed WIN child in
  any published battery raw on main (3392/9211/17061/1924/11598/
  13248/12249/13469/26060/28120/34513); the 1924 (83363) and 11598
  (404247) WINs are already closed in their own claims; all
  INDET-at-15M keys elsewhere were properly 30M-escalated LOSS(2)
  two-impl.
- **Projection (adoption-pending)**: under measurement adoption,
  class 6547 is excluded_now (WIN cost child 224751). NOT a
  class-level closure; chain-owner adjudicates.

## Files

- `scripts/measure_6547.sh` - driver (1915z; per-key done markers,
  append-only raw transcripts, foreground slices with a wall budget).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict.py` - verdict CSV builder (added 1600z,
  lane convention).
- `input/keys-6547.txt` - the 55 keys in worklist priority order.
- `input/k18.csv`, `input/gate-*.csv` - driver-written inputs.
- `output/costchild-verdict-6547.csv` - verdict CSV (49 rows).
- `output/raw/` - append-only raw transcripts (incl. the 1600z
  `raw-k18cal-end-1600z.txt` and `raw-reverify-1600z.txt`).

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_6547.sh [budget_seconds]
python3 scripts/build_verdict.py
```
