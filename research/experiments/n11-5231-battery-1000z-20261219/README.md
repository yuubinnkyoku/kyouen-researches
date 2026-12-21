# n11 class-5231 battery (1000z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 5231 - viable_rank 35 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 4763
(0920z, in flight) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "5231 excluded_now" is a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 5231: viable_rank 35 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57.
Keys: the 57 class-5231 rows of
`next-bracket-children-r6-u57.csv` (priorities 1641..2786), **all
serves_count 1** (class-exclusive; no dual-service keys, no 1500z
winchild key). Machine cross-checked at staging: staged
`input/keys-5231.txt` matches the 57 CSV rows exactly in priority
order (orderExact verification in-session: staged rows == CSV rows on
s5_index/key/legal, 57/57); 0 key-level overlap against every other
u57 row (the 57 keys serve only 5231, so no in-flight battery can
touch them). Mean legal 93.9 (min 78, max 104).

Claim pushed before the battery:
`research/claims/2026-12-19-1000z-5231-battery-claim.md` (commit
2d4f9e04).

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
  from the published 0648z 12359 kit lineage, sha-verified in-session
  (both pins byte-exact before any measurement).

## Status (COMPLETE - battery halted 22/57 at stop-at-first-WIN)

- **22/57 keys measured: 21 LOSS(2) + 1 WIN(1), all two-impl**
  (verdict CSV 22 rows, 0 gate==third mismatches, 0 pair mismatches):
  - **WIN child 188330** (`1153485158934904832:0`, legal 86,
    worklist priority 1662, the 22nd key of the class in priority
    order): gate 4/4 fresh-cold INDET @15M (all four passes
    node-exact result 0 @15,000,000) -> 30M battery 4/4 fresh-cold
    node-exact WIN(1) @17,669,528; third A/B pair-identical WIN(1)
    @20,792,221, clean (ttOverwrites=16,597,917).
    Stop-at-first-WIN armed halt (`output/raw/stop-first-win.txt`).
  - 21 LOSS keys, all two-impl at the 15M resolving cap (gate 4/4
    node-exact + third A/B pair-identical); most expensive LOSS
    169898 @11,331,978 gate / 13,344,834 third nodes; cheapest 160121
    @2,917,548 / 3,354,433.
- **Projection (adoption-pending)**: under measurement adoption, class
  5231 is excluded_now (a WIN cost child exists). NOT a class-level
  closure; chain-owner adjudicates. The remaining 35 keys are all
  serves_count 1 (class-exclusive), no frontier value for other
  classes.
- Environment note: one transient Koyeb remote failure mid-battery
  (between checkpoints 2 and 3, during key 176814's third runs); the
  work dir survived intact and the driver resumed from per-pass skip
  markers with zero re-measurement (third A/B for 176814 re-run once
  from the pass-level skip point, node-exact).
- Cohort observation (no guarantee): unlike 32858/34545 (first-key WIN),
  5231's WIN child appears only at the 22nd measured key (priority
  1662 of 1641..2786); the 21-key LOSS prefix is the longest so far in
  the u57 band (cf. 11602's 13-key prefix in the u56 band). The WIN
  key needed the 30M escalation (15M 4/4 INDET).

## Files

- `scripts/measure_5231.sh` - driver (12359-lineage template, class id
  and header replaced; K5231 markers, NKEYS=57).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict.py` - verdict CSV builder.
- `input/keys-5231.txt` - the 57 keys in worklist priority order.
- `input/k18.csv`, `input/gate-*.csv` - driver-written inputs.
- `output/costchild-verdict-5231.csv` - verdict CSV (22 rows).
- `output/raw/` - append-only raw transcripts.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_5231.sh [budget_seconds]
```
