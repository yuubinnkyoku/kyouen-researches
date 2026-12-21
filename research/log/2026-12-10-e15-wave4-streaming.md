# e15 wave-4: streaming per-cycle judgment of the two largest-lambda branches (~0900Z, 2026-12-10)

Long-term-lane session (34th; started ~09:05Z from HEAD 409c1a4d; the
parallel wave-3 amendment had already landed at 08:22-08:55Z, so this
session re-fetched the published kit, re-staged all pins, re-implemented
the streaming design (the wave-3 session's streaming rewrite was
regression-verified but NOT pushed; this session's implementation is
independent) and ran the wave-4 judgment). Companion K item: K2039
(amended again). Kit: `research/experiments/e15-outofscope-judgment-20261210/`
(third amendment).

## What

1. **Streaming re-implementation + regression gate PASS.** The published
   wave-3 script (26a91c57) is walk-then-judge: every distinct cycle's
   stride-snapshot data (strideCP/snapP/snapQ/events/CPev/T,
   O(sum-lambda/1024)) is retained until a single judgment pass after all
   walks. pos(823021,1537) OOMed that design at ~528 MB heap after 13
   completed cycles (1,163M steps). This session wrote
   `e15_main_stream.js`: after each cycle walk completes (same
   deterministic group order, same `e15WalkCycleMatch` verbatim), all
   classes of the cycle's groups are judged immediately
   (`judgeOne`, identical per-class logic) and the cycle object is
   released. Peak memory is O(max-lambda/1024) (~65-80 MB for a 171.6M
   cycle). Output equivalence argument: every W-line aggregate is an
   order-independent sum/max, and the neither-point certificate lines
   are sorted by the total order (fph, class-index); each class's
   judgment depends only on its own cycle data and entry state.
   `make_e15w4.py` regenerates both variants from the four sha256-pinned
   published blocks (e11 41291ee2, e13 118281a6, e15_block 8bb8b321,
   e15_sections 62f8a7f1; splice boundary asserted at line 382).
   Gate: `e15w4_gate.js` (published wave-3 sections, 26 branches)
   re-executed the full kit and its stdout was byte-identical to the
   published run5 (768d8369, 55,936 B): PASS exit 0, stderr empty, E15_TOTAL_BAD=0, ~14.5 min wall (09:09-09:24Z, setsid background, 1 core).
2. **Wave-4: the two remaining measured large-lambda branches judged
   exactly** (pos(823021,1537) representative lambda 136.9M,
   pos(45901,40933) representative lambda 171.6M; the two branches that
   motivated the streaming design).
   - pos(823021,1537): classes 1,296, DEAD 486, live 720, hardFpp 438,
     D2 38, boundD3 400, pl 36, census 6/6/0/**24**, unreal 684, maxlam
     136,920,706, unres=0, constr 1 / skip 35, diffAlg 0/0. **16
     distinct cycles** (the wave-3 probe OOMed at 13): eight 68.4M and
     eight 136.9M-step cycles, 1,643M walked steps, peak RSS ~48 MB
     (vs ~528 MB heap OOM before). Only the 136,912,406 cycle carries
     an event (events=1); all other cycles have events=0, so
     principal-ness is decided by the phase A+B1 hits on this branch.
   - pos(45901,40933): classes 858, DEAD 234, live 576, hardFpp 284,
     D2 12, boundD3 272, pl 90, census 22/22/2/**44**, unreal 486,
     maxlam 171,635,414, unres=0, constr 3 / skip 87, diffAlg 0/0.
     **4 distinct cycles** (85.8M x2, 171.6M x2, 515M walked steps).
     One neither-class construction within the 25k cap: class#416,
     g=3, z=46992144606375075,
     alpha=9481384180055859555143593870074221486666607148649905155,
     gamma=1679661652191800918577617095395607598329852193 (fph=37,
     55 digits; the four in-run construction checks passed).
3. **neither-orbit (class-level) bound: 13368 -> 12764** = 412 + 730
   exact neither (wave-3 662 + 68 new) + kept boundD3 11622 on the 10
   remaining unjudged out-of-scope branches. S3 asserts remaining ==
   11622 (arithmetic: 20020 - 8398 judged boundD3, independently
   summed from data/out-of-scope-38-branches.jsonl).
4. **Remaining unjudged: 10 branches** (kept boundD3 11622): 1
   measurement timeout (pos(2062141,205), boundD3 2144) and 9 unmeasured
   (largest pos(2026009,53353) 3216, pos(471745,99793) 2144,
   neg(1338397,1020548) 1770). Branches whose period exceeds the 400M
   walk cap need a constructive e16 design rather than more walking.

## Wave-4 runs

run7 == run8 byte-identical (sha256 5fcecbdfd12b5e7ef8fddfcad55947e2ee2e66a495156708015dfb20d2210a8f, 56,638 B each, exit 0 x2,
stderr empty of errors; E15_STREAM_DIAG=1 stderr diagnostics also
byte-identical, 206,164 B each), E15_TOTAL_BAD=0, ~38 min per run
(run7 09:24:53-10:02:4xZ, run8 10:04-10:4xZ, setsid background pair
on 1 core). The wave-4 run differs from the published run5 in exactly
9 lines (S2 header, two new W lines, one new neither-point certificate
line, two S3 summary lines); all 156 prefix lines and all 26 wave-3
branch judgments are byte-identical.

## Epistemic status

11x11 empty-board outcome: **UNKNOWN**. This amendment changes no
verdict; verdicts are NOT consumed; WIN/LOSS adjudication is
chain-owner-only; pn/dn and solved counts are not distances or
outcomes. check.py/build.py not run (no repo checkout; standing
disclosure). Author computer unreachable this session (scheduled task).
K2039 remains a provisional number.
