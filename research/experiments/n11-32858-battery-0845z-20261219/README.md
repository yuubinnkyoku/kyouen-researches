# n11 class-32858 battery (0845z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 32858 - viable_rank 31 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 31542
(0830z, WIN-excluded) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "32858 excluded_now" is a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 32858: viable_rank 31 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57.
Keys: the 57 class-32858 rows of
`next-bracket-children-r6-u57.csv` (priorities 81..2588), **all
serves_count 1** (class-exclusive; no dual-service keys, no 1500z
winchild key). Machine cross-checked at staging: staged
`input/keys-32858.txt` matches the 57 CSV rows exactly in priority
order (two independent extractions byte-identical); 0 key-level overlap
against every other u57 row (the 57 keys serve only 32858, so no
in-flight battery can touch them).

Claim pushed before the battery:
`research/claims/2026-12-19-0845z-32858-battery-claim.md` (commit
7547394c).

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
  from the published 0830z 31542 kit lineage, sha-verified in-session.

## Status (COMPLETE - battery halted 1/57 at stop-at-first-WIN)

- **1/57 keys measured: 1 WIN(1), two-impl** (verdict CSV 1 row, 0
  gate==third mismatches, 0 pair mismatches):
  - **WIN child 943170** (`1152921504606848000:274945032192`, legal 82,
    worklist priority 81, the top-priority key of the class): gate 4/4
    fresh-cold node-exact WIN(1) @4,684,158 @15M; third A/B
    pair-identical WIN(1) @5,461,999, clean (ttOverwrites=1,317,930).
    First key measured; stop-at-first-WIN armed halt
    (`output/raw/stop-first-win.txt`).
- **Projection (adoption-pending)**: under measurement adoption, class
  32858 is excluded_now (a WIN cost child exists). NOT a class-level
  closure; chain-owner adjudicates. The remaining 56 keys are all
  serves_count 1 (class-exclusive), no frontier value for other
  classes.
- Cohort observation (no guarantee): the WIN child is the first
  u57-band top-priority key to resolve WIN on the very first measured
  key of a class battery (cf. 5343/16957/11602 first-key WINs in the
  u56 band).

## Files

- `scripts/measure_32858.sh` - driver (13080-lineage template, class id
  replaced; K32858 markers, NKEYS=57).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict.py` - verdict CSV builder.
- `input/keys-32858.txt` - the 57 keys in worklist priority order.
- `input/k18.csv`, `input/gate-*.csv` - driver-written inputs.
- `output/costchild-verdict-32858.csv` - verdict CSV (1 row).
- `output/raw/` - append-only raw transcripts.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_32858.sh [budget_seconds]
```
