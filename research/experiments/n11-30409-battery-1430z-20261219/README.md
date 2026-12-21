# n11 class-30409 battery (1430z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 30409 - viable_rank 48 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 22886
(1255z), 26060 (1330z), 28120 (1345z) and 28604 (1415z, COMPLETE same day)
(long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "30409 excluded_now" would be a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 30409: viable_rank 48 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57.
Keys: the 57 class-30409 rows of
`next-bracket-children-r6-u57.csv` (priorities 48..2499), **ALL 57
serves_count 1 (class-exclusive; no dual-service keys, no 1500z
winchild key)**. Machine cross-checked at staging: staged
`input/keys-30409.txt` matches the 57 CSV rows exactly in priority
order (orderExact 57/57 on s5_index/key/legal); 0 key-level overlap
against every other u57 row; 0 duplicate keys within the class.
Mean legal 94.8 (min 80, max 104). Keys file staged with LF line
endings (1415z lesson: CRLF keys files make the driver's
legal_expected carry a trailing CR and fire false LEGAL_MISMATCH
lines; the worklist CSV itself is CRLF).

Claim pushed before the battery:
`research/claims/2026-12-19-1430z-30409-battery-claim.md` (commit
2aae5039).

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
  from the published 1415z 28604 kit (f8dcc51d lineage), sha-verified
  in-session before any measurement (byte-exact).

## Status (COMPLETE - battery halted 3/57 at stop-at-first-WIN)

- k18cal brackets: START and END both PASS (gate 2 passes node-exact
  `88,0,15000000,2,2794769`; third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792; END run
  manually at halt - the known 2315z/2330z stop-exit gap).
- **3/57 keys measured: 2 LOSS(2) + 1 WIN(1), all two-impl**
  (verdict CSV 3 rows, 0 gate==third mismatches, 0 pair mismatches;
  all resolved @15M cap, no INDET escalations):
  - **WIN child 901588** (`1152921504607895552:134316032`, legal 90,
    worklist priority 294, position 3/57): gate 4/4 fresh-cold
    node-exact WIN(1) @5,418,985 nodes @15M cap; third A/B
    pair-identical WIN(1) @6,291,037 clean (ttOverwrites=2,107,353).
    Stop-at-first-WIN armed halt (`output/raw/stop-first-win.txt`).
  - **LOSS 901587** (`1152921504606847488:134316032`, legal 94,
    priority 48, position 1/57): gate 4/4 fresh-cold node-exact
    LOSS(2) @6,978,066; third A/B pair-identical LOSS(2) @8,231,707
    clean.
  - **LOSS 901584** (`1152921504606848000:134316032`, legal 98,
    priority 74, position 2/57): gate 4/4 fresh-cold node-exact
    LOSS(2) @7,574,845; third A/B pair-identical LOSS(2) @9,031,268
    clean.
- **Projection (adoption-pending)**: under measurement adoption,
  class 30409 is excluded_now (a WIN cost child exists). NOT a
  class-level closure; chain-owner adjudicates. The remaining 54
  keys are all serves_count 1 (class-exclusive), no frontier value
  for other classes.
- Cohort observation (no guarantee): all 3 measured keys share the
  hi cohort `:134316032` (lo ...7488 LOSS, ...8000 LOSS, ...955552
  WIN).
- Host-tool timeout disclosure: 2 slices were killed by the sandbox
  tool timeout mid-key (after 901584 pp1, after 901588 third A); no
  malformed raw lines (field-count audit in build_verdict.py), the
  completed passes were re-used via the skip check on resume
  (resume-safe design working as intended).

## Files

- `scripts/measure_30409.sh` - driver (7397-lineage template, class id
  replaced + header updated; K30409 markers, NKEYS=57).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict.py` - verdict CSV builder.
- `input/keys-30409.txt` - the 57 keys in worklist priority order.
- `input/k18.csv`, `input/gate-*.csv` - driver-written inputs.
- `output/costchild-verdict-30409.csv` - verdict CSV (3 rows).
- `output/raw/` - append-only raw transcripts.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_30409.sh [budget_seconds]
```
