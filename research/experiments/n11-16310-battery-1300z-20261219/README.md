# n11 class-16310 battery (1300z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 16310 - viable_rank 42 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 15831
(1245z, COMPLETE) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "16310 excluded_now" is a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 16310: viable_rank 42 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57.
Keys: the 57 class-16310 rows of
`next-bracket-children-r6-u57.csv` (priorities 8..2623). **1
dual-service key disclosed**: 549025 (`1153273417114320896:0`, legal
84, serves 16310+23426; 23426 is already WIN-excluded with a published
kit, and its battery halted 2/56 without touching this key, so this
measurement is the first on this key). Priority 8, measured first.
The other 56 keys are serves_count 1 (class-exclusive; no 1500z
winchild key). Machine cross-checked at staging: staged
`input/keys-16310.txt` matches the 57 CSV rows exactly in priority
order (orderExact 57/57 on s5_index/key/legal; one transcription error
on line 24 was caught and fixed by this machine check before any
measurement - the 19659 lesson protocol working as intended); 0
key-level overlap against every other u57 row; 0 duplicate keys within
the class. Mean legal 94.8 (min 78, max 104).

Claim pushed before the battery:
`research/claims/2026-12-19-1300z-16310-battery-claim.md` (commit
20b02e38).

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
- **1/57 keys measured: 1 WIN(1), two-impl** (verdict CSV 1 row, 0
  gate==third mismatches, 0 pair mismatches; resolved @15M cap, no INDET
  escalation):
  - **WIN child 549025** (`1153273417114320896:0`, legal 84, worklist
    priority 8, dual-service: serves 16310+23426): gate 4/4 fresh-cold
    node-exact WIN(1) @5,837,299 nodes @15M; third A/B pair-identical
    WIN(1) @6,764,523 clean (ttOverwrites=2,574,637). Stop-at-first-WIN
    armed halt (`output/raw/stop-first-win.txt`).
- Legal probe: legalDerived == expected (84); 0 LEGAL_MISMATCH rows.
- **Projection (adoption-pending)**: under measurement adoption, class
  16310 is excluded_now (a WIN cost child exists). NOT a class-level
  closure; chain-owner adjudicates.
- **Cross-impact (projection, adoption-pending)**: the WIN child 549025
  also serves 23426 (u56 band, already WIN-excluded with its own WIN
  child 753379 from the 0115z battery). This is a second, independent
  WIN child for 23426 - consistent with its existing excluded
  projection, no status change. The remaining 56 keys are all
  serves_count 1 (class-exclusive), no frontier value for other
  classes.

## Verdict CSV reference rows (for join cross-checks)

- 549025: gate `84,0,15000000,1,5837299`; third
  `third,549025,5,84,84,1,6764523,3807889`

## Files

- `scripts/measure_16310.sh` -- the 7397-lineage driver (class id and
  header replaced; K16310 markers, NKEYS=57, keys-16310.txt);
  resume-safe (per-key done markers + append-only raw transcripts,
  per-pass skip grep anchored on data rows).
- `scripts/jsreplay.js`, `scripts/third_impl.js` -- pinned engines
  (sha256 in the MANIFEST; lane pins).
- `scripts/build_verdict.py` -- verdict CSV builder (7397 lineage,
  class id replaced).
- `input/keys-16310.txt` -- the 57 keys in priority order.
- `input/gate-*.csv`, `input/k18.csv` -- engine inputs.
- `output/costchild-verdict-16310.csv` -- 1 row, 0 mismatches.
- `output/raw/` -- append-only raw transcripts, done markers, legal
  probes, stop-first-win marker, k18cal brackets.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 in this MANIFEST), then:
bash scripts/measure_16310.sh [budget_seconds]
# k18cal END at halt (stop-exit gap): run the k18cal block manually.
python3 scripts/build_verdict.py
```
