# n11 class-34545 battery (0900z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 34545 - viable_rank 33 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 33576
(0850z, in flight) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "34545 excluded_now" is a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 34545: viable_rank 33 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57.
Keys: the 57 class-34545 rows of
`next-bracket-children-r6-u57.csv` (priorities 233..2772), **all
serves_count 1** (class-exclusive; no dual-service keys, no 1500z
winchild key). Machine cross-checked at staging: staged
`input/keys-34545.txt` matches the 57 CSV rows exactly in priority
order (two independent extractions byte-identical); 0 key-level overlap
against every other u57 row (the 57 keys serve only 34545, so no
in-flight battery can touch them). Mean legal 93.2 (min 80, max 103).

Claim pushed before the battery:
`research/claims/2026-12-19-0900z-34545-battery-claim.md` (commit
7eb3160f).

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
  from the published 0845z 32858 kit lineage, sha-verified in-session.

## Status (COMPLETE - battery halted 1/57 at stop-at-first-WIN)

- **1/57 keys measured: 1 WIN(1), two-impl** (verdict CSV 1 row, 0
  gate==third mismatches, 0 pair mismatches):
  - **WIN child 374215** (`1152921504607375360:33554433`, legal 97,
    worklist priority 233, the top-priority key of the class): gate 4/4
    fresh-cold INDET @15M (all four passes node-exact
    result 0 @15,000,000) -> 30M battery 4/4 fresh-cold node-exact
    WIN(1) @15,263,449; third A/B pair-identical WIN(1) @18,222,777,
    clean (ttOverwrites=14,028,473). First key measured;
    stop-at-first-WIN armed halt (`output/raw/stop-first-win.txt`).
- **Projection (adoption-pending)**: under measurement adoption, class
  34545 is excluded_now (a WIN cost child exists). NOT a class-level
  closure; chain-owner adjudicates. The remaining 56 keys are all
  serves_count 1 (class-exclusive), no frontier value for other
  classes.
- Cohort observation (no guarantee): second consecutive u57-band class
  where the top-priority key resolves WIN on the very first measured
  key (cf. 32858's 943170 at priority 81); 374215 needed the 30M
  escalation (15M 4/4 INDET), unlike 32858's 15M-resolved first key.

## Files

- `scripts/measure_34545.sh` - driver (13080-lineage template, class id
  replaced; K34545 markers, NKEYS=57).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict.py` - verdict CSV builder.
- `input/keys-34545.txt` - the 57 keys in worklist priority order.
- `input/k18.csv`, `input/gate-*.csv` - driver-written inputs.
- `output/costchild-verdict-34545.csv` - verdict CSV (1 row).
- `output/raw/` - append-only raw transcripts.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_34545.sh [budget_seconds]
```
