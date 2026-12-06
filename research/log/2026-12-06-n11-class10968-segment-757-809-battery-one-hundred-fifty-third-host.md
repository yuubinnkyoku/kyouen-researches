# n11 class-10968 segment 757-809 battery (153rd host, 2026-12-06)

Long-term lane, standard 11x11. Continuation of the frontier-segment
measurement program: after the 143rd-host gate battery closed rows
545-703 (classes 13758/14103/16513) and the parallel 150th-host lane
took the class-31600 segment 704-756, this session measured the next
unmeasured segment, class 10968, rows 757-809 (53 rows), with the
pinned gate engine (4-pass fresh-cold battery, 15M cap, 30M escalation)
and the pinned third_impl.js (A/B pair at the resolving cap), two
independent implementations.

## Result (adoption-pending scratch, verdicts NOT consumed)

- **53/53 rows LOSS(2), 0 WIN, 0 gate-indef.** One escalation (r789:
  15M 4/4 INDET -> decisive 30M battery, LOSS at 15,231,886 nodes;
  third pair at 30M agrees at 17,974,119 nodes). Two-implementation
  verdict agreement 53/53; assembler BAD=0.
- Class 10968 is the first fully-LOSS frontier segment so far
  (13758: 3 WIN, 14103: 11 WIN, 16513: 46 WIN) - bookkeeping only.
- Duplicate-key row 762 shares its key with in-chain r299 (class 8106,
  closed_by k613 per the 92nd-host in-chain rows CSV): the fresh gate
  run reproduces the published chain measurement node-exactly
  (4,864,344 nodes, LOSS), an independent confirmation of a chain
  verdict on a shared key. No other duplicate keys vs rows 1..756;
  no intra-segment duplicates.
- k18 calibration byte-exact at every battery start (gate pair
  `88,0,15000000,2,2794769`, third `3206199/1825665` prefix).
- Gate resolving node sum 216,833,544; third resolving node sum
  250,052,467 (bookkeeping).

## Incidents (honest record)

- Environment reset (~14:10Z, infra error) killed the driver mid-r802;
  the knowledge-mounted raws survived and the relaunched driver resumed
  cleanly (45 done rows skipped, r802 re-run from scratch).
- The first relaunch aborted at k18 calibration: the driver did not
  create its work directory after the reset, so the third_impl.js copy
  silently failed and the third calibration was empty. Fixed with
  `mkdir -p`; the successful relaunch re-verified the full calibration.
  No measurement was affected.
- The next segment (class 16901, rows 810-862) was prepared and
  launched by this session as a separate resumable lane; it is not
  part of this publication.

## Published

Kit `research/experiments/n11-class10968-segment-757-809-battery-one-hundred-fifty-third-host/`
(README, MANIFEST-sha256, 68 files: queue, 55 inputs, 6 outputs incl.
consolidated raw transcripts + battery log, 4 scripts, 1 reference).

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (12643, 13758, 14103, 16513, 31600, 10968 included)
remain UNKNOWN at all times. Nothing here adopts a verdict, flips a
class status, or claims a board outcome. All rows are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner (the r544-end
pin remains the adoption frontier until the owner inserts the 545-703,
704-756 and 757-809 scratch rows). Node counts are df-pn bookkeeping.
check.py/build.py not run (no full repo checkout, per convention).
