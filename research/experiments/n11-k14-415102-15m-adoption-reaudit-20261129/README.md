# n11 k14 415102 15M canonical LOSS-row adoption reaudit kit (2026-11-29)

Declaration: DECLARATION.md in this kit (head pin `1c3ecf6e`, the k14
adoption completion log; declaration commit `9efb110e`).  Single-owner
publish-then-execute; the premeasure commit `51075bfc` pre-registered
every measured delta and this reaudit CONFIRMED all of them fail-closed
with ZERO deviation.

## What this kit is

The flip-census reaudit of the SIXTH worklist-head LOSS-row
adoption of the k01-k14 chain (k14 s5 415102, serving class 12264,
owner union [12264, 12277, 12278, 34336] graph-measured; only
12264 shared with the k13 row's union [12264, 12275, 12276, 34702]):

- BASE `a53b5863...` (6,921 rows WIN 234 / LOSS 6,687, k13 head of
  record; k13 adoption-reaudit kit `c21f2a67` outputs as the BASE
  side, byte-reproduced on this host).
- SCEN `2aa66d04...` (6,922 rows WIN 234 / LOSS 6,688, k14 head of
  record; adoption kit `5785b832` + truncated-merged repush fix
  `6778fc57`, declaration `22b9efce`, completion `1c3ecf6e`).

## Contents

- reaudit/scripts/refresh-adoption-k14-415102.py (sha `87c3da9f`):
  byte-clone of the published k14 premeasure refresh (`8dd6d9f6`;
  docstring / CACHE path only; the expected cache sha is byte-identical
  because the adopted head equals the premeasure SCEN cache
  byte-for-byte).  Run x3 pre-declaration and x3 fresh
  post-declaration, all outputs byte-identical: closure `e2629760`,
  per-root `5b7eb1ab`, summary `39a9e6b0` (differs from the premeasure
  summary `2d55d7d0` in exactly the one cache-path field; the
  premeasure summary was reproduced live on this host by running the
  published premeasure script against the published adopted head,
  byte-exact), worklist `9a33be7d` (3,713,396 B, UNPUBLISHED per size
  policy, pinned by sha).  closure/per-root/worklist are
  byte-identical to the published premeasure SCEN outputs (commit
  `51075bfc`).
- scripts/measurer-adoption-k14-415102.py (sha `97cb9a96`):
  structural descendant of the k13 measurer (`68a0ebf2`); re-verifies
  every pin (graph, update8, policy, quarantine, board, BASE/SCEN
  cache shas, increment, manifest, the three published hand-merge
  audits under the G6 AMENDMENT, BASE-side reaudit output shas)
  fail-closed, then CONFIRMS all ten pre-registered delta items of
  the declaration (ZERO class-status flips; census 34,334/186/39/390
  identical; ladder 796 STAY with ZERO rank churn; serving class
  12264 rank 1 unknown_now 28 -> 27 via its OWN row; co-owners
  12277/12278/34336 drop 108 -> 107, 111 -> 110, 110 -> 109
  off-ladder; update8 resolved 307 -> 308 at index 123 (baseline
  position 12021), remaining_now 31,321, win-hit groups 40,
  groups_free_now 131; worklist 64,233 -> 64,232 with new head s5
  415103 key 1152921504623625249:0 legal 78 (second row s5 415104
  key 1152921504640402465:0 legal 85); joint greedy 43,170 -> 43,169;
  exactly one per-root re-route root 5 2,860 -> 2,859;
  group_best_options_nonfree 2,076; inputs 6,921 -> 6,922 rows, LOSS
  6,687 -> 6,688, cache_rows_in_universe 1,077 -> 1,078,
  known_universe_indices 1,100 -> 1,101) plus the internal LOSS-row
  tamper battery (flip-to-WIN counterfactual win-hits ALL FOUR owner
  classes to unknown 34,331 / excluded_now 189 exactly; delete
  restores BASE; append reproduces SCEN; tampered caches break the
  sha gate).  Run x3 pre-declaration and x3 fresh post-declaration,
  census outputs byte-identical: output/census-deltas-k14-415102-adoption.json
  (accepted pin `eb07e47a`).
- scripts/battery-external-k14-415102.py (sha `aba9aadf`): external
  tamper battery MT1-MT4 (SCEN verdict flip, BASE closure tamper,
  manifest nodes tamper, SCEN worklist row deletion) 4/4
  fail-closed + clean control PASS (census byte-identical to the
  accepted pin); stdout in output/tamper-battery-stdout.log
  (`b47412fa`).

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264, 12277, 12278, 34336 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs without
access to the user's computer (scheduled task); publication is via
the GitHub API only.
