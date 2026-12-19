# n11 class-31542 battery (0830z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 31542 - viable_rank 30 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 19659
(0815z, WIN-excluded) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "31542 excluded_now" is a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 31542: viable_rank 30 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57,
groups_served 4. Keys: the 57 class-31542 rows of
`next-bracket-children-r6-u57.csv` (priorities 49..2585), **all
serves_count 1** (class-exclusive; no dual-service keys, no 1500z
winchild key). Machine cross-checked at staging: staged
`input/keys-31542.txt` matches the 57 CSV rows exactly in priority
order; 0 key-level overlap against the published u56 worklist and every
other u57 row.

Claim pushed before the battery:
`research/claims/2026-12-19-0830z-31542-battery-claim.md` (commit
38592fa7).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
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
  - 923936 (`1152921504606847488:201359360`, legal 96): LOSS(2), gate
    4/4 @3,813,191 @15M, third A/B @4,431,244.
  - 923940 (`1152921504606848000:201359360`, legal 96): LOSS(2), gate
    4/4 @3,489,877 @15M, third A/B @4,020,205.
  - **WIN child 923944** (`1152921504607895552:201359360`, legal 90,
    worklist priority 51): gate 4/4 fresh-cold node-exact WIN(1)
    @4,463,030 @15M; third A/B pair-identical WIN(1) @5,145,768, clean
    (ttOverwrites=1,041,250). 3rd key measured; stop-at-first-WIN armed
    halt (`output/raw/stop-first-win.txt`).
- **Projection (adoption-pending)**: under measurement adoption, class
  31542 is excluded_now (a WIN cost child exists). NOT a class-level
  closure; chain-owner adjudicates. The remaining 54 keys are all
  serves_count 1 (class-exclusive), no frontier value for other
  classes.
- Cohort observation (no guarantee): all 3 measured keys share
  hi=201359360; the WIN child is the third lo sibling
  (...47488 L, ...48000 L, ...895552 W).

## Files

- `scripts/measure_31542.sh` - driver (13080-lineage template, class id
  replaced; K31542 markers, NKEYS=57).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict.py` - verdict CSV builder.
- `input/keys-31542.txt` - the 57 keys in worklist priority order.
- `input/k18.csv`, `input/gate-*.csv` - driver-written inputs.
- `output/costchild-verdict-31542.csv` - verdict CSV (3 rows).
- `output/raw/` - append-only raw transcripts.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_31542.sh [budget_seconds]
```
