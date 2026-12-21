# n11 class-34297 battery (1445z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 34297 - viable_rank 49 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 22886
(1255z), 26060 (1330z), 28120 (1345z), 28604 (1415z, COMPLETE) and 30409
(1430z, COMPLETE) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "34297 excluded_now" would be a PROJECTION conditional on
  measurement adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 34297: viable_rank 49 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57.
Keys: the 57 class-34297 rows of
`next-bracket-children-r6-u57.csv` (priorities 98..2771), **ALL 57
serves_count 1 (class-exclusive; no dual-service keys, no 1500z
winchild key)**. Machine cross-checked at staging: staged
`input/keys-34297.txt` matches the 57 CSV rows exactly in priority
order (orderExact 57/57 on s5_index/key/legal); 0 key-level overlap
against every other u57 row; 0 duplicate keys within the class.
Mean legal 92.6 (min 78, max 102). Keys file staged with LF line
endings (1415z lesson).

Claim pushed before the battery:
`research/claims/2026-12-19-1445z-34297-battery-claim.md` (commit
b221b9cf).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  START bracket: PASS (both pins byte-exact). END bracket: run
  manually at halt (known 2315z/2330z stop-exit gap) - PASS (both
  pins byte-exact).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at
  the gate's resolving cap -> A30/B30 escalation @30M (mechanized).
- STOP_AT_WIN=1 only. Engines: same pins as all prior batteries
  (jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...),
  staged from the published 1430z 30409 kit (da0587a7 lineage),
  sha-verified in-session before any measurement (byte-exact).

## Status (COMPLETE - battery halted 1/57 at stop-at-first-WIN)

- k18cal brackets: START and END both PASS (gate 2 passes node-exact
  `88,0,15000000,2,2794769`; third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792; END
  run manually at halt - the known 2315z/2330z stop-exit gap).
- **1/57 keys measured: 1 WIN(1), two-impl** (verdict CSV 1 row, 0
  gate==third mismatches, 0 pair mismatches; resolved @15M cap, no
  INDET escalation):
  - **WIN child 956778** (`1152921504606855168:8673820672`, legal
    88, worklist priority 98, position 1/57): gate 4/4 fresh-cold
    node-exact WIN(1) @5,544,847 nodes @15M cap; third A/B
    pair-identical WIN(1) @6,587,919 clean (ttOverwrites=2,399,084).
    Stop-at-first-WIN armed halt (`output/raw/stop-first-win.txt`).
    First-key WIN (the 5343/5473/11566/23426 pattern).
- **Projection (adoption-pending)**: under measurement adoption,
  class 34297 is excluded_now (a WIN cost child exists). NOT a
  class-level closure; chain-owner adjudicates. The remaining 56
  keys are all serves_count 1 (class-exclusive), no frontier value
  for other classes.

## Files

- `scripts/measure_34297.sh` - driver (7397-lineage template, class
  id replaced + header updated; K34297 markers, NKEYS=57).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict.py` - verdict CSV builder.
- `input/keys-34297.txt` - the 57 keys in worklist priority order.
- `input/k18.csv`, `input/gate-*.csv` - driver-written inputs.
- `output/costchild-verdict-34297.csv` - verdict CSV (1 row).
- `output/raw/` - append-only raw transcripts.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_34297.sh [budget_seconds]
```
