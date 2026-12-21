# n11 class-7791 lane completion kit (2026-12-13 1200z long-term lane session): LANE7791_DONE 13:16:36Z, 56/56 measured (win=1 loss=55), assembler BAD=0, two-impl agree 56/56, gather 684 files parse-exact

## Lane

`_n11-224th-class7791-lane/` (probe worklist rows 2500-2555, 56 rows,
FULL CLASS -- this lane covers the entire class 7791, so with all 56
rows battery-measured the class is fully measured in the census sense;
verdicts are NOT consumed and every row remains adoption-pending
scratch). Staged by the 224th prep session; launched 2026-12-13
10:25:55Z by the 1000z session (claim 4785db78).

Driver lineage (all four START lines in output/lane7791.log, same
pinned bin 36542394eb3f7ab0 / third 08ea958ff59c3234 throughout):

- 10:25:55Z pid 3975 (1000z container) -- died in the ~11:03-11:06Z
  container reclaim;
- 11:16:14Z pid 996 (1100z takeover relaunch) -- died in the ~12:05Z
  fleet-wide wipe (1100z reclaim #3 claim 60158faf: r2539 fully done,
  r2540 mid-gate);
- 12:07:08Z pid 266 (1100z reclaim #3 relaunch) -- stalled immediately
  (r2540 pp1 header-only from 12:07; the 1100z container died again,
  4th wipe of that lineage; this session's takeover claim
  ea58620e documents the three-observation death evidence);
- 12:30:12Z pid 1934 (this session, 1200z long-term lane, claim
  ea58620e + erratum c17d920f) -- 40 SKIPs, r2540 fresh, ran to
  completion.

Zero completed-pass loss across all wipes: per-pass "# replay_done"
guards + per-row .done guards; machine-verified by the published
resume_xcheck.py re-run (research/experiments/
n11-takeover-resume-xcheck3-1200z-20261213/, lane 7791 MATCH=80 BAD=0
at 12:26Z) and the SKIP scans at each relaunch.

## Completion flow (output/build.log, run 13:17:36-13:18:27Z)

1. assembler (scripts/assemble_lane7791.py, raws-only re-derivation):
   rows_total=56 measured=56 pending=0, **win=1 loss=55 indef=0**,
   win_rows=[2502], two_impl_measured=56 agree=56, **BAD=0**.
2. consolidate: 896 gate lines (56 rows x 16 passes incl. 30M
   escalations), 112 third lines (56 A + 56 B), 9 k18 lines.
3. gather: 684 files, 212,060 bytes, sha256
   d205ff407396b65e5e0c589d7da13d62520289ac146316e054a40b35ce21373a
   (published in-repo at input/lane-output-gather-7791.txt -- the
   16513 pattern: the repo copy alone re-derives every number in this
   kit via the pinned scripts).
4. parse-exact verify: **PARSE_EXACT_OK 684** (every section's size
   and bytes match the lane output dir exactly).
5. pincheck (scripts/pincheck_7791_completion.sh): 56/56 + 56/56;
   forward-dup pins ARMED:
   - r2504 = r3550 (class 6372): gate LOSS(2) @2,589,016 @15M + third
     pair LOSS(2) @2,964,101 @30M -- r3550 must reproduce node-exact
     at the same caps when the class-6372 lane runs;
   - r2549 = r7149 (class 9330): gate LOSS(2) @3,322,371 @15M + third
     pair LOSS(2) @3,804,910 @30M -- same obligation for r7149
     (r1717 precedent).
   WIN-form node-ratio check: r2502 gate 7,829,581 / third 9,229,597
   ratio 1.1788, in the fleet band (~1.185, 20423 r6921 precedent).
6. Kit staging + this README + MANIFEST-sha256 (gen_manifest.py).

## Verdict distribution (adoption-pending scratch; NOT consumed)

55 LOSS-form rows, 1 WIN-form row (r2502, key
1153484730528694272:0, legal 84, gate WIN(1) @7,829,581 @15M, third
WIN(1) @9,229,597 @30M pair-identical), 0 INDET. Every row measured
with the 4-pass node-exact gate battery (15M, 30M escalation when
INDET) + the pinned third-implementation pair (A/B node-identical on
protocol fields 1-8,10-, wallS excluded).

## Pins

probe-worklist.csv 202992f5434aeeaa..., bin/host_bin 36542394eb3f7ab0...,
third/third_impl.js 08ea958ff59c3234..., input/k18.input.csv
40a6aa78aa4eb769... (k18cal gate pin 88,0,15000000,2,2794769 recorded
OK at launch; raw-k18cal.txt in output/).

## Epistemics

Standard 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger counts, not distances. check.py/build.py not
run (no repo checkout; n11-lane convention). Scheduled task; user's
computer not reachable.
