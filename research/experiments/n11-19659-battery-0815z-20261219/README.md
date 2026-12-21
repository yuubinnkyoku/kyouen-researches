# n11 class-19659 battery (0815z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 19659 - viable_rank 29 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 12359
(0648z, WIN-excluded) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "19659 excluded_now" is a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 19659: viable_rank 29 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57,
groups_served 4. Keys: the 57 class-19659 rows of
`next-bracket-children-r6-u57.csv` (priorities 45..2615), **all
serves_count 1** (class-exclusive; no dual-service keys, no 1500z
winchild key). Machine cross-checked at staging: staged
`input/keys-19659.txt` matches the 57 CSV rows exactly in priority
order; 0 key-level overlap against the published u56 worklist and every
other u57 row.

Claim pushed before the battery:
`research/claims/2026-12-19-0815z-19659-battery-claim.md` (commit
ecc2cf9b).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after the battery; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  START and END brackets: both PASS (all pins byte-exact; END run
  manually at halt - the known 2315z/2330z stop-exit gap).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at the
  gate's resolving cap -> A30/B30 escalation @30M (mechanized).
- STOP_AT_WIN=1 only. Engines: same pins as all prior batteries
  (jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...), staged
  from the 0315z 13080 kit lineage, sha-verified in-session.

## Status (COMPLETE - battery halted 3/57 at stop-at-first-WIN)

- **3/57 keys measured: 2 LOSS(2) + 1 WIN(1), all two-impl** (verdict
  CSV 3 rows, 0 gate==third mismatches, 0 pair mismatches):
  - 655210 (`1152921504606847232:196640`, legal 104): LOSS(2), gate
    4/4 @8,975,120 @15M, third A/B @10,710,315
    (ttOverwrites=6,516,011).
  - 655211 (`1152921504606847488:196640`, legal 95): LOSS(2), gate 4/4
    @13,102,227 @15M, third A/B INDET (runlimit:cap, pair-identical)
    -> A30/B30 @30M both LOSS(2) @15,184,456 (mechanized escalation).
  - **WIN child 655216** (`1152921504606848000:196640`, legal 90,
    worklist priority 47): gate 4/4 fresh-cold node-exact WIN(1)
    @3,285,055 @15M; third A/B pair-identical WIN(1) @3,791,610, clean
    (ttOverwrites=215,381). 3rd key measured; stop-at-first-WIN armed
    halt (`output/raw/stop-first-win.txt`).
- **Projection (adoption-pending)**: under measurement adoption, class
  19659 is excluded_now (a WIN cost child exists). NOT a class-level
  closure; chain-owner adjudicates. The remaining 54 keys are all
  serves_count 1 (class-exclusive), no frontier value for other
  classes.
- Observation (cohort-scoped, no guarantee): all 3 measured keys share
  hi=196640 with lo=...47232/...7488/...8000; the WIN child is the
  cheapest of the three (3.3M gate nodes vs 9.0M/13.1M for the LOSS
  siblings).

## Files

- `scripts/measure_19659.sh` - driver (13080-lineage template, class id
  replaced; K19659 markers, NKEYS=57).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict.py` - verdict CSV builder.
- `input/keys-19659.txt` - the 57 keys in worklist priority order.
- `input/k18.csv`, `input/gate-*.csv` - driver-written inputs.
- `output/costchild-verdict-19659.csv` - verdict CSV (3 rows).
- `output/raw/` - append-only raw transcripts (gate passes, third runs,
  legal probes, done markers, stop marker, k18cal brackets).

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_19659.sh [budget_seconds]
```
