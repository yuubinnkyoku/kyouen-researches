# n11 class-19749 segment 863-915 battery (155th host, 2026-12-06)

Long-term lane, standard 11x11. Continuation of the frontier-segment
measurement program: after the 153rd-host kit published the class-10968
segment 757-809 (commit eb7370ee), this session completed and published
the class-19749 segment, rows 863-915 (53 rows), with the pinned gate
engine (4-pass fresh-cold battery, 15M cap, 30M escalation) and the
pinned third_impl.js (A/B pair at the resolving cap), two independent
implementations. The class-16901 segment 810-862 (this same lane
series, started earlier) was still running at publication time and is
published separately by its own completion.

## Result (adoption-pending scratch, verdicts NOT consumed)

- **53/53 rows measured: 1 WIN(1), 52 LOSS(2), 0 gate-indef.** All
  rows gate-decisive at 15M (no 30M escalations). WIN row: 907 (gate
  4,343,605 @15M; third pair 4,995,320 @15M, node-identical). Largest
  row: 880 (gate 14,596,523 @15M; third pair 16,907,942 @30M after the
  third impl hit its 15M runlimit, by design). Two-implementation
  verdict agreement 53/53; assembler BAD=0.
- Gate resolving node sum 217,588,023; third resolving node sum
  248,952,788 (bookkeeping).
- No duplicate keys in this segment vs rows 1..862 and intra-segment
  (machine-checked by the assembler against the pinned probe worklist
  sha 202992f5...).
- k18 calibration byte-exact at battery start (gate pair
  `88,0,15000000,2,2794769`, third `3206199/1825665` prefix).

## Incidents (honest record)

- The lane was prepared by the 153rd session (~14:45Z) and started by
  the next session continuation at 15:47:34Z after a /proc liveness
  scan; it ran to r904 before the environment rotation at ~17:45Z
  killed the driver mid-r905 (pp1 completed).
- This (155th) session relaunched the driver at 17:55:01Z after a
  fresh /proc liveness scan (no duplicate driver); the resume-safe
  driver skipped r863-r904, reused the completed r905 pp1
  (replay_done marker) and completed the queue at 18:17:52Z.
- A 120s-timeout environment reset at ~18:22Z (caused by an
  untargeted `find` over the knowledge tree - the known hazard,
  re-committed by this session) killed the 16901 driver and the
  exploratory r818 pass mid-flight; both were relaunched resume-safely
  and no 19749 measurement was affected (the segment was already
  complete and verified).
- The pre-staged kit skeleton included the 3.6MB probe-worklist.csv;
  it was removed from the kit before publication to match the
  153rd-kit template (the worklist is pinned by sha in the README, not
  republished per segment).

## Published

Kit
`research/experiments/n11-class19749-segment-863-915-battery-one-hundred-fifty-fifth-host/`
(README, MANIFEST-sha256, queue, 55 inputs, 6 outputs incl. the
consolidated raw transcripts and the lane log, 5 scripts; 69 files).

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (12643, 13758, 14103, 16513, 31600, 10968, 16901,
19749 included) remain UNKNOWN at all times. Nothing here adopts a
verdict, flips a class status, or claims a board outcome. All rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner (the r544-end pin remains the adoption frontier until the owner
inserts the scratch rows). Node counts are df-pn bookkeeping.
check.py/build.py not run (no full repo checkout, per convention).
