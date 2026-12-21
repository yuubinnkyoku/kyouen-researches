# n11 coverage census, union of all sources (2026-12-07, long-term lane)

Session: 2026-12-07 ~20:42-21:2xZ long-term-lane session (parallel
sessions running 7 lanes concurrently; this session ran 4 more).

## What happened

1. Lane triage at arrival (20:42Z): 7 parallel-session lanes alive
   (34912, 6040, 11641, 14295, 14338, 16686-208th, 16513-209th) -
   not relaunched. Dead/never-run lanes identified via /proc walk +
   lane logs: 210th-22637 (silent since 19:15Z) relaunched;
   167th-5160 (rows 1396-1450), 168th-11490 (rows 1451-1505),
   212th-23960 (rows 2056-2110) first launches. All four passed the
   k18 calibration pair-identically. 207th-class16686 confirmed
   SUPERSEDED by the 208th staging (its README line 121) and was not
   launched.
2. First measurements from the four lanes include r2001 (22637)
   LOSS @ 8,696,909 - the row that four earlier driver generations
   (19:15Z era) never completed.
3. Union coverage census built and run (`union_census.py`,
   `union_census2.py`): extends the published lane-scope census
   (snapshot3, commit `29c2f0e9`) with the published 160th
   verdict-consolidation ledger as a coverage-only source, adds
   supersession-aware conflict detection, the contiguous-prefix /
   gap analysis, the first per-class secured-coverage tally, and
   the first row-level union dump (`measured-rows-union.csv`).
   Headline: 1,737 union-measured rows, INDET=0, true conflicts=0,
   dup groups 10/10 node-exact, contiguous prefix rows 1..989,
   21 gaps / 573 rows inside 1..2165, classes 25 fully / 111
   partial / 653 untouched of 789.
4. 170th-kit results.md format documented (Markdown gate bullets);
   a `^rNNNx100m` regex matches nothing in it and leaves rows
   735/750/985 wrongly INDET. Fixed parse in union_census.py §3.
5. Independent cross-check: 209th-class16513 re-measurement's 13
   completed rows (r651-r663) match the published 143rd battery
   assembler CSV verdict-, node- and cap-exactly (13/13).
6. Incidents (honest disclosure): two environment resets killed the
   four drivers (~20:53Z, ~21:00Z), both caused by combining sleep
   with wide mount glob reads in one polling command (a known
   forbidden pattern - repeated by mistake). Resume-safe design
   (.done guards, `# replay_done` skips) meant zero measurement loss;
   drivers relaunched each time; SKIP lines in the lane logs confirm.
   Lesson re-confirmed: monitoring commands must use exact paths,
   no globs, no long sleeps.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and every closure class: UNKNOWN at all times.
No verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn bookkeeping. The
ledger's verdict column is not consumed or re-published by this
census; ledger rows count for coverage only.
