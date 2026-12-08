# n11 219th host: class-23960 segment 2056-2110 battery complete (55 rows: 2 WIN, 53 LOSS, 0 INDET at 15M/30M; two-implementation agreement 55/55)

Experiment date: 2026-12-07/08 (lane 20:44Z Dec 7 - 02:39Z Dec 8;
assemble, consolidate and this publication by the 2026-12-08
long-term-lane session). Host ordinal re-checked against main
immediately before push (highest published kit was the 218th host;
the staged-not-started r2023 indef-100m battery carries a nominal
"219th" local staging label only and re-checks its own number at its
own publish time, per its staging README).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Segment and result

- Probe worklist rows 2056..2110, 55 rows, all serving_class 23960
  (worklist sha256-pinned copy `202992f5434aeeaa...`, byte-identical
  to all prior lanes' copies; boundary rows 2055=22637 /
  2111=23966).
- Gate battery: 4 independent fresh-cold passes @15M per row
  (node-exact on replay fields, wall_s excluded); 4/4 INDET
  escalates to a decisive 30M battery. Third: pinned third_impl.js
  A/B pair at the resolving cap, node-identical (wall_s excluded).
- **55/55 rows measured: 2 WIN [2065, 2102], 53 LOSS, 0 INDET.**
  Two-implementation agreement 55/55. Assembler BAD=0. One 30M
  escalation: r2067 (15M 4/4 INDET -> 30M 4/4 node-exact result=2
  @17,754,847; third pair @30M result=2 @20,636,567).
- k18 calibration: gate 2 passes `88,0,15000000,2,2794769` node-exact;
  third prefix `third,k18cal,5,88,88,2,3206199,1825665` (raw-k18cal.txt).

## Cross-segment duplicate keys: 1 closed node-exact, 1 forward pending, 2 first measurements

Intra-segment 0; cross vs rows 1..2055 = 4 (staging awk +
independent python string-keyed derivations agree):

- **r2099 = r968** (key 1152922604185583616:66560, class-23482,
  measured in the 704-1341 frontier): r2099 gate 15M 4/4 node-exact
  result=2 @4,978,251, third pair result=2 @5,656,829 (02:15-02:16Z
  Dec 8) — byte-exact reproduction of r968's measurement (dupkey
  census pin row
  `968,1152922604185583616:66560,92,15000000,2,4978251,2,5656829,15000000,identical`),
  different host/session, fresh cold runs of both implementations.
  The dup-key ledger closes this group on its next run.
- **r2086 = r2047** (key 1152921504675004416:66560): r2047 belongs
  to the in-flight class-22637 lane (rows 2001-2055, unmeasured at
  publication time). r2086 measured here first: result=2 @9,321,958
  gate / @11,014,333 third — a FORWARD PREDICTION; cross-check once
  the 22637 lane completes.
- **r2065 = r6** (key 1152921504673955840:66624): r6 UNMEASURED
  (rows 1..703 frontier). r2065 is the FIRST measurement (WIN,
  result=1 @6,965,914 gate / @8,082,110 third).
- **r2107 = r73** (key 1157425172953694209:268435456): r73
  UNMEASURED. r2107 is the FIRST measurement (result=2 @5,491,948
  gate / @6,311,624 third).

## Lane operational history (honest record)

- Staged by the 212th-nominal session ~19:1xZ Dec 7 (existing-staging
  check done before staging; no prior 23960 staging existed).
- 8 driver generations in the log (20:44:23, 20:55:19, 21:01:32,
  21:49:12 Dec 7; 01:08:27, 01:19:28, 02:00:27, 02:03:52 Dec 8),
  all deaths caused by inter-session environment-reset waves; every
  relaunch was resume-safe (SKIP guard on .done/.third.done, per-pass
  `# replay_done` skip; 129 SKIP lines total). No duplicate-driver
  incident (each generation started after the previous one's death).
- The final generation (02:03:52Z) completed the queue:
  LANE23960_DONE 02:39:20Z. Assemble (BAD=0) -> consolidate -> kit ->
  publish performed by this session immediately after.
- Verdicts NOT consumed; all rows adoption-pending scratch.

## Kit contents

- `README.md`, `queue.txt` (55 rows), `MANIFEST-sha256` (all kit
  files pinned; the manifest itself excluded).
- `input/`: k18.input.csv + 55 per-row input CSVs +
  rows2056-2110-facts.txt (staging facts; facts-vs-input 55/55
  field-exact re-verified at kit assembly). The 3.6MB probe worklist
  is NOT included (same convention as the 213th/217th/218th kits;
  its sha256 pin `202992f5434aeeaa...` is re-derivable from any
  lane).
- `output/`: lane23960.log, raw-gate-passes.txt (2 parts,
  LINE-ALIGNED split at the block boundary: part1of2 = lines 1-448,
  part2of2 = lines 449-896; direct concatenation reconstructs the
  original byte-exact — cmp-verified at assembly; line-aligned so,
  unlike a midpoint byte split, no line is ever cut, per the
  census-kit addendum lesson), raw-k18cal.txt, raw-third.txt,
  results-gate-23960.csv, verify-report-23960.txt.
- `scripts/`: lane driver, assembler, consolidator, MANIFEST
  generator (all sha-pinned).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed by the kit itself; the session
log records the operational facts.
