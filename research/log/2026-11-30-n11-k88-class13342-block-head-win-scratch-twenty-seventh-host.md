# n11 k88 (s5 209134, class-13342 block head) WIN pre-adoption scratch - TWENTY-SEVENTH HOST, third same-session log (2026-11-30)

Non-commit pre-adoption scratch measurement of the new worklist head
pinned by this host's k87-end refresh worklist (187e753f...): k88 = s5
209134 `3494793310856282144:0` legal 79, the FIRST row of the new
rank-1 closure class 13342 (lo 1188950301642588192:0). Same
non-commit format as k43..k87. NOTHING here adopts a row, consumes a
verdict, or claims a board outcome; the k42..k88 WIN treatments stay
owner-pending (k33 precedent, WIN-stop rule). Same host and
environment as this host's k85/k86 and k87 logs (commits fa910c5d /
1786df0b); no environment reset occurred between the pushes.

## Situation at HEAD

Latest main re-fetched immediately before this push; k88 (s5 209134)
was not published by any host at push time.

## Measurement (two-implementation, WIN)

- k88 input csv `target,0,5,3494793310856282144,0,79,0,0,0,0,0`
  sha256 d083f5c3... . 15M: ALL FOUR
  `replay,0,5,79,0,15000000,1,4589084,<wall>,3494793310856282144,0` -
  **WIN(1), nodes 4,589,084 = 30.6% of budget**, 4/4 node-exact,
  wall_s 10/9/10/9 straddle (raws 4fa27af7... x2 / a2708927... x2 -
  wall_s variant). **GATE-PASS `79,15000000,1,4589084`** (runner
  9e483210, executed twice with both input-name variants, both PASS).
  third_impl.js (08ea958f) pair: both WIN(1), nodes 5,303,699,
  ttHits 2,988,749, ttOverwrites 1,192,574, legal 79 == 79 clean,
  pair node-identical (wall 16.33/16.40 s). The cheapest scratch of
  this session: the class-13342 block head resolves well inside the
  15M budget, unlike the 4228-block tail (k83/k86 needed 30M).

## Hypothetical chain pins (owner-pending)

Hypothetical k88-end cache = the k87-end cache f7e67f3d... (6,995
rows) + the k88 WIN row `s5verdict,3494793310856282144,0,5,1,
4589084`: **k88-end 6ffc9440... (6,996 rows)**.

## Hypothetical k88-end refresh run (owner-pending; NOT adopted)

Three-region clone (docstring / CACHE path / expected cache sha only)
of the published k22 refresh script f306885e..., pointed at the
hypothetical k88-end cache 6ffc9440..., all five planning inputs
sha-verified (dependency graph 54f9c364... / update8 b658290a... /
board 954d3a10... / policy 78655e94... / quarantine 81d23160...). Two
runs, all four outputs byte-identical between the runs:
closure-classes ad8f7683... / per-root-coverage 79cedbb4... (the k88
row DOES change per-root free-third coverage, unlike k87) /
probe-worklist 0f012da7... (64,137 data rows) / refresh-summary
717d621f... .

Predicted bookkeeping (owner-pending what-if):

- census unknown 34,201 -> 34,197 / excluded_now 319 -> 323 / free_now
  39 / excluded 390.
- **class 13342 unknown_now 50 -> 49** (k88 is a class-13342 member);
  class 13342 remains rank-1 with unknown_now 49.
- Hypothetical next candidates pinned by the k88-end worklist head:
  s5 311233 `5800636320069976096:0` legal 87 (membership 3), s5
  403418 `1188950301642588192:1` legal 90, then the rest of the
  class-13342 block.
- Class 5343 remains fully closed in the what-if chain (this host's
  k87 log); every statement there stays owner-pending.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board: UNKNOWN.
All 19 central-reply roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN. Every closure class (5343, 13342
and all others): UNKNOWN. The hypothetical numbers above are what-if
measurements of the pending WIN-adoption mechanism only; the k42..k88
WIN rows must not be folded into SCEN candidates before the chain
owner's WIN-stop ruling. Nodes and wall_s are bookkeeping, never
verdicts.

## Reproducibility

Gate invocation `--exact-replay=<csv>` with
`--exact-replay-budget=15000000` and `--n=11 --memo=22 --only=5
--exact-order=count`. All pins needed to rebuild: zig 0.13.0
d45312e6, trio 154f3b7a at cpp/solvers, runner 9e483210, third
08ea958f, k18 calibration input 40a6aa78 / stdout 04975a19, k16 head
a0aeb868, the k17..k41 rows in the published adoption/premeasure logs,
the k42..k86 gate nodes in the published lane logs, k85/k86/k87 in
this host's earlier same-session logs, the five refresh planning
inputs as pinned above, refresh script f306885e at the k22 premeasure
reaudit path.
