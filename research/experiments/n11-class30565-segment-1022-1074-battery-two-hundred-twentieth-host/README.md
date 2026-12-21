# n11 class-30565 segment 1022-1074 battery complete (220th host kit: 53 rows, 47 WIN / 6 LOSS / 0 INDET; two-implementation agreement 53/53; assembler BAD=0)

Experiment window: lane 2026-12-06 22:40:29Z - 2026-12-08
03:25:20Z (`LANE30565_DONE`); assemble, consolidate and this
publication by the 2026-12-08 long-term-lane session (the same
session that resumed the lane's final generation at 02:58:06Z after
the ~02:55Z reset wave and drove r1071-r1074 to the closeout). Host
ordinal: this kit publishes as the **220th host**, the number this
session reserved in its ownership claim (6ce7c5c7, "expected 220th")
and which the parallel battery session explicitly left free by
numbering its third-60M and r2023-100M kits 221st. Disclosure: at
push time main contains TWO parallel kits both labeled 221st
(third-60M battery 9a700df3, r2023 100M battery 32e8738d — an
ordinal collision on the parallel session's side, recorded here; the
staged r1816 100M battery carries a nominal local staging label and
re-checks its own number at its publish time). This kit's 220th does
not collide with any published kit.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Segment and result

- Probe worklist rows 1022..1074, 53 rows, all serving_class 30565
  (worklist sha256-pinned copy `202992f5434aeeaa...`, byte-identical
  to all prior lanes' copies; boundary rows 1021=25835 /
  1075=next segment).
- Gate battery: 4 independent fresh-cold passes @15M per row
  (node-exact on replay fields 4-8, wall_s excluded); 4/4 INDET
  escalates to a decisive 30M battery. Third: pinned third_impl.js
  A/B pair at the resolving cap, node-identical (wall_s excluded).
- **53/53 rows measured: 47 WIN, 6 LOSS, 0 INDET.** Loss rows:
  [1024, 1029, 1032, 1041, 1065, 1067]. Two-implementation agreement
  53/53. Assembler BAD=0. Gate resolving node sum 572,021,099;
  third node sum 674,105,991.
- Gate 30M escalations: 12 rows [1026, 1027, 1042, 1045, 1049,
  1051, 1053, 1056, 1063, 1064, 1068, 1071], all WIN(1) (e.g. r1068
  @23,392,958, r1026 @20,177,625). Third pairs at the 30M cap: 17
  rows [1022, 1026, 1027, 1033, 1036, 1042, 1043, 1045, 1049, 1051,
  1053, 1056, 1063, 1064, 1068, 1071, 1073], all result=1
  (e.g. r1073 @15,545,029, r1022 @15,723,649).
- k18 calibration byte-exact at battery start: gate
  `88,0,15000000,2,2794769` (pp1/pp2), third prefix
  `third,k18cal,5,88,88,2,3206199,1825665` (raw-k18cal.txt).
- Duplicate keys: intra-segment 0; cross vs rows 1..1021 = 0
  (string-compared; machine-checked at preparation 2026-12-06 and
  re-derived by the assembler at closeout). Every key in this
  segment is measured for the first time; no cross-check anchors
  apply.

## Coverage consequence (bookkeeping only, verdict not consumed)

With all 53 rows measured, class 30565 is row-secured AND
key-secured per the coverage census run immediately after this
closeout (the 30th secured class; see the companion census kit
`n11-coverage-census-23960-closeout-20261208`, repaired edition).
The closeout queue top moves to the next partial class.

## Lane operational history (honest record)

- 16 driver generations in the lane log (22:40:29, 23:40:46 Dec 6;
  01:00:02, 01:23:00, 01:33:59, 04:20:50, 04:50:23, 05:02:18,
  05:07:18, 06:24:04 Dec 7; 22:13:27 Dec 7; 00:32:21, 00:35:02,
  00:43:42, 01:19:21, 02:58:06 Dec 8), every death caused by
  inter-session environment-reset waves; every relaunch resume-safe
  (SKIP guard on .done/.third.done and per-pass `# replay_done`
  skip; 437 SKIP lines total). No duplicate-driver incident on this
  lane (the 03:05Z 6040 duplicate-driver incident on a sibling lane
  did not touch this lane).
- The final generation (02:58:06Z, this session) completed the
  queue: r1071 (30M gate WIN @15,872,688, third pair @18,958,148),
  r1072 (15M WIN @3,033,994 / @3,514,485), r1073 (15M gate WIN
  @13,103,627, third INDET@15M -> 30M pair WIN @15,545,029), r1074
  (15M WIN @5,990,996 / @6,841,006). Assemble (BAD=0) -> consolidate
  -> kit -> publish performed by this session immediately after.
- Verdicts NOT consumed; all rows adoption-pending scratch.

## Kit contents

- `README.md`, `queue.txt` (53 rows), `MANIFEST-sha256` (all
  published kit files pinned; the manifest itself excluded).
- `input/`: k18.input.csv + 53 per-row input CSVs +
  rows1022-1074-facts.txt (staging facts; facts-vs-input 53/53
  field-exact, machine-checked at preparation). The 3.6MB probe
  worklist is NOT included (same convention as the 213th/217th/
  218th/219th kits; its sha256 pin `202992f5434aeeaa...` is
  re-derivable from any lane).
- `output/`: lane30565.log, raw-gate-passes.txt (2 LINE-ALIGNED
  parts: part1of2 = lines 1-520, part2of2 = lines 521-1040; direct
  concatenation reconstructs the original byte-exact, cmp-verified
  at assembly; line-aligned so no line is ever cut, per the
  census-kit addendum lesson), raw-k18cal.txt, raw-third.txt,
  results-gate-30565.csv, verify-report-30565.txt.
- `scripts/`: lane driver, assembler, consolidator, MANIFEST
  generator (all sha-pinned in MANIFEST-sha256).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed by the kit itself; the session
log records the operational facts.
