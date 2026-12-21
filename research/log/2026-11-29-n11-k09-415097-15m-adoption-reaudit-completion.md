# Completion log: n11 k09 415097 15M canonical LOSS-row adoption reaudit (2026-11-29)

COMPLETED per the k08 reaudit precedent (kit 5762112e).  Declaration
`9729477b` (HEAD pin d88d62be), kit `2fb0350c`, fetch-back 11/11
byte-identical.

## Measured result (all pre-registered values confirmed, ZERO deviation)

- ZERO class-status flips; census unknown 34,334 / excluded_now 186 /
  free_now 39 / excluded 390 IDENTICAL on both sides (a LOSS row excludes
  nothing; serving class 12264 pre-excluded at BASE and stays
  excluded_now; co-owners 12271, 12272, 32179 stay unknown).
- Closure ladder 796 -> 796 STAY, zero entries, zero exits, exactly ZERO
  rank churn - the first Part of the adoption chain with no
  ladder-membership and no rank movement at all.  Serving class 12264
  stays rank 1, unknown_now 33 -> 32 via its OWN row; the off-ladder
  co-owners 12271, 12272, 32179 drop 104 -> 103, 106 -> 105, 108 -> 107
  via the same row.
- update8: resolved 302 -> 303 (415097 inserted between 415096 and
  423887), remaining_now 31,321 unchanged, win-hit groups 40 unchanged,
  groups_free_now 131 unchanged.
- Worklist 64,238 -> 64,237 (-1: the single s5 415097 probe row).  NEW
  worklist head: s5 415098, key 1152921504606880801:0, legal 85, serving
  class 12264, class_unknown_now 32 - the k10 probe target.
- Joint greedy 43,175 -> 43,174; exactly one per-root greedy re-route
  (root 5: 2,865 -> 2,864); group_best_options_nonfree 2,076 unchanged;
  inputs cache_rows 6,916 -> 6,917 (LOSS 6,682 -> 6,683),
  cache_rows_in_universe 1,072 -> 1,073, known_universe_indices
  1,095 -> 1,096.

## Verification

- Refresh x3 fresh post-declaration: outputs byte-identical across
  runs AND to the published premeasure scratch outputs (commit
  a522abe5) in closure/per-root/worklist; refresh-summary differs only
  in the disclosed cache-path field (6af24350).
- Measurer x3 fresh post-declaration: census json byte-identical x3
  (sha 67693c4c); the internal tamper battery confirms the LOSS->WIN
  counterfactual win-hits ALL FOUR owner classes (census unknown 34,331
  / excluded_now 189 exactly).
- External battery 4/4 fail-closed (MT1 SCEN verdict flip, MT2 BASE
  closure byte-tamper, MT3 manifest nodes tamper, MT4 worklist row
  delete) + clean control PASS.
- probe-worklist.csv (3,713,661 bytes, sha bfaee1c7) unpublished per
  size policy, pinned by sha in the kit MANIFEST.

## Chain state after this Part

Canonical head of record: f532e6ed (6,917 rows WIN 234 / LOSS 6,683).
The k01-k09 worklist-head chain is fully adopted and reaudited; the
next probe is k10 = s5 415098 (legal 85) under serving class 12264
(ladder rank 1, unknown_now 32), the new worklist head.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264, 12271, 12272, 32179 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs without
access to the user's computer (scheduled task); publication is via the
GitHub API only.
