# Seven-row q=8, 7x26: witness surgery at the (7,8) frontier — COMPLETE 1-move and 2-move sequentially-safe negatives (2026-12-29 fast lane)

Single-owner lane takeover declared in
`research/log/2026-12-29-seven-row-q8-m26-surgery-takeover.md`
(takeover of the dormant 2026-11-28 declaration
`research/log/2026-11-28-seven-row-q8-m26-class-split-declaration.md`,
which published no results).

## Method

Witness surgery: instead of a raw CNF sweep, the published 7x25 witness
(48 stones, rows [7,7,7,6,7,7,7], `output/w78_25_witness_source.json`,
kit seven-row-q8-m25-class-split-20261128) is placed onto the 7x26 board
and repaired by exact stone-move search. All arithmetic is exact integer
(circle x^2+y^2+Dx+Ey+F=0 canonical integer form; lines primitive integer
form), reusing the pinned `sat.js` primitives verbatim
(`scripts/sat.js`, byte-clone of the m25 kit; sha256 in MANIFEST).

Placement equivalence: the 8 placements of the m=25 witness on 7x26
(4 reflections x offsets dx=0,1) fall into exactly two board-symmetry
classes — {id@0, H@1, V@0, HV@1} and {id@1, H@0, V@1, HV@0}
(H_board maps sigma@d -> (H.sigma)@(1-d)). Representatives searched:
class A = id@0 (target (25,3)), class B = id@1 (target (0,3)).
Both placements are safe with exactly ONE unblocked cell, in the
deficient row 3 at the free-column side (reproduces the published
shift1_on_m26.json for class B).

## Headline results

1. **1-move (2-edit) surgery: complete negative on both classes.**
   For each placement: the unique unblocked cell t has exactly one
   (q-2)-stone curve (the deficient row line y=3), giving 20 candidate
   add-cells; with the exact safety filter (every 7-stone curve through s
   must contain the removed stone r: 680 rejects) and the exact t-block
   filter (114 rejects), 166 (r,s) candidates reached the pinned
   verifyConfig decider; 0 hits. `output/repair1_classA_dx0.json`,
   `output/repair1_classB_dx1.json`.
2. **m=24 control witness placements**: all 12 placements of the m=24
   rowY3 witness (48 stones) on 7x26 are safe with exactly TWO unblocked
   cells (`output/seeds_w24_placements.json`) — secondary seeds for
   multi-target repair.
3. Calibration: 4/4 reproduce published facts bit-exact (m=25 witness
   census; class-B shift census; remove-(2,3) and add-(0,0) negative
   controls from the m25 kit README), re-verified after a full
   execution-environment reset that wiped the local scratch (disclosed
   below).

4. **2-move (4-edit) sequentially-safe surgery: COMPLETE negative on all
   six non-equivalent placements** (part 2). Seeds: both m=25 witness
   classes (A = id@0, B = id@1) and all four board-symmetry orbit
   representatives of the 12 m=24 witness placements (id@0, id@1, id@2,
   H@2; `output/seeds_w24_placements.json`). Per seed the driver
   `scripts/phase2c.js` enumerates EVERY safe first move (r1 out, s1 in
   over all empty cells, no target-blocking requirement), computes the
   exact uncovered set U1 of the intermediate config, and searches every
   second move (r2, s2) with s2 in the exact per-target help-set
   intersection (necessary condition: a target cell unblocked in C1 can
   only become blocked by a curve through the new stone s2 carrying
   exactly q-2 = 6 stones of C1, or by occupying the target itself; a
   curve containing both r2 and s2 would have needed >= q-1 stones in
   C1, contradicting unblockedness) and r2 on every (q-1)-stone curve of
   C1 through s2 (safety of move 2). Every surviving candidate is decided
   by the exact incremental uncovered-cell computation, and every
   would-be hit plus every target-occupied special-case removal is
   re-decided by the pinned `verifyConfig` (a MISMATCH guard records any
   disagreement; none occurred).
   Results (`output/p2c_summary.json`, per-move progress
   `output/p2c_*.jsonl`): class A 936 safe first moves / 12,878 s2
   candidates / 81,879 exact second-move evaluations / 4,086 special-case
   verifyConfig calls; class B 936 / 12,878 / 81,872 / 4,092; each w24
   orbit 972 / 12,072 / 84,408 / 0. Totals: 5,760 safe first moves,
   74,044 s2 candidates, 501,383 exact second-move evaluations, 8,178
   special-case verifyConfig calls, **0 hits**.
   The identical aggregate counts across the four w24 orbits are a
   verified coincidence, not a duplicated search: pairwise common
   first-move keys are 211 / 87 / 4 / 211 / 171 / 524 of 972
   (`output/p2c_summary.json` keySetDistinctness).
