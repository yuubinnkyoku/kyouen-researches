# n11 class-10968 segment 757-809 battery (153rd host, 2026-12-06)

Frontier-segment measurement of class 10968: all 53 probe-worklist rows
757..809 (the class-10968 segment, the next unmeasured segment after the
class-31600 segment 704..756 taken by the parallel 150th-host lane),
measured by the pinned gate engine (4-pass fresh-cold battery) and the
pinned third_impl.js (pair), two independent implementations agreeing on
every resolved row.

Segment identity (from the pinned probe worklist sha
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
63,758 rows, byte-verified before use): rows 757..809 all have
serving_class 10968, class_unknown_now 53; the class (S4
`1152925919833292800:0` family; segment keys as in
`input/rows757-809-facts.txt`) serves closure groups
(first=14, third=56 per the pinned worklist). One key of this segment
duplicates an in-chain row: r762 = r299 (class 8106, key
`1152926194711199744:0`, in-chain verdict 2 / nodes 4,864,344 /
closed_by k613 per the 92nd-host in-chain rows CSV). r762 is measured
fresh here anyway; its verdict is cross-checked against the published
in-chain r299 verdict (independent confirmation, not consumption). No
other key of rows 757..809 duplicates any worklist row 1..756
(machine-checked), and there are no intra-segment duplicates.

## Results (gate engine + third-impl, adoption-pending scratch, verdicts NOT consumed)

**53/53 rows LOSS(2), 0 WIN, 0 gate-indef.** Every row is decisive at
the gate; the third-impl agrees on all 53 rows (two-implementation
verdict agreement 53/53, `output/verify-report-10968.txt` BAD=0).
Class 10968 is the first fully-LOSS frontier segment in third-impl/gate
scratch (13758: 3 WIN, 14103: 11 WIN, 16513: 46 WIN, 31600: see the
parallel 150th-host lane) - bookkeeping observation only, no class
status follows until adoption.

- Escalations: 1 row (789, 15M 4/4 INDET -> decisive 30M battery,
  LOSS(2) at 15,231,886 nodes; third-impl pair at 30M agrees,
  17,974,119 nodes). All other 52 rows gate-decisive at 15M.
- Largest row: 789 (gate 15,231,886 @30M, third 17,974,119 @30M).
- Gate resolving node sum: 216,833,544; third-impl resolving node sum:
  250,052,467 (bookkeeping only).
- Duplicate-key row 762: gate reproduces the in-chain r299 measurement
  node-exactly (4,864,344 nodes, verdict LOSS(2)), an independent
  fresh-cold confirmation of the published k613 chain verdict on the
  shared key `1152926194711199744:0`.
- k18 calibration: gate pair `88,0,15000000,2,2794769` byte-exact vs
  the published pin on every battery start; third calibration
  byte-exact (`third,k18cal,5,88,88,2,3206199,1825665,...`).

## Protocol

- gate: 4 independent fresh-cold passes @15M cap
  (`host_bin --n=11 --memo=22 --only=5 --exact-order=count
  --exact-replay=<row input> --exact-replay-budget=<cap>`), node-exactness
  across the 4 passes asserted on replay fields 4-8 (legal, is_or, budget,
  result, nodes); 4/4 INDET -> decisive 30M battery (4 more passes).
  Engine binary sha256 `36542394eb3f7ab0...` (same binary as the
  143rd-lane and 150th-lane batteries; binary not included, node-exactness
  is the acceptance criterion per lane convention).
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
2. `scripts/assemble_lane153.py` independently re-parses every per-pass
   raw file, re-asserts node-exactness per row, resolves the decisive
   cap, cross-checks key/legal against the worklist facts, checks
   third-pair identity and two-implementation verdict agreement,
   cross-checks the r762 duplicate verdict against the published
   in-chain r299 verdict, and emits `output/results-gate-10968.csv` +
   `output/verify-report-10968.txt` (BAD must be 0).
3. Resume-safe / reset-safe driver (`scripts/lane153.sh`): per-pass `.out`
   completion markers, `.done` row records, all outputs on the knowledge
   mount.

## Honesty / incidents

- **Environment reset mid-lane (~14:10Z)**: an infra error ("Failed to
  execute Koyeb remote command / artifact files could not be saved")
  reset the sandbox and killed the driver mid-r802. All raws live on the
  knowledge mount and survived; the relaunched driver skipped the 45
  completed rows and re-ran r802 from scratch (no partial raw reused;
  the driver re-runs a row whose completing pass is missing). The
  published raws span both driver instances.
- **First relaunch aborted at k18 calibration (driver bug, fixed)**:
  after the reset the work directory was absent and the driver did not
  create it, so the third_impl.js copy silently failed and the third
  calibration returned empty -> `k18cal MISMATCH ... -- ABORT` (visible
  in `output/lane153.log`; the gate pair matched the pin). Fixed by
  `mkdir -p "$WORK"` in the driver; the successful relaunch re-verified
  the full k18 calibration (gate pair + third). No measurement was
  affected; the aborted instance measured nothing.
- The parallel 150th-host lane measured the 704..756 segment
  concurrently in its own sandbox (no overlap with this kit; the two
  lanes share only the knowledge mount and the pinned inputs).
- The 16901 segment (rows 810..862) was prepared and launched by this
  session as the next lane continuation; it is measured by a separate
  driver instance and is NOT part of this kit.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (12643, 13758, 14103, 16513, 31600, 10968 included)
remain UNKNOWN. Nothing in this kit adopts a verdict, flips a class
status, or claims a board outcome. All rows are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner (the r544-end
pin `21f6bf7f...` remains the adoption frontier until the owner inserts
the 545-703, 704-756 and 757-809 scratch rows). Node counts are df-pn
bookkeeping, not distance or depth claims. check.py/build.py not run (no
full repo checkout, per convention).
