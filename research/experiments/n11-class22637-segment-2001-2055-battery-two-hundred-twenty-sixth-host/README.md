# n11 226th host: class-22637 segment 2001-2055 battery complete (55 rows: 6 WIN, 48 LOSS, 1 INDET at 15M/30M; two-implementation agreement 53/53)

Experiment date: 2026-12-07/08 (lane staged by the 208th-prep
session ~18:1xZ Dec 7; first productive generation 20:44Z Dec 7 -
LANE22637_DONE 10:52:12Z Dec 8; assemble, consolidate and this
publication by the 2026-12-08 long-term-lane session). Host ordinal
re-checked against main immediately before push (219th-225th exist
for other segments; no 226th+ existed; the only later commit on
main, cdeff57d 10:56Z, touches unrelated dimcirc files).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Segment and result

- Probe worklist rows 2001..2055, 55 rows, all serving_class 22637
  (worklist sha256-pinned copy `202992f5434aeeaa...`, byte-identical
  to all prior lanes' copies; boundary rows 2000=16686 /
  2056=23960).
- Gate battery: 4 independent fresh-cold passes @15M per row
  (node-exact on replay fields, wall_s excluded); 4/4 INDET
  escalates to a decisive 30M battery. Third: pinned third_impl.js
  A/B pair at the resolving cap, node-identical (wall_s excluded).
- **55/55 rows measured: 6 WIN [2010, 2025, 2026, 2045, 2050,
  2054], 48 LOSS, 1 INDET [2023].** Two-implementation agreement
  53/53 (r2023 and r2026 are excluded from the two-impl count:
  their third runs hit the 30M cap INDET; see below). Assembler
  BAD=0.
- Five gate 30M escalations: r2023 (30M 4/4 node-exact INDET),
  r2025 (WIN @22,643,388), r2026 (WIN @29,074,428), r2045 (WIN
  @19,077,791), r2050 (WIN @16,040,073). Two third-only
  escalations: r2037 (gate 15M LOSS @13,531,166, third pair @30M
  LOSS @16,219,979) and r2055 (gate 15M LOSS @13,664,306, third
  pair @30M LOSS @15,999,731).
- k18 calibration: gate 2 passes `88,0,15000000,2,2794769`
  node-exact; third prefix `third,k18cal,5,88,88,2,3206199,1825665`
  (raw-k18cal.txt).

## The 1 INDET row and the 1 corroboration gap (both resolved by the published 221st batteries)

- **r2023 (gate INDET + third INDET at 30M) is RESOLVED by the
  r2023 indef-100M battery** (published kit
  `n11-indef100m-battery-class22637-r2023-two-hundred-twenty-first-host`,
  commit 32e8738d): gate 4/4 node-exact result=2 @38,096,570
  @100M, third pair result=2 @45,180,875 pair-identical.
- **r2026's corroboration gap is CLOSED by the third-60M
  battery** (published kit
  `n11-third60m-battery-r989-r1814-r2026-two-hundred-twenty-first-host`,
  commit 9a700df3, THIRD60M_DONE 03:30:07Z): third A/B pair @60M
  result=1 @34,311,625 node-identical (fields 1-8,10-, wall_s
  excluded), in agreement with this lane's gate WIN(1)
  @29,074,428 @30M.
- With these, all 55 rows have two-implementation agreement
  across budgets: 53 in-lane (@15M/30M), r2023 @100M, r2026
  @60M. The class-22637 segment has zero unresolved rows and
  zero open corroboration gaps at publication time. Verdicts
  are NOT consumed; these are coverage/corroboration
  statements only.
- **Correction record**: the first edition of this README
  (commit a3f01948, ~11:0xZ) described the r2026 gap as OPEN
  with a third-60M battery as a future closeout candidate.
  That was stale at push time: the 221st battery had already
  run (03:15-03:30Z) and published (03:31:06Z). The lane raw
  files were always accurate; this section is corrected by the
  present commit with the publication-time disclosure.

