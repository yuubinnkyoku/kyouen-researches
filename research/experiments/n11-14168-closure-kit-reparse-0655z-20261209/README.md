# n11 14168 segment-closure kit second-session re-parse: REPARSE_OK=25, BAD=0 (2 runs byte-identical) + r5911==r2777 obligation FULLY DISCHARGED

Second-session re-parse of the class-14168 segment closure kit
(`research/experiments/n11-class14168-segment-5854-5911-closed-20261209/`,
owner session ~05:38Z Dec-9; kit commits 9ca8aa59 / 75fca68a / abca5d64).
This session is a third party to that kit: it owns no lane, wrote nothing to
the lane dir, and did NOT reuse `scripts/verify_14168_closed.py`. A
from-scratch re-parser (`reparse_14168_closed.py`, independent
implementation) re-derived every substantive claim from primary materials
on this mount: the 14168 lane raws, the pinned probe-worklist, the kit's
API-fetched files (2nd transport, pins from the kit's own MANIFEST), and
the partner-lane raws for the cross-class dup anchors.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (including 14168) are
UNKNOWN at all times. No verdict is consumed by this re-parse; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. nodes/wall_s are df-pn bookkeeping, not win/loss distance.**

## Result: REPARSE_OK=25, REPARSE_BAD=0 (2 runs byte-identical)

- **Q1 transport**: 16 API-fetched kit files match the kit MANIFEST pins;
  all 59 kit input pins (58 row inputs + k18) match the lane-side input
  copies byte-exact.
- **Q2 worklist**: pinned sha `202992f5434aeeaa...`; segment 5854..5911 =
  58 rows, serving_class uniform 14168; kit facts file == worklist.
- **Q3 gate**: 58/58 rows 4/4 pp node-exact at the done cap, facts ==
  worklist; distribution 6W/52L/0I; WIN rows {5856, 5858, 5861, 5871,
  5874, 5882}; 30M gate escalations {5856, 5861, 5870, 5874, 5887,
  5903} re-derived.
- **Q4 third**: 58/58 rows A/B node-identical (wall excluded), clean,
  nodes<cap; third 30M caps {5856, 5861, 5865, 5870, 5874, 5887, 5903,
  5910} re-derived (6 gate-escalation rows + r5865, r5910 third-only).
- **Q5 two-impl**: 58/58 agreement, 0 conflicts.
- **Q6 k18cal**: gate 2 passes node-exact (88,0,15000000,2,2794769) +
  third prefix (third,k18cal,5,88,88,2,3206199,1825665) re-derived.
- **Q7 results CSV**: all 58 rows equal to this re-derivation.
- **Q8 bundled raws (2nd transport)**: raw-gate-passes.txt 256 replay
  lines byte-equal to the lane primary raws; raw-third.txt 124 lines
  byte-equal; raw-k18cal tagged lines byte-equal.
- **Q9 MANIFEST**: 76 pins; all resolvable pins recomputed and matched.
- **Q10 dup anchors (all machine-verified node-exact from partner-lane
  raws on this mount)**:
  - r5871 == r1275 (12857 lane): gate WIN(1) @7,055,066 + third
    WIN(1) @8,238,527.
  - r5889 == r593 (143rd gate lane): gate LOSS(2) @2,504,702 (anchor
    gate-only; the 14168 third @2,847,137 is the new two-impl side).
  - r5896 == r646 (143rd gate lane): gate LOSS(2) @3,168,656 (14168
    third @3,627,942 new).
  - r5902 == r5786 (14161 lane): gate LOSS(2) @8,010,719 + third
    LOSS(2) @9,523,143 (closed dup-group candidate, consistent with the
    14161 re-parse kit published in the same session).
  - **r5911 == r2777 (14171 lane): FULLY DISCHARGED both sides, NEW
    closed dup-group candidate for the next census.** The kit
    (published 06:14-06:15Z) recorded r5911==r2777 as an open
    obligation with the 14168 side measured (LOSS(2) gate @10,287,374 +
    third @12,166,790 @15M). During this re-parse the owner-driven
    14171 lane measured r2777 (gate 06:40:05Z, third pair 06:44:32Z):
    gate 4/4 node-exact LOSS(2) @10,287,374 + third A/B pair-identical
    LOSS(2) @12,166,790 clean - node-exact on both implementations
    across independent lane drivers. The kit's node-exact prediction
    was confirmed exactly.
  - Open: r5910 == r5967 (14170 lane, unmeasured; node-exact prediction
    gate LOSS(2) @14,766,033 + third @17,614,366). r5906 == r5850
    (14165, staged-unstarted, no obligation per kit).
- **Q11 kit verify-output**: 14/14 PASS consistent; verify-report tallies
  (58 measured, 6W/52L, two-impl 58/58) consistent; owner's 2 runs
  byte-identical.
- **Q12 boundary-row erratum candidate (machine-derived, cosmetic,
  non-verdict)**: the kit README states "boundary rows 5853=11598 /
  5912=14165", but the pinned worklist gives row 5853 -> serving_class
  14165 and row 5912 -> serving_class 14170. The segment-internal
  claims (all 58 rows class 14168) are unaffected.

## Honest disclosures

- Same mount as the owner session (second session, not a distinct host);
  the independent value is the fresh implementation + API transport pin
  verification, per the established re-parse convention.
- Checker-side bugs fixed before the recorded runs: raw-k18cal tag
  structure (plain-concatenation assumption), and the r5911==r2777 block
  was extended mid-session when the 14171 lane completed r2777's third
  pair (06:44:32Z) - both re-runs after the fix are byte-identical.
- The re-parse script consumes session-local API-fetched kit copies
  (`api-*` files, pins in MANIFEST-sha256.txt); a third party re-runs by
  re-fetching the kit from main.
- check.py / build.py not run (repo not fully fetched; convention
  disclosure). User's computer unreachable (scheduled task run).

## Files

- `reparse_14168_closed.py` - from-scratch re-parser (this session).
- `output/reparse-output.txt` - run 1 (REPARSE_OK=25 REPARSE_BAD=0).
- `output/reparse-output-run2.txt` - run 2, byte-identical to run 1.
- `MANIFEST-sha256.txt` - pins of all files in this kit.
