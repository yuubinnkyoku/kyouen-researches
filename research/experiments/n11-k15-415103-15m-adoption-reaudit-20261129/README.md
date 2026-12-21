# n11 k15 415103 15M canonical LOSS-row adoption reaudit kit (2026-11-29)

Declaration: DECLARATION.md in this kit (head pin `fe8bf42d`, the k15
adoption completion log; premeasure commit `3606a1df`, adoption
declaration `9ccab44e`, adoption kit `65c165a0`).  Single-owner
publish-then-execute; the premeasure commit `3606a1df` pre-registered
every measured delta and this reaudit CONFIRMED all of them
fail-closed with ZERO deviation.

## What this kit is

The flip-census reaudit of the SEVENTH worklist-head LOSS-row
adoption of the k01-k15 chain (k15 s5 415103, serving class 12264,
owner union [12264, 12279, 12280, 34055] graph-measured; only
12264 shared with the k14 row's union [12264, 12277, 12278,
34336]):

- BASE `2aa66d04...` (6,922 rows WIN 234 / LOSS 6,688, k14 head
  of record; k14 adoption-reaudit kit `4d58ff6c` outputs as the
  BASE side, byte-reproduced on this host).
- SCEN `54aaa796...` (6,923 rows WIN 234 / LOSS 6,689, k15 head
  of record; adoption kit `65c165a0`, declaration `9ccab44e`,
  completion `fe8bf42d`).

## Contents

- reaudit/scripts/refresh-adoption-k15-415103.py (sha `37e164e1`):
  byte-clone of the published k15 premeasure refresh (`1c1644e7`;
  docstring / CACHE path only; the expected cache sha is
  byte-identical because the adopted head equals the premeasure
  SCEN cache byte-for-byte).  Run x3 pre-declaration and x3 fresh
  post-declaration, all outputs byte-identical: closure `d64b8b1a`,
  per-root `b1f34723`, summary `039f62ad` (differs from the
  premeasure summary `52e720ca` in exactly the one cache-path
  field; the premeasure summary was reproduced live on this host
  by running the published premeasure script against the
  published adopted head, byte-exact), worklist `403bbc82`
  (3,713,343 B, UNPUBLISHED per size policy, pinned by sha).
  closure/per-root/worklist are byte-identical to the published
  premeasure SCEN outputs (commit `3606a1df`).
- scripts/measurer-adoption-k15-415103.py (sha `04e540e8`):
  structural descendant of the k14 measurer (`97cb9a96`); re-verifies
  every pin (graph, update8, policy, quarantine, board, BASE/SCEN
  cache shas, increment, manifest, the three published hand-merge
  audits under the G6 AMENDMENT, BASE-side reaudit output shas)
  fail-closed, then CONFIRMS all ten pre-registered delta items of
  the declaration (ZERO class-status flips; census 34,334/186/39/390
  identical; ladder 796 STAY with exactly ONE membership swap at
  rank 471 - 32191 OUT / 12279 IN, the FIRST ladder membership
  churn since the k06 reaudit - and ZERO rank churn at every other
  ladder cell; serving class 12264 rank 1 unknown_now 27 -> 26 via
  its OWN row; co-owners 12279/12280/34055 drop 98 -> 97, 103 ->
  102, 101 -> 100 (12279 off-ladder at BASE, entering the ladder at
  SCEN via the swap); update8 resolved 308 -> 309 at index 124
  (baseline position 12022), remaining_now 31,321, win-hit groups
  40, groups_free_now 131; worklist 64,232 -> 64,231 with new head
  s5 415104 key 1152921504640402465:0 legal 85 (second row s5
  415105 key 1152921504606848033:8192 legal 88); joint greedy
  43,169 -> 43,163, the FIRST multi-item drop of the chain;
  exactly one per-root re-route root 5 2,859 -> 2,858;
  group_best_options_nonfree 2,076; inputs 6,922 -> 6,923 rows,
  LOSS 6,688 -> 6,689, cache_rows_in_universe 1,078 -> 1,079,
  known_universe_indices 1,101 -> 1,102) plus the internal LOSS-row
  tamper battery (flip-to-WIN counterfactual win-hits ALL FOUR
  owner classes to unknown 34,331 / excluded_now 189 exactly;
  delete restores BASE; append reproduces SCEN; tampered caches
  break the sha gate).  Run x3, census outputs byte-identical
  (accepted pin `7a845669`).
- scripts/battery-external-k15-415103.py (sha `1a7ee942`):
  external tamper battery MT1 (SCEN verdict flip LOSS -> WIN), MT2
  (BASE closure byte-tamper), MT3 (adoption-manifest nodes
  tamper), MT4 (SCEN worklist row deletion) 4/4 fail-closed +
  clean control PASS (census byte-identical to the accepted pin);
  stdout log published as output/tamper-battery-stdout.log
  (`54db7df7`).
- reaudit/output/{refresh-summary.json, closure-classes.csv,
  per-root-coverage.csv}: the SCEN-side refresh outputs (shas
  above); probe-worklist.csv UNPUBLISHED per size policy.
- output/census-deltas-k15-415103-adoption.json (sha `7a845669`):
  the measured census deltas, written only after every fail-closed
  assertion passed.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair
{100,108}: UNKNOWN.  Every closure class (12264, 12279, 12280,
34055 included): UNKNOWN.  Nodes and wall_s are bookkeeping.
This lane runs without access to the user's computer (scheduled
task); publication is via the GitHub API only.