## Cross-segment duplicate keys

Intra-segment 0; cross vs rows 1..2000 = 3 (staging awk +
independent python derivations agree; re-checkable via the awk
one-liner in the lane README):

- **r2040 = r945 CONFIRMED node-exact (gate+third)**: r2040 gate
  15M 4/4 result=2 @9,116,305, third pair result=2 @10,574,340
  pair-identical, a byte-exact reproduction of the 154th-class23482
  lane's r945 measurement (different host, fresh cold runs of both
  implementations). The dup-key ledger closes group
  1152921573594763264:16 rows=[945, 2040] on its next run.
- r2010 = r24 and r2050 = r55: first measurements for both keys
  (partners in the unmeasured rows 1..703 frontier; no node
  anchor). Both measured WIN(1) here, consistent with the
  r544end verdict-cache WIN(1) entries for those keys (verdict
  agreement only; no node-pin obligation).

## Class status

Class 22637 is row+key-secured (55/55 rows measured, intra-segment
dupkey 0, assembler BAD=0) pending census confirmation as the
**33rd secured class** at the next coverage census. This is a
coverage statement only; it does not consume or adjudicate any
verdict.

## Lane operational history (honest record)

- Staged by the 208th-prep session ~18:1xZ Dec 7. 18 driver
  generations across Dec 7-8; every death caused by inter-session
  environment-reset waves. Nine short-lived generations
  (18:12-19:15Z Dec 7) each started r2001 and died in reset waves
  before completing the first gate battery. Productive
  generations: 20:44Z (r2001 gate), 20:55Z (r2001-r2010), 21:49Z
  (r2010-r2017), 01:19Z Dec 8 (r2018-r2023 gate), 02:03Z
  (r2023-r2026), 03:05Z (r2027-r2054), and this session's 10:45:35Z
  relaunch (r2055, LANE22637_DONE 10:52:12Z).
- The 05:50Z session claimed the lane but never relaunched it
  (silent 04:03Z-10:45Z); this session re-claimed it (commit
  8e9c94b1, 10:45:22Z, BEFORE relaunch) per the free-after-deadline
  protocol.
- All relaunches resume-safe (SKIP guards on
  .done/.third.done, per-pass `# replay_done` skip). Possible
  generation overlap at reset boundaries is non-load-bearing: the
  per-pass skip guards plus the assembler's 4/4 node-exact and
  A/B pair-identity checks are the per-row ground truth. No
  NOT_NODE_EXACT, PAIR_MISMATCH or GATE_PARSE_FAIL was ever
  logged.
- r2055's 15M gate passes were partially written by the 03:05Z
  generation before its ~04:03Z death; the 10:45Z relaunch
  completed the remaining passes and the 4/4 node-exact parse
  passed (result=2 @13,664,306), then the third pair at 30M.
- Assemble (BAD=0) -> consolidate -> kit -> this publication by
  this session. Verdicts NOT consumed; all rows adoption-pending
  scratch.

## Kit contents

- `README.md`, `queue.txt` (55 rows), `MANIFEST-sha256` (all kit
  files pinned; the manifest itself excluded).
- `input/`: k18.input.csv + 55 per-row input CSVs +
  rows2001-2055-facts.txt (staging facts). The 3.6MB probe worklist
  is NOT included (same convention as the 213th/217th/218th/219th
  kits; its sha256 pin `202992f5434aeeaa...` is re-derivable from
  any lane).
- `output/`: lane22637.log, raw-gate-passes.txt (2 parts, midpoint
  byte split, direct concatenation reconstructs; per the 213th-kit
  64KB-truncation lesson), raw-k18cal.txt, raw-third.txt,
  results-gate-22637.csv, verify-report-22637.txt.
- `scripts/`: lane driver, assembler, consolidator, MANIFEST
  generator (all sha-pinned in MANIFEST-sha256).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed by the kit itself; the
session log records the operational facts.
