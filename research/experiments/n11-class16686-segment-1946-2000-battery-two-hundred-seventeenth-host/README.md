# n11 217th host: class-16686 segment 1946-2000 battery complete (55 rows: 4 WIN, 51 LOSS, 0 INDET at 15M/30M; two-implementation agreement 55/55)

Experiment date: 2026-12-07/08 (lane 17:27Z Dec 7 - 00:20Z Dec 8;
the segment's last 5 rows plus this publication by the 2026-12-07
~23:40Z long-term-lane session, 217th nominal). Host ordinal
re-checked against main immediately before push: the latest n11
host publication is the 216th (class-14295 segment, 22:08Z); 215th
remains reserved for the staged class-23966 lane; 217th was free.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner; nodes/wall_s are df-pn bookkeeping.**

## Scope

Pinned lane battery of probe-worklist rows 1946..2000 (55 rows, all
serving_class 16686; legal range 79..101). Intra-segment duplicate
keys: 0. Backward cross dups vs rows 1..1945: 2 (r1980 = r870 and
r1998 = r845; string-compared, machine-checked at preparation by two
independent derivations). Both are free cross-check rows and MUST
reproduce the earlier lanes' pins node-exact at assembly:

- r1980 = r870 (class-19749 lane, 153rd host): gate result=2
  @2,790,616 @15M; third result=2 @3,151,299 pair-identical.
  Assembler-confirmed: r1980 gate result=2 @2,790,616, third
  result=2 @3,151,299 pair-identical. PASS.
- r1998 = r845 (class-16901 lane, 153rd host): gate result=1
  @2,933,699 @15M; third result=1 @3,309,259 pair-identical.
  Assembler-confirmed: r1998 gate result=1 @2,933,699, third
  result=1 @3,309,259 pair-identical. PASS. This closes the
  dup-key ledger v2 "upcoming free cross-check" group [845, 1998]
  (the 11th closed duplicate-key group; both implementations
  node-exact across lanes and sessions).

Next frontier segment after this one: class 22637 (rows 2001-2055),
staged and in flight (210th lane).

## Protocol (identical to all prior lane batteries)

- Pins: gate binary sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (same as all prior lanes), probe-worklist.csv sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  (byte-identical pinned copy in the lane input; the full worklist
  itself is not republished in this kit).
- k18 calibration before any row: gate 2 passes replay fields 4-8 =
  `88,0,15000000,2,2794769` (exact), third prefix
  `third,k18cal,5,88,88,2,3206199,1825665` (exact).
- Gate: 4 independent fresh-cold passes @15M per row, node-exact on
  replay fields 4-8; 4/4 INDET -> 30M escalation.
- Third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); 15M INDET ->
  30M.
- Resume-safe per pass / per row (.done / .third.done guards).

## Results (assembler re-derivation from raw transcripts, BAD=0)

- rows_total=55, measured=55, pending=0, indef=0.
- WIN (gate result=1): [1948, 1949, 1982, 1998].
- LOSS (gate result=2): the remaining 51 rows.
- Escalations: gate 30M: r1977 (resolved LOSS @15,309,705); third
  30M: r1976 (LOSS @16,530,313), r1977 (LOSS @17,977,145). No row
  remained INDET at the lane's 30M cap.
- Two-implementation agreement: 55/55 resolved rows (gate verdict ==
  third verdict), after the r1959/r1965 third-pair repair below.
- Backward cross-checks: r1980 vs r870 PASS node-exact; r1998 vs
  r845 PASS node-exact (see Scope).
- Bookkeeping sums (all 55 rows resolving): gate resolving node sum
  291,342,325; third resolving node sum 337,613,175.

Per-row values in `output/results-gate-16686.csv`; the independent
re-parse cross-check in `output/verify-report-16686.txt` (BAD=0);
consolidated raw transcripts in `output/raw-gate-passes.txt.part1of2`
+ `.part2of2` (concatenating the two parts in order reproduces the
original 78,312-byte `raw-gate-passes.txt` byte-exactly, sha256
4fc38db28fe01aa53888ae073736c818eb167b62ec562c0df7597fdaca467f3d;
published as two parts to stay under the ~64KB single-call transfer
cap that truncated the 213th kit's raw transcript), `output/raw-third.txt`,
`output/raw-k18cal.txt`; the lane driver log in
`output/lane16686.log`. These are measurement records only; verdicts
are NOT consumed and every row remains adoption-pending scratch.

## Class-closeout consequence (coverage bookkeeping, not a verdict)

With all 55 rows measured, serving class 16686 becomes row-secured
(the 27th row-secured class) and key-secured; the class-closeout
planner queue head (dup-key ledger v2 kit, 2026-12-07) moves from
16686 (4 remaining keys) to 14338 (8 remaining keys, in flight).
This is coverage bookkeeping over adoption-pending scratch rows;
it does not adjudicate WIN/LOSS for any class.

## Incidents (honest record)

1. **Driver deaths and relaunches.** 19 LANE16686_START lines
   survive in the log: 17 launches by the owning sessions between
   17:27Z and 20:16Z (repeated sandbox resets), the last of which
   died ~21:16Z after completing r1995 (diagnosed by this session:
   no START line for r1996 and 85 minutes of silence against the
   22:40Z-synced mount, while sibling lanes kept logging). This
   session relaunched the driver at 23:42:13Z; its own monitoring
   command (`sleep 240` without a timeout override) hit the
   120-second execution-environment timeout at ~23:48:46Z and the
   reset killed all four relaunched lane drivers - the same
   forbidden-pattern class as the earlier glob-tail incidents,
   now with "long sleeps without timeout_seconds" added to the
   list. Second relaunch 23:49:04Z; the resume guards replayed
   cleanly (r1996's gate completed by the first relaunch was
   SKIPped, its third pair completed by the second). Queue
   complete 00:20:30Z. No duplicate-driver overlap: each relaunch
   was preceded by verified driver death.

2. **r1959/r1965 empty third-A raw files (pre-existing, repaired
   this session).** The assembler's first full pass reported
   two_impl 53/55: r1959 and r1965 had `third_verdict=None`
   because their `rNNNN.third.A.15000000` raw files were 0 bytes
   (mtime 1 minute AFTER their .B files, the write-race signature
   of the 18:38-18:46Z concurrent-driver era; the .third.done
   markers recorded pair-identical and the .B files held the full
   original lines, so the measurements themselves were never in
   doubt, but the A-side raw evidence was lost). Repair: both
   third pairs were re-run fresh-cold from the pinned third_impl.js
   (sha 08ea958f...); the new A/B pairs are pair-identical on
   fields 1-8,10- AND node-exact against the surviving original .B
   records (r1959: result=2 @1,919,396, ttOverwrites=928; r1965:
   result=2 @7,454,906, ttOverwrites=3,261,452; only wallS differs,
   as expected). The pre-repair files are preserved in
   `incident-dup-driver-era/`. After the repair the assembler
   reports two_impl 55/55, BAD=0. The consolidate/assemble scripts
   were re-run after the repair; all published outputs reflect the
   repaired raw set.

3. **Mid-progress pipeline validation.** A mid-progress assemble at
   ~23:55Z (50/55 measured + r1996 in flight) confirmed the
   assembler, the dup cross-check pins and the two-impl accounting
   before the final run (BAD=1 = the then-in-flight r1996, as
   expected); the final assemble after r2000 reported BAD=0 with
   55/55.

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed by the kit itself; the
session log and knowledge entry record the operational facts.
