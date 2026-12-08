# n11 243rd host: class-34912 segment 1342-1395 battery complete (54 rows: 54 WIN, 0 LOSS, 0 INDET; two-implementation agreement 54/54)

Experiment date: 2026-12-07/08 (lane 19:57Z Dec 7 - 22:00Z Dec 8;
assemble, consolidate and this publication by the 2026-12-08
long-term-lane session). Host ordinal re-checked against main
immediately before push.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Segment and result

- Probe worklist rows 1342..1395, 54 rows, all serving_class 34912
  (worklist sha256-pinned copy `202992f5434aeeaa...`, byte-identical
  to all prior lanes' copies; boundary rows 1341=8956 /
  1396=5160). Class-planner (2100Z census): class 34912 = exactly
  these 54 rows / 54 keys.
- Gate battery: 4 independent fresh-cold passes @15M per row
  (node-exact on replay fields, wall_s excluded); 4/4 INDET
  escalates to a decisive 30M battery. Third: pinned third_impl.js
  A/B pair at the resolving cap, node-identical (wall_s excluded).
- **54/54 rows measured: 54 WIN, 0 LOSS, 0 INDET.**
  Two-implementation agreement 54/54. Assembler BAD=0.
- Escalations: **r1369** (15M 4/4 INDET -> 30M 4/4 node-exact
  result=1 @15,167,819; third pair @30M result=1 @18,185,333) and
  **r1360** (gate 15M 4/4 node-exact result=1 @12,761,693; third
  A @15M hit the run limit `runlimit:cap` -> third A/B pair
  re-run @30M, node-identical result=1 @15,208,491; a cap-asymmetry
  pair, compared verdict-only across caps per the ledger-v2 pair
  rule). All other 52 rows resolved gate+third @15M.
- k18 calibration: gate 2 passes `88,0,15000000,2,2794769` node-exact;
  third prefix `third,k18cal,5,88,88,2,3206199,1825665` (raw-k18cal.txt).

## Cross-segment duplicate keys: 0 closed, 2 forward predictions

Intra-segment 0; cross vs rows 1..1341 = 0 (string-compared;
machine-checked at preparation 2026-12-07 and re-derived here from the
pinned worklist with an independent awk pass). Forward vs rows
1396..end: 2 groups, both partners UNMEASURED at publication time:

- **r1345 = r7110** (key 1152921779485806592:68719476736, class-7212
  row): r1345 measured here first: WIN, result=1 @9,755,835 gate /
  @11,758,615 third - a FORWARD PREDICTION; cross-check when the
  class-7212 row is measured.
- **r1347 = r7249** (key 1152921504607899648:68719476737, class-12184
  row): r1347 measured here first: WIN, result=1 @8,879,574 gate /
  @10,491,093 third - a FORWARD PREDICTION; cross-check when the
  class-12184 row is measured.

No closed dup group involves any row of this segment (2100Z census
closed-groups re-check: 0 members).

## Class-34912 closeout status

With this kit, all 54 rows / 54 keys of class 34912 are measured
(54 WIN / 0 LOSS / 0 INDET, two-impl 54/54, no external battery
needed - the segment had no INDET row at closeout). Class 34912
therefore becomes a **row-secured class candidate** (same status
25835 and 16008 reached at the 2100Z census); machine confirmation
belongs to the next coverage census. Verdicts NOT consumed; every
row remains adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only.

## Lane operational history (honest record)

- Staged by the 166th-prep session (2026-12-07); first driver
  generation 19:57:09Z Dec 7.
- 16 driver generations in the log (19:57:09, 20:00:56, 20:23:18 Dec 7;
  03:52:08, 04:01:28, 13:49:31, 14:02:56, 15:15:37, 15:48:01,
  15:52:10, 17:03:14, 17:38:49, 19:49:51, 21:00:13, 21:05:37,
  21:13:09, 21:24:49 Dec 8), all deaths caused by inter-session
  environment-reset waves; every relaunch was resume-safe (SKIP
  guard on .done/.third.done; 464 SKIP lines total). No
  duplicate-driver incident (each generation started after the
  previous one's death). Pins re-verified at each relaunch:
  bin 36542394eb3f7ab0..., third 08ea958ff59c3234....
- The final generation (21:24:49Z) completed the queue:
  LANE34912_DONE 22:00:57Z. Assemble (BAD=0, 54/54 measured) ->
  consolidate -> gather -> kit -> publish performed by this session
  immediately after.

## Kit contents

- `README.md`, `queue.txt` (54 rows), `MANIFEST-sha256` (all kit
  files pinned; the manifest itself excluded).
- `input/`: k18.input.csv (fleet pin 40a6aa78...) + 54 per-row input
  CSVs + rows1342-1395-facts.txt (staging facts; facts-vs-input
  54/54 field-exact re-verified at kit assembly). The 3.6MB probe
  worklist is NOT included (same convention as prior lane kits;
  its sha256 pin `202992f5434aeeaa...` is re-derivable from any
  lane).
- `output/`: lane34912.log, raw-gate-passes.txt (2 parts,
  LINE-ALIGNED split: part1of2 = lines 1-440, part2of2 = lines
  441-880; direct concatenation reconstructs the original
  byte-exact - cmp-verified at assembly; line-aligned so no line is
  ever cut, per the census-kit addendum lesson), raw-k18cal.txt,
  raw-third.txt, results-gate-34912.csv, verify-report-34912.txt.
- `scripts/`: lane driver (lane34912.sh), assembler
  (assemble_lane34912.py), consolidator (consolidate_lane34912.py),
  raw gatherer (gather_raw_34912.py), MANIFEST generator
  (gen_manifest.py; all sha-pinned in MANIFEST-sha256).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed by the kit itself; the session
log records the operational facts. User's computer unreachable
(scheduled task run).
