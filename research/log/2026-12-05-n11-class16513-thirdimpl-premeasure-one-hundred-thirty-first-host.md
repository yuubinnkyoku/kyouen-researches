# n11 class-16513 third-impl premeasure (131st host, 2026-12-05)

Long-term lane, standard 11x11. Continuation from the 130th host
(HEAD at session start `7b30ae4abd`, later `03d3421d03`, latest
observed `82cd61b633`). This session's target: the last untouched
segment of the r528-end frontier window, class 16513 rows 651-703
(53 rows), the segment whose 100th-host battery died unpublished
and whose input kit (README + input/ only) has been waiting since
2026-12-04.

## Plan detection and renumbering

A second live session of the same hourly lane was concurrently
measuring the identical segment (driver self-identifies as a
129th-host continuation; queue derived from the same 100th-host
input manifest, 53/53 identical). At session start it had 33/53
pairs (rows 651-684 minus 660) and had stopped at its STOP_TIME
deadline (13:38Z) without relaunching. Following the 129th-host
precedent (two hosts planning the same segment), this host:

- verified the queue independently against the 100th-host input
  manifest and the 99th-host `frontier-inputs-529-703.csv` lines
  123-175 (53/53 exact on both),
- ran its own independent full measurement of all 53 rows in a
  separate knowledge-mounted kit dir, and
- publishes as the 131st host (130th host kit 3 was the latest
  numbered kit on main; no 131st/132nd kit existed at push time;
  re-checked immediately before pushing).

The parallel session had published nothing at push time; if it
publishes later, its raws plus this kit form a two-host
replication (see below - they already agree node-exactly on every
shared row).

## Measurement

- Environment: audit-class (no compilers, direct network 403,
  node v22.23.5 + python3, GitHub via connector API only), same
  profile as hosts 93/127/128/129/130. third_impl.js pin
  `08ea958f...` sha-verified (unchanged since 94th host).
- Calibration: k18 byte-exact on all 4 runs (3,206,199 /
  ttOv 66,792 / result 2).
- Protocol: 15M cap, 30M escalation on INDET, every resolved row
  twice at the resolving cap, pair compare fields 1-8,10-
  (wallS excluded). Driver `driver16513b.sh`, deadline-checked,
  synchronous in-call execution only, single-process (CPU-parallel
  none, per the shared-server constraint).
- Incident: a sandbox reset at ~14:10Z destroyed the local work
  dir (scripts rebuilt from the knowledge mount; raws survived
  there). Driver relaunched 14:14:43Z, resumed cleanly at row 684.
  Queue completed 14:41Z (QUEUE_DONE), inside the deadline.

## Results (third-impl scratch, gate confirmation pending)

- **44 WIN(1) + 7 LOSS(2) + 2 INDET-at-30M** (rows 660, 695:
  runlimit:cap at both caps, the segment's hard rows; they need
  gate runs or caps above 30M).
- 51/51 resolved pairs node-identical (0 mismatches).
- 20 rows escalated 15M->30M; 18 resolved (all WIN), 2 INDET.
- Largest row 674 (WIN 27,460,153 @30M). Resolving-pass node sum
  615,806,496 (bookkeeping).
- Cross-instance: 35/35 node-identical vs the parallel session's
  live raws, 33/33 vs its dead work-session raws - three
  independent instances converge node-exactly.
- Structural note (bookkeeping): 16513 is WIN-heavy in third-impl
  scratch (44/51, vs 3/53 for 13758 and 11/53 for 14103); all 18
  escalations resolved WIN. No status follows until gate
  confirmation.

## Milestone

With this kit, premeasure coverage of the full worklist beyond
the r544-end frontier pin is complete: rows 545-597 (127th host),
598-650 (128th/129th hosts), 651-703 (this kit) - 159 rows,
classes 13758/14103/16513. Next steps: gate confirmation of the
resolved rows, gate/higher-cap runs for 660 and 695, then chain
insertion in row order.

## Epistemic status

Standard 11x11 empty board: **UNKNOWN**. All 19 central-reply
roots, both second stones {60, 27}, both third replies {100, 108},
and every closure class (12643, 13758, 14103, 16513 included)
remain UNKNOWN at all times. Verdicts are not consumed; all rows
are adoption-pending scratch; WIN-row adjudication belongs to the
chain owner (r544-end `21f6bf7f...` remains the ladder frontier
pin until adoption). Node counts and wall times are bookkeeping,
not distance or depth claims.

## Published

- Kit: `research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/`
  (README, MANIFEST-sha256, output/ 7 files, scen/ 2, scripts/ 3,
  reference/ 1).
