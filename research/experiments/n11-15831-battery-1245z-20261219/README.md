# n11 class-15831 battery (1245z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 15831 - viable_rank 41 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 13995
(1215z, in flight) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "15831 excluded_now" is a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 15831: viable_rank 41 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57.
Keys: the 57 class-15831 rows of
`next-bracket-children-r6-u57.csv` (priorities 7..2629). **2
dual-service keys disclosed** (the only u57 cross-band pairs touching
15831): 534523 (`1153238163972456448:0`, legal 80, serves 15831+26060,
both sides unknown 57) and 535369 (`1163054603768561664:65536`, legal
86, serves 15831+26776; 26776 is in flight 2010z). They are priorities
7 and 11, so the priority order measures both dual keys first. The
other 55 keys are serves_count 1 (class-exclusive; no 1500z winchild
key). Machine cross-checked at staging: staged `input/keys-15831.txt`
matches the 57 CSV rows exactly in priority order (orderExact 57/57 on
s5_index/key/legal); 0 key-level overlap against every other u57 row;
0 duplicate keys within the class. Mean legal 95.4 (min 80, max 104).

Claim pushed before the battery:
`research/claims/2026-12-19-1245z-15831-battery-claim.md` (commit
c4af513f).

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

## Status (COMPLETE - battery halted 2/57 at stop-at-first-WIN)

- k18cal brackets: START and END both PASS (gate 4 rows total
  `88,0,15000000,2,2794769` node-exact; third rows both
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792; END run
  manually at halt - the known stop-exit gap).
- **2/57 keys measured: 1 LOSS(2) + 1 WIN(1), all two-impl**
  (verdict CSV 2 rows, 0 gate==third mismatches, 0 pair mismatches;
  both resolved @15M cap, no INDET escalations):
  - **WIN child 535369** (`1163054603768561664:65536`, legal 86,
    worklist priority 11, dual-service: serves 15831+26776): gate 4/4
    fresh-cold node-exact WIN(1) @2,951,241 nodes @15M; third A/B
    pair-identical WIN(1) @3,351,615 clean (ttOverwrites=95,632).
    Stop-at-first-WIN armed halt (`output/raw/stop-first-win.txt`).
  - 534523 (`1153238163972456448:0`, legal 80, worklist priority 7,
    dual-service: serves 15831+26060): LOSS(2) two-impl, gate 4/4
    node-exact @2,100,457; third A/B pair-identical @2,368,698
    (ttOverwrites=5,706).
- Legal probes: both keys legalDerived == expected (80, 86); 0
  LEGAL_MISMATCH rows.
- **Projection (adoption-pending)**: under measurement adoption, class
  15831 is excluded_now (a WIN cost child exists). NOT a class-level
  closure; chain-owner adjudicates.
- **Cross-impact (projection, adoption-pending)**: the WIN child 535369
  is a dual-service key serving 15831 AND 26776 (u56 band, in-flight
  2010z battery 25487+26776). Under measurement adoption this single
  measurement excludes BOTH classes (excluded_now projection for 15831
  and 26776 - the 8816/8820/9030 multi-service mechanism of the 1800z
  shared-key analysis, now realized in the u57 band). If the 2010z
  battery also measures this key, its rows become an independent
  node-exact cross-check against this kit's
  `86,0,15000000,1,2951241` gate / `third,535369,5,86,86,1,3351615,
  1935080` third pins. The LOSS(2) on 534523 similarly provides a
  measured LOSS row for 26060 (viable_rank 45, unclaimed; its unknown
  count drops 57 -> 56 under adoption).
- The remaining 55 keys are all serves_count 1 (class-exclusive), no
  frontier value for other classes.

## Verdict CSV reference rows (for join cross-checks)

- 535369: gate `86,0,15000000,1,2951241`; third
  `third,535369,5,86,86,1,3351615,1935080`
- 534523: gate `80,0,15000000,2,2100457`; third
  `third,534523,5,80,80,2,2368698,1450953`

## Files

- `scripts/measure_15831.sh` -- the 7397-lineage driver (class id and
  header replaced; K15831 markers, NKEYS=57, keys-15831.txt);
  resume-safe (per-key done markers + append-only raw transcripts,
  per-pass skip grep anchored on data rows).
- `scripts/jsreplay.js`, `scripts/third_impl.js` -- pinned engines
  (sha256 in the MANIFEST; lane pins).
- `scripts/build_verdict.py` -- verdict CSV builder (7397 lineage,
  class id replaced).
- `input/keys-15831.txt` -- the 57 keys in priority order.
- `input/gate-*.csv`, `input/k18.csv` -- engine inputs.
- `output/costchild-verdict-15831.csv` -- 2 rows, 0 mismatches.
- `output/raw/` -- append-only raw transcripts, done markers, legal
  probes, stop-first-win marker, k18cal brackets.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 in this MANIFEST), then:
bash scripts/measure_15831.sh [budget_seconds]
# k18cal END at halt (stop-exit gap): run the k18cal block manually.
python3 scripts/build_verdict.py
```
