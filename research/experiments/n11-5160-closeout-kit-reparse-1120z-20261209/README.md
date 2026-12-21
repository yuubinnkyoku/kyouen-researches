# n11 5160 closeout preverify kit second-session re-parse (2026-12-09 ~11:20Z)

Independent re-parse of the class-5160 lane closeout preverify kit
(`n11-5160-closeout-preverify-20261209/`, commit fb0eed93,
2026-12-09T10:21:14Z, published by the 09:13Z-10:2xZ session as
third-party closeout preverify of LANE5160_DONE 10:10:31Z).

This session is a DIFFERENT session (third party). The verifier
`reparse_5160_closeout.py` is an independent implementation; the
kit's own preverify_5160.py was NOT imported or executed. Everything
is re-derived from primary materials: the 5160 lane mount
(`_n11-167th-class5160-lane/`), the pinned probe-worklist
(202992f5434aeeaa), and the 2230Z (Dec-8) census inputs.

## Result

**REPARSE_OK=24 / REPARSE_BAD=0**, two runs byte-identical
(output/reparse-output.txt, output/reparse-output-run2.txt).

Independently confirmed:

- R1/R2: 6/6 kit MANIFEST pins recomputed; kit preverify-output.txt
  == run2 byte-identical (2-run claim holds).
- R3: lane worklist pin re-verified; class-5160 = exactly 55 rows
  (r1396-r1450).
- R4: **55/55 gate verdicts re-derived from 4/4 pp replays at the
  done cap** (node-exact, key/legal == worklist; every 15M
  escalation verified as 4/4 runlimit-INDET). Distribution
  **41W/14L/0I** - matches the kit.
- R5: **55/55 thirds re-derived from A/B raws** (resolved: pair
  node-identical on fields 1-8,10-, wall excluded; INDET: A-side
  runlimit:cap at the done cap). Distribution **40W/13L/2I** -
  matches the kit.
- R6: **53/53 resolved-third two-impl agreement, 0 conflicts**;
  two-impl-open rows exactly [r1399, r1449] (gates LOSS(2)
  @25,884,778 / WIN(1) @26,964,405 @30M, thirds INDET @30M). The
  external third-60M battery for these two rows was preregistered
  (20480378, 10:50:22Z) and launched by the publishing session
  while this re-parse ran; its kit is future work.
- R7: dup map recomputed from the pinned worklist = exactly
  [(1415,2558), (1416,3625), (1430,2464)]; pinned lane values
  r1415 "1 4318696 15000000", r1416 "1 4005442 15000000", r1430
  "1 3826299 15000000" re-read byte-exact.
- R8: partners r2558/r3625/r2464 absent from the 2230Z (Dec-8)
  census raw-done-snapshot AND ledger (obligations recorded,
  activating upon partner measurement). Census-snapshot copies of
  r1415/r1416 .done byte-equal the lane raws; r1430.done is absent
  from that snapshot (measured after the census) - an honest
  observation consistent with the kit pinning r1430's values from
  the lane raws.
- R9: 79 lane-log START lines all agree with the worklist
  (including the dead driver's 09:31:00 START r1450 and the
  relaunch's 10:03:30 START r1450, identical key/legal, no drift);
  LANE5160_DONE present.
- R10: kit snapshot.txt (826 entries) == current lane output dir
  listing, names and sizes identical (lane unchanged since
  closeout).
- R11: **448/448 hashes-manifest entries recomputed byte-exact**
  (lane raws + worklist + 2230Z census inputs; hash-matched across
  candidate roots).
- R12: kit self-report PREVERIFY_OK=174 BAD=0 and its SUMMARY
  distributions agree with this re-derivation.

## Checker-side notes (disclosed)

Two initial FAILs were checker-side and fixed before the published
runs: (1) this verifier first pointed the census inputs at the
0545Z census dir; the kit's hashes pin the 2230Z (Dec-8) census
inputs (raw-done-snapshot 919e27a9..., ledger parts d0d611de... /
26ea737b...), and with the correct dir all entries match;
(2) the snapshot-copy comparison initially demanded r1430 in the
census snapshot, but r1430 was measured after 22:30Z Dec-8 - the
correct check is r1415/r1416 present-and-equal plus r1430
absent-and-disclosed. No kit defect found.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third-move {100,108}, S2, and all closure classes (5160 included)
remain UNKNOWN at all times; verdicts not consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes/wall_s are df-pn bookkeeping, not game outcomes or distances;
check.py / build.py not run (no repo checkout, customary disclosure);
computer unreachable (scheduled-task run).
