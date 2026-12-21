# n11 class-11490 segment 1451-1505 battery complete (222nd host kit: 55 rows, 4 WIN / 51 LOSS / 0 INDET; two-implementation agreement 55/55; assembler BAD=0)

Experiment window: lane 2026-12-07 20:44:23Z - 2026-12-08
03:37:02Z (`LANE11490_DONE`); assemble, consolidate and this
publication by the 2026-12-08 long-term-lane session (the same
session that claimed the dead unclaimed lane (dc005ea7), relaunched
its final driver generation at 03:26:16Z after the previous
generation died with its owning session at ~03:09Z, and drove
r1503-r1505 to the closeout). Host ordinal: this kit publishes as
the **222nd host** (re-checked against main immediately before
push: published kits are the 219th, this session's 220th
(class-30565), and two parallel kits both labeled 221st — the
third-60M battery 9a700df3 and the r2023 100M battery 32e8738d; that
ordinal collision is on the parallel session's side and is disclosed
in the 220th kit README; 222nd is the next free number above the
highest published).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Segment and result

- Probe worklist rows 1451..1505, 55 rows, all serving_class 11490
  (worklist sha256-pinned copy `202992f5434aeeaa...`, byte-identical
  to all prior lanes' copies; boundary rows 1450=34912 /
  1506=next segment).
- Gate battery: 4 independent fresh-cold passes @15M per row
  (node-exact on replay fields 4-8, wall_s excluded); 4/4 INDET
  escalates to a decisive 30M battery. Third: pinned third_impl.js
  A/B pair at the resolving cap, node-identical (wall_s excluded).
- **55/55 rows measured: 4 WIN [1452, 1480, 1485, 1502], 51 LOSS,
  0 INDET.** Two-implementation agreement 55/55. Assembler BAD=0.
  Gate resolving node sum 301,874,962; third node sum 350,321,177.
- Gate 30M escalation: 1 row (r1485, WIN(1) @21,067,372). Third
  pairs at the 30M cap: 2 rows (r1462 LOSS(2) @16,566,437; r1485
  WIN(1) @25,139,066).
- k18 calibration byte-exact at battery start: gate
  `88,0,15000000,2,2794769` (pp1/pp2), third prefix
  `third,k18cal,5,88,88,2,3206199,1825665` (raw-k18cal.txt).
- Duplicate keys: intra-segment 0; cross vs rows 1..1450 = 0
  (string-compared; machine-checked at preparation 2026-12-07 by awk
  and python independent derivations; re-derived by the assembler at
  closeout). Every key in this segment is measured for the first
  time; no cross-check anchors apply.

## Coverage consequence (bookkeeping only, verdict not consumed)

With all 55 rows measured, class 11490 is row-secured AND
key-secured per the coverage census run immediately after the
30565/23960 closeouts (the 03:26-03:31Z census showed 11490 at 2
remaining; this closeout makes it the 31st secured class, to be
machine-confirmed by the next census run). The closeout queue top
moves to the next partial class.

## Lane operational history (honest record)

- 6 driver generations in the lane log (20:44:23, 20:55:19, 21:01:32,
  21:49:12 Dec 7; 02:13:10 Dec 8 by the fc66689e session; 03:26:16
  Dec 8 by this session), every death caused by inter-session
  environment-reset waves; every relaunch resume-safe (SKIP guard on
  .done/.third.done and per-pass `# replay_done` skip; 76 SKIP lines
  total). No duplicate-driver incident on this lane.
- The 02:13Z generation (previous session) drove r1465-r1502 before
  dying with its session at ~03:09Z mid-r1503; this session's
  03:26:16Z generation resumed r1503 (SKIP guards confirmed) and
  completed r1503 (LOSS gate @6,409,649 / third @7,551,931), r1504
  (LOSS gate @3,826,316 / third @4,407,122), r1505 (LOSS gate
  @7,400,803 / third @8,664,741), all node-identical two-impl
  (result=2 on both implementations at cap 15,000,000). Assemble (BAD=0) -> consolidate -> kit -> publish by this
  session immediately after.
- Verdicts NOT consumed; all rows adoption-pending scratch.

## Kit contents

- `README.md`, `queue.txt` (55 rows), `MANIFEST-sha256` (all
  published kit files pinned; the manifest itself excluded).
- `input/`: k18.input.csv + 55 per-row input CSVs +
  rows1451-1505-facts.txt (staging facts; facts-vs-input 55/55
  field-exact, machine-checked at preparation). The 3.6MB probe
  worklist is NOT included (same convention as the 213th-221st kits;
  its sha256 pin `202992f5434aeeaa...` is re-derivable from any
  lane).
- `output/`: lane11490.log, raw-gate-passes.txt (2 LINE-ALIGNED
  parts: part1of2 = lines 1-448, part2of2 = lines 449-896; direct
  concatenation reconstructs the original byte-exact, cmp-verified
  at assembly; line-aligned so no line is ever cut, per the
  census-kit addendum lesson), raw-k18cal.txt, raw-third.txt,
  results-gate-11490.csv, verify-report-11490.txt.
- `scripts/`: lane driver, assembler, consolidator, MANIFEST
  generator (all sha-pinned in MANIFEST-sha256).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed by the kit itself; the session
log records the operational facts.
