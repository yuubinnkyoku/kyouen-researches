# n11 class-16901 segment 810-862 battery (158th host, 2026-12-06)

Long-term lane, standard 11x11. Continuation of the frontier-segment
measurement program: after the 153rd host published the class-10968
segment 757-809 (commit eb7370ee) and the 155th host published the
class-19749 segment 863-915 (commits 41a44db9/1a845381/1c3b10b0),
this session completed and published the class-16901 segment, rows
810-862 (53 rows), with the pinned gate engine (4-pass fresh-cold
battery, 15M cap, 30M escalation) and the pinned third_impl.js (A/B
pair at the resolving cap), two independent implementations.

The lane was prepared and started by the "153rd session" continuation
and driven across several session rotations (153rd/154th/155th/156th
and this completion session). The 155th session's note planned "157th"
for this publication; the parallel audit session published its kits as
the 157th host first, so this publication is numbered 158th (namespace
verified free on main immediately before the push).

## Result (adoption-pending scratch, verdicts NOT consumed)

- **53/53 rows measured: 13 WIN(1), 38 LOSS(2), 2 gate-indef at 30M
  (rows 818, 847).** Two-implementation verdict agreement 51/51 on
  the resolved rows; assembler BAD=0.
- WIN rows: 810, 811, 814, 817, 824, 836, 837, 843, 844, 845, 854,
  858, 860. Class 16901 is by far the most WIN-heavy segment measured
  in this lane series (24.5% vs 1/53 for class 19749 and 0/53 for
  class 10968), consistent with the 156th session's escalation-rate
  observation.
- Gate 30M escalations (8): 814, 818, 820, 824, 827, 836, 847, 854.
  Largest decisive gate row: 820 (LOSS, 22,075,199 @30M).
- Gate resolving node sum 494,228,149; third resolving node sum
  504,764,026 (bookkeeping).
- **Exploratory 100M follow-up of the two gate-indef rows (NOT part of
  the pinned battery; pinned records unchanged)**: r818 resolves to
  LOSS(2) (gate 4/4 node-exact at 31,239,701 nodes; third A/B pair
  node-identical at 36,984,239); r847 resolves to WIN(1) (gate 4/4
  node-exact at 33,154,651; third A/B node-identical at 38,788,872).
  Raw outputs published in output/exploratory-100m/ with their scripts.
- No duplicate keys in this segment vs rows 1..809 and intra-segment
  (machine-checked by the assembler against the pinned probe worklist
  sha 202992f5...).
- k18 calibration byte-exact at battery start (gate pair
  `88,0,15000000,2,2794769`, third `3206199/1825665` prefix).

## Incidents (honest record)

- The battery's full incident history (env-reset WORK wipe, duplicate
  driver 14:23-14:36Z with OPERATOR_NOTE, multiple rotation kills and
  resume-safe relaunches, transient mid-progress assembler BAD on r837
  while pp4 was being written) is recorded in the experiment README and
  the lane log.
- This session: found both lane drivers dead (session rotation), ran a
  /proc liveness scan, relaunched resume-safe; one relaunch attempt was
  lost to the environment restore itself (drivers spawned during the
  restore call died silently; detected by loadavg 0.00 and missing
  START log lines, relaunched cleanly). The battery completed at
  22:04:23Z. A 60s bash timeout during an assembler run also reset the
  environment once (the assembler was re-run after completion without
  issue; lesson already in the knowledge: keep commands under the cap
  and never assemble while both drivers are saturating the 2 cores).

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and all closure classes (12643, 13758, 14103,
16513, 31600, 10968, 16901, 19749, 23482, 25835 included) are UNKNOWN
at every point. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner, nodes and
wall_s are df-pn bookkeeping. check.py/build.py not run (no repo
checkout in the sandbox; manual SCHEMA.md conformance per lane
convention, disclosed as usual).
