# n11 class-28604 battery (1415z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 28604 - viable_rank 47 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 22886
(1255z, claimed, in flight), 26060 (1330z, in flight) and 28120 (1345z,
claimed, in flight) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "28604 excluded_now" (and the 17061 cross-impact projection below)
  would be a PROJECTION conditional on measurement adoption, not a
  class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 28604: viable_rank 47 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57.
Keys: the 57 class-28604 rows of
`next-bracket-children-r6-u57.csv` (priorities 4..2633), **55
serves_count 1 (class-exclusive) + 2 dual-service keys: 858353
(`1152939096809672720:0`, legal 84, priority 4) serves 28120+28604
(the same dual key disclosed in the 1345z 28120 claim), and 562424
(`1170935904190070848:64`, legal 76, priority 12) serves
17061+28604** (17061 is the stalled in-flight 0015z battery, 5/56
done, no 562424 rows published - the rows here are the future
node-exact cross-check reference for that battery). No 1500z
winchild key. Machine cross-checked at staging: staged
`input/keys-28604.txt` matches the 57 CSV rows exactly in priority
order (orderExact 57/57 on s5_index/key/legal); 0 key-level overlap
against every other u57 row; 0 duplicate keys within the class.
Mean legal 93.8 (min 76, max 103).

Claim pushed before the battery:
`research/claims/2026-12-19-1415z-28604-battery-claim.md` (commit
a2e61642).

## Staging disclosure (pre-publication, no measurement impact)

`keys-28604.txt` was first staged with CRLF line endings (matching
the worklist CSV), which left a trailing `\r` on the driver's
`legal_expected` field and fired one false LEGAL_MISMATCH line on
key 858353 (derived=84, expected=84 - the mismatch was the `\r`).
Detected on the first key, fixed by converting the keys file to LF
and re-verifying orderExact 57/57 before any further measurement.
Measurements are unaffected: the gate and third inputs use the
derived legal from the third probe (84, matching the CSV). The false
log entry was removed before anything was published (this kit is the
first publication of the battery).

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
  (jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...), staged
  from the published 1215z 13995 kit (d568d2cb lineage), sha-verified
  in-session before any measurement (byte-exact).

## Status (COMPLETE - battery halted 2/57 at stop-at-first-WIN)

- k18cal brackets: START and END both PASS (gate 2 passes node-exact
  `88,0,15000000,2,2794769`; third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792; END run
  manually at halt - the known 2315z/2330z stop-exit gap).
- **2/57 keys measured: 1 LOSS(2) + 1 WIN(1), all two-impl**
  (verdict CSV 2 rows, 0 gate==third mismatches, 0 pair mismatches;
  both resolved @15M cap, no INDET escalations):
  - **WIN child 562424** (`1170935904190070848:64`, legal 76,
    worklist priority 12, position 2/57): gate 4/4 fresh-cold
    node-exact WIN(1) @1,889,167 nodes @15M cap; third A/B
    pair-identical WIN(1) @2,167,802 clean (ttOverwrites=3,205).
    Stop-at-first-WIN armed halt (`output/raw/stop-first-win.txt`).
  - **LOSS 858353** (`1152939096809672720:0`, legal 84, worklist
    priority 4, position 1/57, the 28120 dual key): gate 4/4
    fresh-cold node-exact LOSS(2) @7,661,760; third A/B
    pair-identical LOSS(2) @8,883,016 clean (ttOverwrites=4,688,733).
- **Projection (adoption-pending)**: under measurement adoption,
  class 28604 is excluded_now (a WIN cost child exists). NOT a
  class-level closure; chain-owner adjudicates.
- **Cross-impact projection (adoption-pending)**: the WIN child
  562424 is dual-service (serves 17061+28604), so class 17061 also
  takes the excluded_now projection under measurement adoption (same
  mechanism as the 1245z 15831 -> 26776 dual-service projection). The
  stalled 17061 battery (0015z, 5/56 done) has not measured 562424;
  the rows here are the node-exact cross-check reference for it. The
  other dual key 858353 measured LOSS(2): no exclusion for 28120 from
  this battery; 28120's unknown count drops to 56 under adoption.
- The remaining 55 keys are all serves_count 1 (class-exclusive), no
  frontier value for other classes.

## Files

- `scripts/measure_28604.sh` - driver (7397-lineage template, class id
  replaced + header updated; K28604 markers, NKEYS=57).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict.py` - verdict CSV builder.
- `input/keys-28604.txt` - the 57 keys in worklist priority order.
- `input/k18.csv`, `input/gate-*.csv` - driver-written inputs.
- `output/costchild-verdict-28604.csv` - verdict CSV (2 rows).
- `output/raw/` - append-only raw transcripts.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_28604.sh [budget_seconds]
```
