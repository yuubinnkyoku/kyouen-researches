# n11 k87 (s5 199739, 4228-block) WIN pre-adoption scratch - HYPOTHETICAL class-5343 closure in the what-if chain - TWENTY-SEVENTH HOST, second same-session log (2026-11-30)

Non-commit pre-adoption scratch measurement of the single worklist row
pinned by this host's k86-end refresh worklist (f7f812b2...): k87 = s5
199739 `1152921504606863360:4228` legal 95 - in the hypothetical
chain the LAST remaining unknown member row of rank-1 closure class
5343. Same non-commit format as k43..k86. NOTHING here adopts a row,
consumes a verdict, or claims a board outcome; the k42..k87 WIN
treatments and the class-5343 closure below stay owner-pending (k33
precedent, WIN-stop rule). Same host and same environment as the
k85/k86 log pushed minutes earlier (commit fa910c5d); no environment
reset occurred between the two pushes.

## Situation at HEAD

Latest main re-fetched immediately before this push; k87 was not
published by any host at push time. Fast-lane finite-geometry commits
have paths non-overlapping with this log.

## Measurement (two-implementation, WIN)

- k87 input csv `target,0,5,1152921504606863360,4228,95,0,0,0,0,0`
  sha256 36cb283f... . 15M: ALL FOUR
  `replay,0,5,95,0,15000000,1,13227570,<wall>,1152921504606863360,4228`
  - **WIN(1), nodes 13,227,570 = 88.2% of budget**, 4/4 node-exact,
  wall_s 29/29/29/27 straddle (raws c3cbad08... x3 / f64ee864... x1 -
  wall_s variant). **GATE-PASS `95,15000000,1,13227570`** (runner
  9e483210). third_impl.js (08ea958f) pair: both WIN(1), nodes
  15,798,996, ttHits 8,002,247, ttOverwrites 11,604,692, legal 95 ==
  95 clean, pair node-identical (wall 45.99/47.72 s).

## Hypothetical chain pins (owner-pending)

Hypothetical k87-end cache = the k86-end cache 8eea4acf... (6,994
rows) + the k87 WIN row `s5verdict,1152921504606863360,4228,5,1,
13227570`: **k87-end f7e67f3d... (6,995 rows)**. All 56 published
serialization pins k17..k80 (incl. k41 SCEN c49c0eb1) and the k84-end
c46c3d3e pin were reproduced byte-exactly earlier in this same session
(see the k85/k86 log); the k87 row extends that chain.

## Hypothetical k87-end refresh run (owner-pending; NOT adopted)

Three-region clone (docstring / CACHE path / expected cache sha only)
of the published k22 refresh script f306885e..., pointed at the
hypothetical k87-end cache f7e67f3d..., all five planning inputs
sha-verified (dependency graph 54f9c364... / update8 b658290a... /
board 954d3a10... / policy 78655e94... / quarantine 81d23160...). Two
runs, all four outputs byte-identical between the runs:
closure-classes ab53ca03... / per-root-coverage ce07a738... (note:
byte-identical to the k86-end run's per-root output - the k87 row
does not change per-root free-third coverage) / probe-worklist
187e753f... (64,138 data rows) / refresh-summary 5c258ecd... .

Predicted bookkeeping (owner-pending what-if):

- census unknown 34,204 -> **34,201** / excluded_now 316 -> 319 /
  free_now 39 / excluded 390.
- **closure class 5343 LEAVES the ladder entirely**: the closure-class
  ladder drops 795 -> 794 rows; class 5343 no longer appears anywhere
  in closure-classes.csv, and closure_classes_first (the rank-1
  display) is EMPTY of 5343. In the what-if chain every member row of
  class 5343 (mask head 1171516445255794688) now carries a verdict -
  the 46 consecutive hypothetical class-5343 membership WINs k42..k87
  (owner-pending, WIN-stop rule) complete the class.
- New rank-1: class 13342 (lo 1188950301642588192:0, unknown_now 50,
  groups_served_count 6), rank-2 class 30118 (unknown_now 50), rank-3
  class 5473 (unknown_now 51).
- Hypothetical next candidates pinned by the k87-end worklist head:
  s5 209134 `3494793310856282144:0` legal 79, s5 311233
  `5800636320069976096:0` legal 87, then the rest of the class-13342
  block. The 4228-block tail no longer heads the worklist.
- frozen update8 remaining_now 31,275 unchanged, groups_free_now 131
  unchanged; joint greedy union 41,058 (unique_groups 2,115);
  group_best_options_nonfree 2,066; worklist total 64,138.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board: UNKNOWN.
All 19 central-reply roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN. Every closure class (5343, 13342
and all others): UNKNOWN. The hypothetical class-5343 closure above is
a what-if measurement of the pending WIN-adoption mechanism only; it
must NOT be read as a coverage claim, and the k42..k87 WIN rows must
not be folded into SCEN candidates before the chain owner's WIN-stop
ruling. Nodes and wall_s are bookkeeping, never verdicts.

## Reproducibility

Gate invocation `--exact-replay=<csv>` with
`--exact-replay-budget=15000000` and `--n=11 --memo=22 --only=5
--exact-order=count`. All pins needed to rebuild: zig 0.13.0
d45312e6, trio 154f3b7a at cpp/solvers (9193f5b6 / 5976935d /
2e36d694), runner 9e483210, third 08ea958f, k18 calibration input
40a6aa78 / stdout 04975a19, k16 head a0aeb868, the k17..k41 rows in
the published adoption/premeasure logs, the k42..k86 gate nodes in
the published lane logs, k85/k86 in this host's first log, the five
refresh planning inputs as pinned above, refresh script f306885e at
the k22 premeasure reaudit path.
