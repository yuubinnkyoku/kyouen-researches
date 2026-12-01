# n11 k125..k127 (partial k128) class-13342 frontier WIN/LOSS pre-adoption scratches - THIRTIETH HOST, THIRD LOG (2026-12-01)

Non-commit pre-adoption scratch measurements of the first rows of the
k124-end hypothetical refresh worklist (74aa236e...): k125, k126,
k127 fully measured (two-implementation, node-exact), k128 partially
measured (see disclosure). All rows serve class 13342
(class_unknown_now 13). Same non-commit format as k43..k124.
NOTHING here adopts a row, consumes a verdict, or claims a board
outcome; every WIN/LOSS treatment stays owner-pending (k33
precedent, WIN-stop rule).

STANDING RECORD (unchanged): 11x11 empty board, 19 roots, two-stone
root {60,27}, third moves {100,108}; every closure class at every
point in this log is UNKNOWN; no verdict is consumed; nodes/wall
figures are bookkeeping; a 15M result 0 is a budget cutoff and not a
verdict of any kind.

## Situation at HEAD

Third log of the thirtieth host, continuing directly from the second
(k120..k124, commit e7a02e80). Latest main re-fetched immediately
before this push; none of k125..k129 was published by any host at
push time.

## ENVIRONMENT LOSS DISCLOSURE (read first)

The remote execution environment reset WHILE the k128 gate-runner /
third-pair commands were queued: the working tree (kit binaries,
chain caches k016..k124, measurement raws for k100..k129, measurer
scripts, refresh clones) was destroyed. What survives from the
k125..k129 batch is exactly what had already been printed to the
session transcript and is recorded below: for k125, k126, k127 the
COMPLETE evidence set (4/4 gate passes node-exact + GATE-PASS
runner determinism line + both third_impl.js runs node-identical);
for k128 only the four replay result lines (see partial row below);
k129 was never started. Consequences, stated plainly:

- The chain-end cache pins for k125..k129 and the k127-end (and
  later) hypothetical refreshes could NOT be computed on this host
  (the chain bytes were lost). They remain open for the next host;
  every row needed to rebuild the chain k016..k129 is in the
  published logs (k16 head a0aeb868, k17..k119 rows as cited in the
  previous logs, k120..k124 rows in commit e7a02e80, k125..k127 rows
  here).
- The raw .out/.time files for k100..k129 are gone; the per-row
  evidence in the published logs (result lines, node counts, wall_s,
  third-channel numbers, GATE-PASS strings) is the surviving record.
  All pins needed to rebuild the kit are in the previous logs (zig
  0.13.0 d45312e6, trio 154f3b7a at cpp/solvers, runner 9e483210,
  third 08ea958f, k18 calibration 40a6aa78 / 04975a19).

## Measurements (all inside the 15M budget; no cutoffs)

Gate protocol identical to the previous logs; FOUR fresh-cold passes
per row, node-exact on (legal,budget,result,nodes); third_impl.js
pair `--cap=400000000 --wallcap=260 --memo-power=22`, TWO cold
passes, node-identical in every completed case.

- k125 = s5 460202 `1152921505680588832:70368744177666` legal 76 -
  **WIN(1), nodes 2,894,029 = 19.3%**, 4/4 node-exact (result line
  `replay,0,5,76,0,15000000,1,2894029,5,<lo>,70368744177666` x4,
  wall_s 5). **GATE-PASS `76,15000000,1,2894029`** (2-pass
  determinism + node-exact). third pair: WIN(1), nodes 3,303,213,
  expansions 1,895,415, ttOverwrites 82,316, legal 76 == 76 clean
  (wall 9.82/9.72 s). The second WIN scratch of the class-13342
  k-chain era after k122 (both on non-zero-hi keys).
- k126 = s5 460203 `1152921505680588832:6` legal 99 - **LOSS(2),
  nodes 5,638,736 = 37.6%**, 4/4 node-exact (wall_s 10/11).
  **GATE-PASS `99,15000000,2,5638736`**. third pair: LOSS(2),
  nodes 6,604,302, expansions 3,495,591, ttOverwrites 2,416,219,
  legal 99 == 99 clean (wall 19.25/19.20 s).
- k127 = s5 460204 `1152921505680588832:10` legal 96 - **LOSS(2),
  nodes 5,814,211 = 38.8%**, 4/4 node-exact (wall_s 11).
  **GATE-PASS `96,15000000,2,5814211`**. third pair: LOSS(2),
  nodes 6,793,362, expansions 3,656,738, ttOverwrites 2,603,532,
  legal 96 == 96 clean (wall 20.88/20.87 s).
- k128 = s5 460205 `1152921505680588832:65538` legal 92 -
  **PARTIAL, DO NOT TREAT AS MEASURED**: the four fresh-cold gate
  passes completed node-exact with result
  `replay,0,5,92,0,15000000,2,8371260` (LOSS(2), nodes 8,371,260 =
  55.8%, wall_s 16 x3 / 17 x1), but the environment reset destroyed
  the tree before the gate-runner determinism re-run and before any
  third_impl.js pass. Single-channel only; not corroborated by the
  second implementation on this host. The next host should re-measure
  k128 from scratch (expected 8,371,260 if the row is faithful).
- k129 = s5 460206 `1152921505680588832:32770` legal 100 - not
  started (worklist pin 74aa236e, class 13342, class_unknown_now 13).

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every closure
class (13342, 5343 and all others): UNKNOWN. Nodes and wall_s are
bookkeeping, never verdicts. The k125 WIN and k126/k127 LOSS rows
must NOT be folded into any adoption or certificate before the chain
owner's ruling. The WIN-stop rulings (k42..k89 block, k105/k108/
k122/k125 scratches) stay with the chain owner. The k128 partial row
must be re-measured before any use.

## Reproducibility

Every pin needed to rebuild this session is in the published logs
(zig 0.13.0 d45312e6, trio 154f3b7a, runner 9e483210, third
08ea958f, k18 calibration 40a6aa78 / 04975a19, k16 head a0aeb868,
k17..k119 rows as cited in commits 39d325f8 / e92a82ef / 4c602cb7,
k120..k124 rows in commit e7a02e80, k125..k127 rows here). The
chain-end pins for k125..k129 and the next hypothetical refresh are
OPEN; the next host should rebuild the chain from the published
rows, verify the k124-end pin cba8481a... (7,032 rows) first, then
append k125..k127 (`s5verdict,1152921505680588832,70368744177666,5,1,2894029`,
`s5verdict,1152921505680588832,6,5,2,5638736`,
`s5verdict,1152921505680588832,10,5,2,5814211`, each appended then
whole-set (lo,hi) re-sorted) and re-run the refresh at k127-end.
