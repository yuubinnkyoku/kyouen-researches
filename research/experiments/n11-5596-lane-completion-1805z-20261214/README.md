# n11 class-5596 lane completion kit (2026-12-14 1805z long-term lane session): LANE5596_DONE 18:00:13Z, 56/56 measured (win=56 loss=0), assembler BAD=0, two-impl agree 56/56, gather 685 files parse-exact

## Lane

`_n11-230th-class5596-lane/` (probe worklist rows 2388-2443, 56 rows,
FULL CLASS -- this lane covers the entire class 5596, so with all 56
rows battery-measured the class is fully measured in the census
sense; verdicts are NOT consumed and every row remains
adoption-pending scratch). Staged by the 1450z session (kit 03cfb2a8 +
erratum 8a15fe60: created as 176th, renamed to 230th before any
launch). Dup-zero (staging census C4, 1250z kit e50c0849; re-derived
by the assembler this run: intra 0, cross 0) -- NO pincheck
obligation at completion.

## Driver lineage (output/lane5596.log + done-marker mtimes)

- ~15:04Z launch by the 1505z session (claim aea3bccf / launch
  f95ffedb): r2388-r2400 measured 15:05:46-15:35:14Z (13 rows,
  done-marker mtimes). **DOC-NOTE: these drivers' log lines are NOT
  in the published lane5596.log** -- the log starts at the 16:05:24Z
  START below. Log-append loss or relaunch recreation, consistent
  with the ~16:03Z fleet-wide container-death wave (1645z
  orphan-reclaim observation 3431f9ca); the 16:05:24Z relauncher is
  not identified in any claim on main. DATA UNAFFECTED: every raw
  file for r2388-r2400 is present in the gather and the assembler
  re-derives all 56 rows from raws only with BAD=0 (gate 4-pass
  node-exact + third A/B pair-identical per row).
- 2026-12-14 16:05:24Z START pid=314 (deadline 18:05:24Z): SKIP
  r2388-r2400 (13 SKIP lines), measured r2401-r2440 fresh
  (16:06:28-17:02:38Z), started r2441, gate 4/4 @11,516,625 at
  17:04:32Z, then died silent mid-r2441-third (29+ min; container
  mortality).
- 2026-12-14 17:36:58Z START pid=652 -- this session's reclaim
  relaunch (claim bb473c445, orphan-reclaim of all four dead lane
  drivers): 54 SKIP lines (r2388-r2440 + r2441 gate), r2441 third
  resumed fresh (pair node-identical 1 @13,776,227 @15M,
  17:43:25Z), r2442 fresh (gate 1 @6,698,463 + third pair 1
  @7,834,279), r2443 fresh (gate 1 @5,274,435 + third pair 1
  @6,098,621) -> **LANE5596_DONE (queue complete) 18:00:13Z**.

Zero completed-pass loss across all deaths: per-pass `# replay_done`
guards + per-row `.done`/`.third.done` guards; SKIP scans at each
relaunch in the log (74 SKIP lines total).

## Completion flow (output/build.log, run 18:03:40-18:06:01Z)

1. assembler (scripts/assemble_lane5596.py, raws-only
   re-derivation): rows_total=56 measured=56 pending=0, **win=56
   loss=0 indef=0**, two_impl_measured=56 agree=56, dupkey
   intra=0 cross=0, **BAD=0**.
2. consolidate: 896 gate lines, 113 third lines (56 A + 56 B + 1
   k18), 9 k18 lines.
3. gather (scripts/build_gather_5596.sh, staged this session from
   the 7791 pattern, sed-leftover grep-inspected): 685 files,
   205,928 bytes, sha256
   `6e2eaa0d3c25a32e6089e5effba2936d12a31cf06188dae18147265f14260da1`
   (published in-repo at input/lane-output-gather-5596.txt -- the
   16513/7791 pattern: the repo copy alone re-derives every number
   in this kit via the pinned scripts).
4. parse-exact verify: **PARSE_EXACT_OK 685** (every section's size
   and bytes match the lane output dir exactly).
5. No pincheck step (dup-zero class).

## Verdict distribution (adoption-pending scratch; NOT consumed)

**56 WIN-form rows, 0 LOSS-form rows, 0 INDET** -- the first
full-class lane in this fleet segment measured all-WIN (compare
class-7791: win=1 loss=55; class-4137 residue: mixed). Sample rows:
r2388 (key 1154891829443821569:0, legal 90) gate WIN(1) @8,894,751
@15M + third pair WIN(1) @10,435,144 @15M; r2443 (key
1729663731886981120:66, legal 96) gate WIN(1) @5,274,435 @15M +
third pair WIN(1) @6,098,621 @15M. Every row measured with the
4-pass node-exact gate battery (15M, 30M escalation when INDET --
none needed) + the pinned third-implementation pair (A/B
node-identical on protocol fields 1-8,10-, wallS excluded).

## Pins

probe-worklist.csv 202992f5434aeeaa..., bin/host_bin
36542394eb3f7ab0..., third/third_impl.js 08ea958ff59c3234...,
input/k18.input.csv 40a6aa78aa4eb769... (k18cal gate pin
88,0,15000000,2,2794769 recorded OK at first launch; raw-k18cal.txt
in output/). All four lane copies byte-identical to the fleet pins
(re-verified this session).

## Epistemics

Standard 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger counts, not distances. check.py/build.py not
run (no repo checkout; n11-lane convention). Scheduled task; user's
computer not reachable.
