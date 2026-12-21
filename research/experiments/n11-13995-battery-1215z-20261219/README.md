# n11 class-13995 battery (1215z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 13995 - viable_rank 40 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 13469
(1200z, claimed, in flight) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "13995 excluded_now" would be a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 13995: viable_rank 40 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57.
Keys: the 57 class-13995 rows of
`next-bracket-children-r6-u57.csv` (priorities 1801..2777), **all
serves_count 1** (class-exclusive; no dual-service keys, no 1500z
winchild key). Machine cross-checked at staging: staged
`input/keys-13995.txt` matches the 57 CSV rows exactly in priority
order (orderExact 57/57 on s5_index/key/legal); 0 key-level overlap
against every other u57 row (the 57 keys serve only 13995, so no
in-flight battery can touch them); 0 duplicate keys within the class.
Mean legal 100.6 (min 85, max 109).

Claim pushed before the battery:
`research/claims/2026-12-19-1215z-13995-battery-claim.md` (commit
0fc7dd71). The claim also records a queue-record correction: claims
from 0845z onward list 7948 as WIN-excluded, but main has no published
7948 WIN child (the 7948 battery stalled at 11/56 all LOSS, claim
unclosed); 7948 remains an OPEN battery. That observation does not
affect this battery's target choice.

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  START bracket: PASS (both pins byte-exact). END bracket: run
  manually at halt (known 2315z/2330z stop-exit gap).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at the
  gate's resolving cap -> A30/B30 escalation @30M (mechanized).
- STOP_AT_WIN=1 only. Engines: same pins as all prior batteries
  (jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...), staged
  from the published 1030z 7397 kit (6c49e0dd) lineage, sha-verified
  in-session before any measurement (byte-exact).

## Status (COMPLETE - battery halted 38/57 at stop-at-first-WIN)

- k18cal brackets: START and END both PASS (gate 2 passes node-exact
  `88,0,15000000,2,2794769`; third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792; END run
  manually at halt - the known 2315z/2330z stop-exit gap).
- **38/57 keys measured: 37 LOSS(2) + 1 WIN(1), all two-impl**
  (verdict CSV 38 rows, 0 gate==third mismatches, 0 pair mismatches;
  all resolved @15M cap, no INDET escalations on any key of this
  class):
  - **WIN child 478259** (`1157530657350484000:0`, legal 85,
    worklist priority 1840, position 38/57): gate 4/4 fresh-cold
    node-exact WIN(1) @11,621,219 nodes @15M cap (no INDET
    escalation needed); third A/B pair-identical WIN(1) @13,646,710
    clean (ttOverwrites=9,452,406). Stop-at-first-WIN armed halt
    (`output/raw/stop-first-win.txt`).
  - The other 37 measured keys: all LOSS(2) two-impl; gate node range
    1,849,116 (462426) .. 11,657,386 (479990); third A/B
    pair-identical on every key.
- **Projection (adoption-pending)**: under measurement adoption, class
  13995 is excluded_now (a WIN cost child exists). NOT a class-level
  closure; chain-owner adjudicates. The remaining 19 keys are all
  serves_count 1 (class-exclusive), no frontier value for other
  classes.
- Cohort observation (no guarantee): the WIN child's lo
  `1157530657350484000` appears only once in the class's 57 keys;
  the class's dominant lo cohort `1157495472978395168` (22 keys
  measured, priorities 1801..1836) was all LOSS. The WIN was found in
  the sparse tail of the priority order (position 38), unlike the
  recent first-key/3-key wins.
- **Environment reset disclosure (~12:52Z, after checkpoint 1)**: the
  sandbox execution host failed (Koyeb remote) and the local work dir
  was lost. Re-staged from the published checkpoint-1 kit (engine
  sha256 pins re-verified byte-exact before any further measurement;
  all 8 published done markers + raw transcripts restored from main).
  Lost with the work dir: 15 unpublished keys (479988, 479989, 479991,
  479978, 479979, 479980, 479981, 479982, 421882, 426155, 430446,
  434213, 438085, 441613, 448419; all LOSS(2) at measurement time
  pre-reset - pre-reset node counts were NOT published, so no
  node-exact comparison is possible for these; the re-measurements are
  the only rows of record). Re-measurement from scratch began at
  12:58Z; **all 15 lost keys were re-measured post-reset and all came
  out LOSS(2) two-impl again** (fresh-cold, post-reset measurements
  disclosed; verdicts agree with the pre-reset session log). Fourth
  independent confirmation of the resume-safe protocol (cf. 1910z,
  0648z, 1030z sessions); every-checkpoint publication again meant
  zero loss of published measurements.
- Slices killed by the host tool timeout mid-key (4 times): no
  malformed raw lines (verified by field-count audit), completed
  passes re-used via the skip check on resume (resume-safe design
  working as intended; disclosed).

## Files

- `scripts/measure_13995.sh` - driver (7397-lineage template, class id
  replaced + header updated; K13995 markers, NKEYS=57).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict.py` - verdict CSV builder.
- `input/keys-13995.txt` - the 57 keys in worklist priority order.
- `input/k18.csv`, `input/gate-*.csv` - driver-written inputs.
- `output/costchild-verdict-13995.csv` - verdict CSV (38 rows).
- `output/raw/` - append-only raw transcripts.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_13995.sh [budget_seconds]
```
