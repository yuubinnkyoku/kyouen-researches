# n11 class-31600 segment 704-756 battery (163rd host, 2026-12-07)

Frontier-segment measurement of class 31600: all 53 probe-worklist rows
704..756 (the class-31600 segment, the first unmeasured segment after the
r703 frontier closed by the 143rd-host gate battery), measured by the
pinned gate engine (4-pass fresh-cold battery) and the pinned third_impl.js
(pair), two independent implementations agreeing on every resolved row.

Segment identity (from the pinned probe worklist sha
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
63,758 rows, byte-verified before use): rows 704..756 all have
serving_class 31600, class_unknown_now 53; the class (S4
`1152921505160495104:32768`) serves 4 closure groups (first group
first=24, third=29 per the 55th-host refresh closure-classes.csv).
No key of this segment duplicates any worklist row 1..703 (machine-checked).

## Results (final assemble, BAD=0)

- 53/53 rows measured; verdicts: **39 WIN(1), 12 LOSS(2), 2 gate-indef-30m**
  (r735, r750: gate 4/4 node-exact INDET at 30M AND third INDET at 30M).
- Two-implementation agreement: 49/49 rows resolved by both implementations
  agree (node-exact gate battery vs third_impl.js pair). Two rows are
  gate-resolved but third-INDET at the 30M cap (r724 WIN 26,474,935 nodes;
  r730 LOSS 25,735,327 nodes): the third implementation hit its 30,000,001
  node cap without resolving; no verdict conflict (third returned INDET,
  not the opposite verdict). These two rows are gate-verdict rows with
  third corroboration pending a higher third cap (future host may re-run
  third at 60M+; the raws are published for that).
- 30M escalations: 21 rows (WIN@30M 15, LOSS@30M 4, indef 2). Largest
  resolved row r724 (WIN 26,474,935 @30M); largest gate effort r735/r750
  (INDET, 30,000,000 @30M).
- Segment gate resolving-node sum: 720,229,373; third-impl node sum:
  718,790,987 (bookkeeping only).
- WIN density 39/53 = 73.6% -- between class-16513 (46/53) and class-16901
  (13/53); class-level WIN density dispersion across the measured frontier
  segments remains extreme (0% to 93%+), which is the coordinator's direct
  prioritization signal.
- k18 calibration byte-exact vs the published pin (gate pair
  `88,0,15000000,2,2794769`, third prefix
  `third,k18cal,5,88,88,2,3206199,1825665`).
- Completion history: 49 rows measured by the original 150th-prep lane run
  (2026-12-06, driver killed mid-r753 by sandbox rotation); the final 4
  rows (r753 LOSS@30M 16,180,304, r754 WIN@15M 5,822,601, r755 WIN@15M
  4,504,100, r756 WIN@30M 15,559,759 + third pair 18,389,713) were
  measured by the 2026-12-07 resume run in the 163rd-host session; both
  runs used the same pinned binaries and protocol, and the resume-safe
  guards skipped all previously completed rows/passes.

## Protocol

- gate: 4 independent fresh-cold passes @15M cap
  (`host_bin --n=11 --memo=22 --only=5 --exact-order=count
  --exact-replay=<row input> --exact-replay-budget=<cap>`), node-exactness
  across the 4 passes asserted on replay fields 4-8 (legal, is_or, budget,
  result, nodes); 4/4 INDET -> decisive 30M battery (4 more passes).
  Engine binary sha256 `36542394eb3f7ab0...` (same binary as the 143rd-lane
  battery; binary not included, node-exactness is the acceptance criterion
  per lane convention).
- third: pinned third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (k07 kit pin), pair runs at the resolving cap, node-identical on fields
  1-8,10- (wallS excluded); 15M INDET -> 30M escalation.
- k18 calibration at battery start: gate pair
  `88,0,15000000,2,2794769` byte-exact vs the published pin, third
  `third,k18cal,5,88,88,2,3206199,1825665,...` byte-exact vs the published
  k18 third calibration (ttOv 66,792, quads 95,670).
- legal: engine-derived legal == worklist advisory on every row
  (asserted by the assembler; quads 95,670 throughout).

## Verification

1. Battery-time 4/4 (or 4+4) node-exactness per row, logged per row.
2. `scripts/assemble_lane150.py` independently re-parses every per-pass
   raw file, re-asserts node-exactness per row, resolves the decisive cap,
   cross-checks key/legal against the worklist facts, checks third-pair
   identity and two-implementation verdict agreement, and emits
   `output/results-gate-31600.csv` + `output/verify-report-31600.txt`
   (BAD must be 0).
3. Resume-safe / reset-safe driver (`scripts/lane150.sh`): per-pass `.out`
   completion markers, `.done` row records, all outputs on the knowledge
   mount.

## Honesty / incidents

- 2026-12-06 ~12:28Z and 2026-12-07 01:31Z: lane150.sh restarts aborted at
  k18cal MISMATCH with an empty third value. Root cause: lane150.sh (an
  older script) lacks `mkdir -p "$WORK"`; on a fresh sandbox the work dir
  does not exist, the binary/third copies fail silently, and the third
  calibration returns empty. Both aborts are logged in lane150.log
  (`k18cal MISMATCH ... -- ABORT`, empty bin=/third= in the START line);
  no measurement was corrupted (the abort happens before any row work).
  Fix applied out-of-band: the work dir was created before restart (the
  newer lane scripts lane5690.sh onward include mkdir -p). The k18cal
  guard then re-derived calibration byte-exact from the existing pp files
  plus a fresh third pass.
- 2026-12-06 ~14:29Z: the original driver died mid-r753 (sandbox
  rotation), leaving rows 753-756 unmeasured for ~11 hours.
- 2026-12-07 ~02:20Z: an infra error ("Failed to execute Koyeb remote
  command") wiped /home/user/kwork and killed all three drivers of this
  session (31600 mid-r756-third, 5690 mid-r1080, 34263 mid-r1144). All
  three were resume-safe-restarted at 02:23:4xZ; completed passes were
  skipped by the guards; the 31600 lane completed 9 minutes later
  (LANE150_DONE 02:32:35Z). No partial file was accepted without its
  completion marker.
- The mid-progress assembles of this lane (49- and 52-row states) were
  run by the preparing sessions and reported BAD=4 / BAD=1 respectively
  for the then-unmeasured rows; the final assemble in this kit is BAD=0.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (12643, 13758, 14103, 16513, 31600 included) remain
UNKNOWN. Nothing in this kit adopts a verdict, flips a class status, or
claims a board outcome. All rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner (the r544-end pin `21f6bf7f...`
remains the adoption frontier until the owner inserts the 545-703 and
704-756 scratch rows). Node counts are df-pn bookkeeping, not distance or
depth claims. check.py/build.py not run (no full repo checkout, per
convention).
