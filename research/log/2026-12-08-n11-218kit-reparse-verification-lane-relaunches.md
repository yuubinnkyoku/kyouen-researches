# n11 session log: 218th-kit independent re-parse verification (ALL PASS, both dup groups closed); 22637/23960 lane relaunches after reset waves

Session: 2026-12-08 long-term-lane session (~02:00-02:2xZ). Repo main
re-fetched at session start (HEAD `e272c618`, 01:52:30Z) and re-checked
before every push (parallel sessions run hourly).

**Epistemic status (unchanged): standard 11x11 empty board UNKNOWN.
19 roots, two-stone root {60,27}, third move {100,108}, S2 and every
closure class are UNKNOWN at all times. No verdict is consumed by
anything below; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes/wall_s are df-pn bookkeeping,
not win/loss distance.**

## 1. Stalled lanes relaunched (212th class-23960, 210th class-22637)

Both lanes were found dead after the ~01:58Z inter-session
environment reset (previous session's drivers last wrote 01:56:37Z /
01:56:58Z). Pins re-verified before launch (bin `36542394...`, third
`08ea958f...`, worklist `202992f5...`); relaunched 02:00:32/33Z with
setsid nohup nice -n 19, deadline +3h, SKIP guards confirmed working
(r2001-r2022 / r2056-r2092 skipped as done).

A second reset wave (~02:02Z, an operator-side 120s command timeout
on this box — a recursive `find` over the whole knowledge mount;
lesson: never scan the mount top-down, target lane dirs directly)
killed that generation mid-r2023 (third pair) / mid-r2094 (15M
passes). Relaunched again 02:03:59Z, same protocol, no
duplicate-driver incident (SKIP guards; interleaved-log check).

Progress at 02:08Z: 22637 at r2024 (r2023 resolved as a full
gate-indef-30m row: gate 30M 4/4 INDET, third pair INDET at 30M —
an indef-100m battery candidate at closeout); 23960 at r2097
(r2094 result=2 @2,636,256, r2095/r2096 result=2). Both alive and
progressing. Relaunch notes + addenda appended to both lane READMEs.

## 2. 218th host kit (class-14338 segment) independent re-parse verification: ALL PASS

Experiment dir:
`research/experiments/n11-class14338-battery-published-raws-reparse-20261208/`
(+ this log). From the published kit blobs only, with a from-scratch
verifier (`reparse_218kit.py`, single-pass dict-based parser,
deliberately different in structure from the kit's own assembler,
which is neither imported nor re-run):

- MANIFEST pins: 13/13 fetched published files + 57/57 lane-local
  counterparts sha256-exact (70/70 total pin coverage).
- gate re-parse: 55/55 rows 4/4 node-exact (wall_s excluded); the
  only escalation r1942 (15M INDET -> 30M result=1 @17,980,263),
  exactly as published.
- k18cal: gate 2 passes `88,0,15000000,2,2794769` exact; third
  prefix `third,k18cal,5,88,88,2,3206199,1825665` exact.
- third re-parse: 55/55 A/B node-identical; two-impl agreement
  55/55.
- facts-vs-transcripts: key/legal agree for every row.
- results CSV cross-check: 55/55 rows field-exact (9 fields each).
- tally re-derived: win=7 [1893, 1894, 1898, 1901, 1940, 1941,
  1942] / loss=48 / indef=0; all verify-report claims PASS.
- **Both cross-segment duplicate groups closed node-exact against
  the partner lanes' own raw files**:
  - r1893 = r1732 (class-6040 lane): gate result=1 @4,642,734 @15M,
    third result=1 @5,385,620 reproduced node-exact (fresh-run
    cross-check, different hosts).
  - r1895 = r1717 (class-5535 lane): gate result=2 @1,738,765 @15M,
    third result=2 @1,964,626 reproduced node-exact (forward
    prediction: r1895 measured first, r1717 later published with the
    same values).
  The dup-key ledger can close both groups on its next run.

This is the third published-raws re-parse in the series (after
class-16686 `ef448af2` and class-5535 `3179459f`), and the first to
also verify the input-file pins via lane-local hashing (70/70 total
vs 9/9 for the 16686 re-parse).

## 3. Next steps

- Monitor both relaunched drivers; on completion perform
  assemble -> consolidate -> kit -> publish (ordinal re-check
  against main before push; 218th used, next 219th+).
- r2023 (class-22637) is a full gate-indef-30m row: indef-100m
  battery candidate at closeout (211th-kit precedent).
- r2099 = r968 (class-23482) upcoming in the 23960 lane: expected
  gate result=2 @4,978,251 @15M, third result=2 @5,656,829 (dupkey
  census pin); close the group when measured.
- r2086 = r2047 forward cross-check once both lanes complete.
- Re-run the coverage census / class-planner after both closeouts;
  resume candidates remain 16513 (20/53), 11490 (14/55), 34912
  (6/54), 5160 (5/55), 14743 (3/55), 15453/16008/23966 (staged,
  not yet launched).
