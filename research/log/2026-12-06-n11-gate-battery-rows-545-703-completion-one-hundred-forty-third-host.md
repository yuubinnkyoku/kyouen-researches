# 2026-12-06 n11 gate battery rows 545-703 completion (143rd host gate lane)

Standard 11x11, third-impl scratch worklist rows 545-703: the gate-engine
4-pass confirmation battery is complete for all 159 rows of the three
closure-class segments, and the assembled results agree with the published
third-impl premeasure verdicts on every row.

## Resume point

The 143rd-host gate lane had already measured 91 of its 116 queue rows
(rows 575-672 minus 13 rows covered by the 16513 gate kit) across two
battery starts (2026-12-06 00:26:14Z and 01:21:35Z) and was interrupted at
r673 (02:20:24Z). This session resumed from the lane state on the knowledge
mount: input sha256 pins re-verified 130/130 OK, k18 calibration pin
re-verified at every battery start, then the remaining 25 queue rows
(673-703 minus done rows) were completed one row per command under the 300s
cap (03:38-04:35Z).

## Results (gate engine, adoption-pending scratch, verdicts NOT consumed)

- class 13758 rows 545-597: 3 WIN (574, 582, 585) + 50 LOSS
- class 14103 rows 598-650: 11 WIN (598, 599, 601, 608, 617, 618, 622, 635,
  636, 638, 649) + 42 LOSS
- class 16513 rows 651-703: 46 WIN + 7 LOSS (666, 670, 677, 683, 689, 691, 694)
- 21 rows needed the 30M escalation (574; 608, 611, 616, 617, 648; 657, 658,
  660, 665, 667, 669, 673, 674, 678, 679, 684, 685, 690, 693, 695); all
  159 rows gate-decisive, no gate-indef rows.
- Cross-check vs the published third-impl premeasure (127th/128th-129th/131st
  hosts): 159/159 rows agree on key, legal and verdict, BAD=0
  (`asm/verify-report.txt`). Node counts differ by design between the two
  implementations; agreement is at verdict level.

This closes the long-carried "measurement host wanted" item for the
545-703 gate confirmation (rows 545-574 from the 120th lane and the 13
16513-gate-kit rows are published here for the first time as part of the
consolidated assembly).

## Verification

1. Battery-time 4/4 node-exactness per row (replay fields 4-8, wall
   excluded); k18 calibration pair-identical at every start.
2. Independent re-parse by `scripts/assemble_gate_results.py`: node-exactness
   re-asserted per row from the raw files, decisive cap resolved, key/legal/
   verdict cross-checked against `ref/third*.csv`, BAD=0.
3. `.done` battery records cross-checked against the assembled results CSV:
   116/116 exact (cap, verdict, nodes).
4. Coverage: assembled results cover rows 545-703 completely.

## Failures (honest record)

- Two 300s bash-command timeouts killed the battery mid-row during the
  completion session (r678 and r693, both during 30M escalation passes;
  the r678 attempt also carried r676 which completed before the timeout).
  Both rows were finished by follow-up invocations reusing the completed
  passes; all passes of both rows are node-exact and re-verified by the
  assembly. Lesson repeated: one battery row per command under the 300s cap.
- `scripts/gate-battery-143h-row.sh` is a one-line derived copy of the lane
  script (QUEUE_FILE parameterization) created by this session for per-row
  execution; the lane script itself is published unmodified.

## Publication

Experiment dir
`research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/`
(README + MANIFEST-sha256 153 files: queue, 130 input CSVs, ref, scen,
3 scripts, battery log, 7 assembly outputs). Multi-commit push; fetch-back
verified by full-string comparison.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third move
{100,108}, S2, all closure classes (12643/13758/14103/16513): UNKNOWN at all
times. All rows remain adoption-pending scratch; WIN/LOSS rulings remain
with the chain owner; nodes/wall_s are df-pn bookkeeping. No verdict is
consumed by this measurement.

## Next candidates

- The 545-703 gate confirmation is complete; chain insertion of the
  545-703 scratch rows is the owner's task (this lane does not consume
  verdicts).
- Remaining second-host gaps elsewhere: 138th kit 5 (heaviest) and 139th
  kit 1 (w3q spectrum MIP).
- Closeout chain audit window (2f90acb9, new HEAD] remains heavy and open.
