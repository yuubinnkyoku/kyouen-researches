# n11 k10 415098 15M canonical LOSS-row adoption reaudit kit (2026-11-29)

Declaration: commit f4426563 (research/log/2026-11-29-n11-k10-415098-15m-adoption-reaudit-declaration.md),
HEAD pin b7373876.  Publish-then-execute; every pre-registered sha and
measured delta matched the fresh post-declaration execution with ZERO
deviation.

## What this kit is

The flip-census reaudit of the SECOND consecutive worklist-head
LOSS-row adoption of the chain (adoption kit 57b1a7fa, new head of
record 4dced109 6,918 rows WIN 234 / LOSS 6,684):

- BASE side: the published k09 reaudit standing anchors (head f532e6ed
  6,917/234/6,683; reaudit outputs summary 6af24350, closure ea99f7c7,
  per-root 46f14f84, worklist pin bfaee1c7 unpublished per size policy).
- SCEN side: this kit's reaudit refresh outputs, byte-identical to the
  published premeasure scratch (commit 49950cd1) in closure-classes.csv,
  per-root-coverage.csv and probe-worklist.csv; refresh-summary.json
  differs only in the disclosed cache-path field (sha d8b4c688).

## Measured deltas (all pre-registered in the declaration, all confirmed)

- ZERO class-status flips (census unknown 34,334 / excluded_now 186 /
  free_now 39 / excluded 390 IDENTICAL both sides; a LOSS row excludes
  nothing; serving class 12264 pre-excluded at BASE and stays
  excluded_now; co-owners 12273, 12274, 24674 stay unknown).
- Closure ladder 796 -> 796 STAY, zero entries, zero exits, exactly ZERO
  rank churn (the second consecutive no-movement Part of the chain);
  serving class 12264 stays rank 1, unknown_now 32 -> 31 via its OWN
  row; the off-ladder co-owners drop 106 -> 105, 104 -> 103, 112 -> 111
  via the same row.
- update8: resolved 303 -> 304 (415098 inserted at index 119 between
  415097 and 423887), remaining_now 31,321 unchanged, win-hit groups 40
  unchanged, groups_free_now 131 unchanged.
- Worklist 64,237 -> 64,236 (-1: the single s5 415098 probe row; new
  head s5 415099 key 1152921504606856225:0 legal 91, class_unknown_now
  31).  Joint greedy 43,174 -> 43,173; exactly one per-root re-route
  (root 5: 2,864 -> 2,863); group_best_options_nonfree 2,076 unchanged;
  inputs cache_rows 6,917 -> 6,918 (WIN 234 unchanged, LOSS 6,683 ->
  6,684), cache_rows_in_universe 1,073 -> 1,074, known_universe_indices
  1,096 -> 1,097.

## Verification

- Refresh reaudit/scripts/refresh-adoption-k10-415098.py (3-region
  byte-clone of the published k09 reaudit refresh 7643fe27) run x3 fresh
  post-declaration: outputs byte-identical across runs and to the
  pre-registered scratch shas (closure 09ded2c5, per-root a8f0397e,
  summary d8b4c688, worklist bb8d274c).
- Measurer scripts/measurer-adoption-k10-415098.py (structural
  descendant of the published k09 measurer c3cc5e9a) run x3 fresh
  post-declaration: census json byte-identical x3, sha 5a6e6bf3; all
  fail-closed pins and pre-registered assertions PASS; the internal
  tamper battery confirms the LOSS->WIN counterfactual win-hits ALL
  FOUR owner classes (census unknown 34,331 / excluded_now 189).
- External battery scripts/battery-external-k10-415098.py: MT1
  SCEN-verdict-flip, MT2 BASE-closure byte-tamper, MT3 adoption-manifest
  nodes tamper, MT4 SCEN-worklist row deletion 4/4 fail-closed + clean
  control PASS (output/tamper-battery-stdout.log).
- probe-worklist.csv (3,713,608 bytes, sha bb8d274c) is UNPUBLISHED per
  the size policy, pinned by sha and re-derived byte-identically by
  every fresh refresh run.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264, 12273, 12274, 24674 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs without
access to the user's computer (scheduled task); publication is via the
GitHub API only.
