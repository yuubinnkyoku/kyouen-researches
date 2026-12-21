# n11 231st host: class-23966 segment 2111-2165 battery complete (55 rows: 1 WIN, 54 LOSS, 0 INDET; two-implementation agreement 55/55; all 4 cross-segment dupkey anchors reproduced node-exact)

Experiment date: 2026-12-08 (lane staged by the 215th-prep session
Dec 7 ~20:53Z; first productive generation 2026-12-08 04:20:43Z; queue
complete 15:35:13Z LANE23966_DONE; assemble, consolidate and this
publication by the 2026-12-08 15:15Z long-term-lane session, which
also re-reclaimed 16008+34912 and staged the r1009 100M battery).
Host ordinal re-checked against main immediately before push (228th
= 14743 closeout, 229th = 11641 closeout, 230th = third-60M battery
kit; no 231st+ existed; no other closeout claim for class 23966
exists on main; the parallel preverify session's addendum 360693fe
is a verification report, not a host kit).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed by this experiment; all
rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Segment and result

- Probe worklist rows 2111..2165, 55 rows, all serving_class 23966
  (worklist sha256-pinned copy `202992f5434aeeaa...`, byte-identical
  to all prior lanes' copies; boundary rows 2110=23960 / 2166=1016).
  Legal 92..110.
- Gate battery: 4 independent fresh-cold passes @15M per row
  (node-exact on replay fields, wall_s excluded); 4/4 INDET
  escalates to a decisive 30M battery. Third: pinned third_impl.js
  A/B pair at the resolving cap, node-identical (wall_s excluded).
  k18cal chain pins verified at every launch: gate
  `88,0,15000000,2,2794769` x2, third prefix
  `third,k18cal,5,88,88,2,3206199,1825665`.
- **55/55 rows measured: 1 WIN [2142], 54 LOSS, 0 INDET.
  Assembler BAD=0.** Every row resolved at the 15M cap on both
  implementations: zero gate 30M escalations, zero third-only 30M
  escalations (the only all-15M segment among recent lanes).
- **Two-implementation agreement 55/55 (gate vs third, all @15M).
  Zero unresolved rows, zero open gaps for this segment.**
- WIN detail: r2142 (key 1152921504675004416:68719477760, legal 100)
  gate 15M WIN @8,197,596 + third pair-identical WIN @9,723,098.
- Gate node totals: sum 260,073,338, max decisive 9,997,338 (r2157);
  third node totals: sum 301,895,094, max 11,725,770.

## Cross-segment duplicate-key anchors: 4/4 resolved, 3 node-exact reproductions PASS

Intra-segment duplicates: 0 (55 unique keys). Cross vs rows 1..2110:
4 (string-compared; staging awk + python independent derivations
agree). All four partners are now measured; three reproduce the
prior published values node-exact and one is a first measurement:

- **r2142 = r2054 (key ...5004416:68719477760): PASS node-exact.**
  The 226th host kit (class 22637) published r2054 gate WIN(1)
  @8,197,596 + third WIN(1) @9,723,098 @15M; this lane's r2142
  reproduces both values exactly (fresh cold runs, independent
  lane, same binary pins).
- **r2153 = r961 (key ...4221568:269484032): PASS node-exact.**
  The 154th lane (class 23482) measured r961 gate LOSS(2)
  @3,362,084 + third LOSS(2) @3,808,677 @15M; this lane's r2153
  reproduces both exactly.
- **r2161 = r2108 (key ...3698304:268435456): PASS node-exact.**
  The 212th lane (class 23960) measured r2108 gate LOSS(2)
  @4,858,468 + third LOSS(2) @5,639,817 @15M; this lane's r2161
  reproduces both exactly.
- **r2164 = r77 (key ...4221569:268435456): first measurement.**
  r77 has no measurement in any lane output on the knowledge mount
  (1140Z census + this closeout re-check); no reproduction
  obligation arises; when r77 is measured later the r1717
  mechanism applies.

Forward duplicates (later worklist rows sharing this segment's
keys, so this segment anchors future cross-checks): 17 —
r23916=r2134; r30042=r2136; r30812=r2125; r31459=r2120;
r36059=r2150; r40264=r2130; r40487=r2148; r40592=r2163;
r44417=r2135; r48460=r2121; r52561=r2162; r54020=r2155;
r54104=r2124; r54242=r2165; r54435=r2149; r54530=r2132;
r56434=r2131 (python re-derivation; same string-compared key
discipline as the census). The single WIN row r2142 is not a
forward-dup source; no WIN-keyed forward obligation is created by
this segment.

## Independent verification

A parallel session's full-lane independent re-derivation from the
raw transcripts (published 15:40:25Z, commit 360693fe, experiment
`n11-lane-preverify-25835-23966-20261208`, report
`report-23966-1540z-complete.txt`) re-derives 55/55 rows BAD=0,
1 WIN r2142 / 54 LOSS, two-impl agreement all rows — identical to
this kit's assembler output (independent parser, no code shared
with assemble_lane23966.py). This kit's own assembler and the
preverify report thus constitute a two-parser agreement on the
complete segment.

## Operational notes

- 7 driver generations before completion (04:20:43Z, 04:24:05Z,
  04:41:14Z, 04:55:22Z, 05:14:17Z, 13:44:07Z, 14:46:31Z); env
  resets killed drivers mid-run between generations; every
  relaunch was resume-safe with per-pass/per-row SKIP guards
  (SKIP lines machine-visible in lane23966.log); no completed pass
  was ever re-run. The 13:44:07Z generation was launched by the
  13:52Z session (reclaim dd781ce7, published BEFORE relaunch);
  the 14:46:31Z generation by a parallel session after another
  reset. All outputs live on the knowledge mount and survived
  every reset.
- DONE banner correct: `LANE23966_DONE (queue complete)` 15:35:13Z
  (the 13:49Z-session full-fleet DONE-label audit found no defect
  in lane23966.sh).
- Assemble (BAD=0) -> consolidate -> kit -> this publication by
  this session. Verdicts NOT consumed; all rows adoption-pending
  scratch.

## Kit contents

- `README.md`, `queue.txt` (55 rows), `MANIFEST-sha256` (all kit
  files pinned; the manifest itself excluded).
- `input/`: k18.input.csv + 55 per-row input CSVs +
  rows2111-2165-facts.txt (staging facts). The 3.6MB probe worklist
  is NOT included (same convention as the 213th/217th/218th/219th/
  226th/227th/228th/229th kits; its sha256 pin `202992f5434aeeaa...`
  is re-derivable from any lane).
- `output/`: lane23966.log, raw-gate-passes.txt.part1of2 +
  .part2of2 (midpoint byte split, direct concatenation
  reconstructs, sha256 `327a4578cfeb4b77...`; per the 213th-kit
  64KB-truncation lesson), raw-k18cal.txt, raw-third.txt,
  results-gate-23966.csv, verify-report-23966.txt.
- `scripts/`: lane driver, assembler, consolidator, MANIFEST
  generator (all sha-pinned in MANIFEST-sha256).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed by the kit itself; the
session log records the operational facts.
