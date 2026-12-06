# n11 class-23482 segment 916-968 battery (159th host, 2026-12-06)

Long-term lane, standard 11x11. Continuation of the frontier-segment
measurement program: after the 155th host published the class-19749
segment 863-915 and the 158th host published the class-16901 segment
810-862, this session completed and published the class-23482 segment,
rows 916-968 (53 rows), with the pinned gate engine (4-pass fresh-cold
battery, 15M cap, 30M escalation) and the pinned third_impl.js (A/B
pair at the resolving cap), two independent implementations.

The kit was prepared by the "154th session" continuation (15:55Z),
independently re-verified by a parallel session (17:0xZ), the lane was
started by the 156th session (18:19:45Z), and the segment was completed
and published by this session as the 159th host (namespace verified
free on main immediately before the push; 157th was taken by the
parallel audit lane, 158th by the 16901-segment battery).

## Result (adoption-pending scratch, verdicts NOT consumed)

- **53/53 rows measured: 0 WIN(1), 53 LOSS(2), 0 gate-indef.** All
  rows gate-decisive at 15M (no escalations on either side);
  two-implementation verdict agreement 53/53; assembler BAD=0.
  Largest row: 952 (gate 10,292,080 @15M; third pair 11,554,865).
- **Cross-duplicate independent confirmations (node-exact, cross-host)**:
  r924 = r26 (k340, 56th host): fresh gate 2,989,035 @15M 4/4
  node-exact, third pair 3,365,088 node-identical, both exactly the
  values published for k340 (LOSS(2)). r960 = r66 (k380, 58th host):
  fresh gate 4,035,626 @15M 4/4 node-exact, third pair 4,662,861
  node-identical, both exactly the values published for k380 (LOSS(2)).
  Same protocol as r762 = r299 in the 153rd-lane class-10968 segment.
- Gate resolving node sum 169,378,834; third resolving node sum
  193,156,412 (bookkeeping).
- k18 calibration byte-exact at battery start (gate pair
  `88,0,15000000,2,2794769`, third `3206199/1825665` prefix).

## Incidents (honest record)

- The lane ran 18:19:45Z to ~19:00Z (r963 done, r964 gate pp1-pp2
  written) before a session rotation killed the driver; this session
  found no live driver (loadavg 0.00, /proc scan), relaunched
  resume-safe (r964 pp1-pp2 reused via replay_done markers), and the
  battery completed at 22:02:51Z. One relaunch attempt was lost to the
  environment restore itself (silently dead drivers, detected and
  relaunched cleanly).
- One intermediate assembler run reported the unmeasured tail as
  PENDING by design; the final assemble is pending=0, BAD=0.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and all closure classes (12643, 13758, 14103,
16513, 31600, 10968, 16901, 19749, 23482, 25835 included) are UNKNOWN
at every point. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner, nodes and
wall_s are df-pn bookkeeping. check.py/build.py not run (no repo
checkout in the sandbox; manual SCHEMA.md conformance per lane
convention, disclosed as usual).