5. **A/B validation of the fast decider** (`scripts/ab.js`,
   `output/ab_classB_dx1.json`, `output/ab_w24_id0.json`): for every safe
   first move of the class-B seed (936/936) and the w24 id@0 seed
   (972/972), the incremental uncovered set returned by
   `uncoveredMove(P, r1, s1)` equals the from-scratch reference (full
   curve re-enumeration of C1, independent code path) on the SAME
   resulting config, and the pinned `verifyConfig(C1)` is consistent with
   the reference in every case (ok <=> uncovered set empty; reported
   cell = scan-order-first uncovered cell). Verdict PASS on both seeds.

## Combined statement

Within the space of configs reachable from the published m=25 and m=24
witness placements on 7x26 by at most two sequentially safe stone moves
(edit distance <= 4, intermediate config safe), there is NO row-deficient
maximal-safe 48-stone configuration. Together with part 1 this is the
first quantitative isolation bound on the 7x26 witness: it does not lie
within symmetric-difference distance 4 of any placement of the known
7x25 / 7x24 witnesses, along any sequentially-safe move sequence.
Edit-distance-bounded statement only; see Scope and non-claims.

## Scope and non-claims

- Surgery negatives are **edit-distance-bounded statements only**:
  "no row-deficient maximal safe 48-stone config on 7x26 within
  symmetric-difference distance <= 2 of a shifted m=25 witness
  placement" (part 1). NOT width absence: no claim that 7x26 has no
  witness. M_{7,8} range [26,651] unchanged.
- The 2-move search covers exactly the configs reachable by two
  sequentially safe moves (intermediate config safe); "jump" pairs where
  both single moves are individually unsafe but the pair is jointly safe
  are NOT covered and are not claimed.
- Part 1 published a `scripts/phase2c.js` that decided every second-move
  candidate directly with `verifyConfig`; part 2 replaces it with the
  A/B-validated fast-decider version (identical enumeration and filters;
  hits and special cases still decided by the pinned `verifyConfig`).
  The part-1 version remains in git history.
- Standard 11x11 empty board, two-stone roots, third move, S2, closure
  classes: UNKNOWN at all times; verdicts not consumed; conflict counts
  are bookkeeping. WIN/LOSS adjudication is the chain owner's exclusive
  right.

## Honest disclosures

- One execution-environment reset occurred mid-session (~04:20Z) and
  wiped the local scratch (including ~175 completed phase-2' near-miss
  evaluations from a pre-declaration pilot of the case-A-restricted
  2-move search, all negative). All published artifacts were rebuilt
  from re-fetched/re-derived sources and every calibration and search
  reproduced bit-exact post-reset (the reset itself is the reason this
  kit publishes part 1 before the 2-move search completes).
- The pre-declaration pilot (case-A-restricted 2-move: first move must
  already block t) completed 166/166 near-misses on class B with 0 hits
  (1514 verifyConfig calls); it is subsumed by the complete phase2c run
  and is not published separately.
- Declaration-time HEAD: c8d55d59 (2026-12-29 04:26:25Z); declaration
  commit aa4ee55c.

## Files

- `scripts/surgery.js`: census/curves-through/repair1/seeds + the exact
  move-evaluation core (prep/uncoveredMove; uncoveredMove validated
  25/25 against verifyConfig on filtered candidates).
- `scripts/phase2c.js`: complete 2-move sequentially-safe driver
  (resumable, budget-capped; fast-decider version, see non-claims).
- `scripts/ab.js`: A/B validation driver (fast decider vs from-scratch
  reference vs pinned verifyConfig, per safe first move).
- `scripts/sat.js`: pinned repo verifier/primitives (byte-clone of the
  m25 kit; MANIFEST sha256).
- `output/`: calibrations, repair1 records, placement censuses, seeds,
  the six complete 2-move progress JSONLs (one line per safe first move:
  key, U1 size, s2cand, nres, nmove, hit), the aggregate
  `p2c_summary.json`, and the two A/B validation records.
- `MANIFEST-sha256.txt`: sha256 of every file in this kit.
