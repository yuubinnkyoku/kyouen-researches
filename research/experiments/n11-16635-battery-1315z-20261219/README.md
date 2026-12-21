# n11 class-16635 battery (1315z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 16635 - viable_rank 43 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 16310
(1300z, COMPLETE) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "16635 excluded_now" is a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 16635: viable_rank 43 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57.
Keys: the 57 class-16635 rows of
`next-bracket-children-r6-u57.csv` (priorities 44..2536). **All 57
are serves_count 1** (class-exclusive; no dual-service keys, no 1500z
winchild key). Machine cross-checked at staging: staged
`input/keys-16635.txt` matches the 57 CSV rows exactly in priority
order (orderExact 57/57 on s5_index/key/legal); 0 key-level overlap
against every other u57 row; 0 duplicate keys within the class. Mean
legal 92.8 (min 80, max 104).

Claim pushed before the battery:
`research/claims/2026-12-19-1315z-16635-battery-claim.md` (commit
abecdfd7).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  START bracket: PASS (both pins byte-exact). END bracket: run
  manually at halt (known 2315z/2330z stop-exit gap): PASS (both pins
  byte-exact).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at the
  gate's resolving cap -> A30/B30 escalation @30M (mechanized).
- STOP_AT_WIN=1 only. Engines: same pins as all prior batteries
  (jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...), staged
  from the published 1030z 7397 kit (6c49e0dd lineage), sha-verified
  in-session before any measurement (byte-exact).

## Status (COMPLETE - battery halted 1/57 at stop-at-first-WIN)

- k18cal brackets: START and END both PASS (gate 4 rows total
  `88,0,15000000,2,2794769` node-exact; third rows both
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792; END run
  manually at halt - the known stop-exit gap).
- **1/57 keys measured: 1 WIN(1), two-impl, via the 30M escalation
  path** (verdict CSV 1 row, 0 gate==third mismatches, 0 pair
  mismatches; third_cap=30000000):
  - **WIN child 556606** (`1152921504606847232:131168`, legal 104,
    worklist priority 44): gate 4/4 INDET @15M (nodes 15,000,000 each,
    fresh-cold node-exact) -> **30M battery 4/4 fresh-cold node-exact
    WIN(1) @20,211,143 nodes @30M**; third A/B pair-identical WIN(1)
    @24,170,588 nodes @30M clean (ttOverwrites=19,976,284).
    Stop-at-first-WIN armed halt (`output/raw/stop-first-win.txt`).
    This is the first battery of the 12-19 u57 lane whose WIN child
    required the mechanized 15M->30M escalation (0015z protocol note
    path; no third-INDET-at-cap escalation needed - the third pair
    resolved clean at 30M).
- Legal probe: legalDerived == expected (104); 0 LEGAL_MISMATCH rows.
- Slice discipline disclosure: 3 host-timeout kills mid-key (slices
  1-3, during the 15M INDET passes and the 30M battery of 556606); the
  resume-safe per-pass skip grep re-used all completed gate rows
  (pp1-pp3, then b1-b3), no malformed raw lines, no re-measurement of
  any completed pass. The 30M passes cost ~110 s each (nodes 20.2M),
  the third pair ~66 s each.
- **Projection (adoption-pending)**: under measurement adoption, class
  16635 is excluded_now (a WIN cost child exists). NOT a class-level
  closure; chain-owner adjudicates. The remaining 56 keys are all
  serves_count 1 (class-exclusive), no frontier value for other
  classes.

## Verdict CSV reference rows (for join cross-checks)

- 556606: gate @15M `104,0,15000000,0,15000000` (INDET x4); gate @30M
  `104,0,30000000,1,20211143` (x4); third
  `third,556606,5,104,104,1,24170588,12018954`

## Files

- `scripts/measure_16635.sh` -- the 7397-lineage driver (class id and
  header replaced; K16635 markers, NKEYS=57, keys-16635.txt);
  resume-safe (per-key done markers + append-only raw transcripts,
  per-pass skip grep anchored on data rows).
- `scripts/jsreplay.js`, `scripts/third_impl.js` -- pinned engines
  (sha256 in the MANIFEST; lane pins).
- `scripts/build_verdict.py` -- verdict CSV builder (7397 lineage,
  class id replaced).
- `input/keys-16635.txt` -- the 57 keys in priority order.
- `input/gate-556606.csv`, `input/k18.csv` -- engine inputs.
- `output/costchild-verdict-16635.csv` -- 1 row, 0 mismatches.
- `output/raw/` -- append-only raw transcripts, done markers, legal
  probes, stop-first-win marker, k18cal brackets.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 in this MANIFEST), then:
bash scripts/measure_16635.sh [budget_seconds]
# k18cal END at halt (stop-exit gap): run the k18cal block manually.
python3 scripts/build_verdict.py
```
