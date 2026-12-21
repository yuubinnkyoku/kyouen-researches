# n11 k09 415097 15M canonical LOSS-row adoption reaudit kit (2026-11-29)

Declaration: commit 9729477b (research/log/2026-11-29-n11-k09-415097-15m-adoption-reaudit-declaration.md),
HEAD pin d88d62be.  Publish-then-execute; every pre-registered sha and
measured delta matched the fresh post-declaration execution with ZERO
deviation.

## What this kit is

The flip-census reaudit of the FIRST worklist-head LOSS-row adoption of
the k01-k09 chain (adoption kit 97390d06, new head of record f532e6ed
6,917 rows WIN 234 / LOSS 6,683):

- BASE side: the published k08 reaudit standing anchors (head 420644be
  6,916/234/6,682; reaudit outputs summary b74df42d, closure 4a345d68,
  per-root d9668bab, worklist pin 0fdb7d03 unpublished per size policy).
- SCEN side: this kit's reaudit refresh outputs, byte-identical to the
  published premeasure scratch (commit a522abe5) in closure-classes.csv,
  per-root-coverage.csv and probe-worklist.csv; refresh-summary.json
  differs only in the disclosed cache-path field (sha 6af24350).

## Measured deltas (all pre-registered in the declaration, all confirmed)

- ZERO class-status flips (census unknown 34,334 / excluded_now 186 /
  free_now 39 / excluded 390 IDENTICAL both sides; a LOSS row excludes
  nothing; serving class 12264 pre-excluded at BASE and stays
  excluded_now; co-owners 12271, 12272, 32179 stay unknown).
- Closure ladder 796 -> 796 STAY, zero entries, zero exits, exactly ZERO
  rank churn - the first Part of the adoption chain with no
  ladder-membership and no rank movement at all; serving class 12264
  stays rank 1, unknown_now 33 -> 32 via its OWN row; the off-ladder
  co-owners drop 104 -> 103, 106 -> 105, 108 -> 107 via the same row.
- update8: resolved 302 -> 303 (415097 inserted between 415096 and
  423887), remaining_now 31,321 unchanged, win-hit groups 40 unchanged,
  groups_free_now 131 unchanged.
- Worklist 64,238 -> 64,237 (-1: the single s5 415097 probe row; new
  head s5 415098 key 1152921504606880801:0 legal 85, class_unknown_now
  32).  Joint greedy 43,175 -> 43,174; exactly one per-root re-route
  (root 5: 2,865 -> 2,864); group_best_options_nonfree 2,076 unchanged;
  inputs cache_rows 6,916 -> 6,917 (WIN 234 unchanged, LOSS 6,682 ->
  6,683), cache_rows_in_universe 1,072 -> 1,073, known_universe_indices
  1,095 -> 1,096.

## Verification

- Refresh reaudit/scripts/refresh-adoption-k09-415097.py (3-region
  byte-clone of the published k08 reaudit refresh 815573e5) run x3 fresh
  post-declaration: outputs byte-identical across runs and to the
  pre-registered scratch shas.
- Measurer scripts/measurer-adoption-k09-415097.py (structural
  descendant of the published k08 measurer 1fbda960) run x3 fresh
  post-declaration: census json byte-identical x3, sha 67693c4c; all
  fail-closed pins and pre-registered assertions PASS; the internal
  tamper battery confirms the LOSS->WIN counterfactual win-hits ALL
  FOUR owner classes (census unknown 34,331 / excluded_now 189).
- External battery scripts/battery-external-k09-415097.py: MT1
  SCEN-verdict-flip, MT2 BASE-closure byte-tamper, MT3 adoption-manifest
  nodes tamper, MT4 SCEN-worklist row deletion 4/4 fail-closed + clean
  control PASS (output/tamper-battery-stdout.log).
- probe-worklist.csv (3,713,661 bytes, sha bfaee1c7) is UNPUBLISHED per
  the size policy, pinned by sha and re-derived byte-identically by
  every fresh refresh run.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264, 12271, 12272, 32179 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs without
access to the user's computer (scheduled task); publication is via the
GitHub API only.
