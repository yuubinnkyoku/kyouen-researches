# n11 k11 415099 15M canonical LOSS-row adoption reaudit kit (2026-11-29)

Declaration: research/log/2026-11-29-n11-k11-415099-15m-adoption-reaudit-declaration.md
(first published commit 955d4a76, amended commit ad380f6e: refresh-summary
sha tail corrected; every other pin re-verified byte-exact), HEAD pin
9c43ae03 (the adopted k11 head of record dd36b1df).  Publish-then-execute;
every pre-registered sha and measured delta matched the fresh
post-declaration execution with ZERO deviation.

## What this kit is

The flip-census reaudit of the THIRD consecutive worklist-head LOSS-row
adoption of the chain (adoption kit commits c5d75b85 + ec643fc6, completion
log 9c43ae03, new head of record dd36b1df 6,919 rows WIN 234 / LOSS 6,685):

- BASE side: the published k10 415098 15M adoption-reaudit kit (commit
  fef94632; head of record 4dced109 6,918/234/6,684; reaudit outputs
  summary d8b4c688, closure 09ded2c5, per-root a8f0397e, worklist pin
  bb8d274c unpublished per size policy).
- SCEN side: this kit's reaudit refresh outputs, byte-identical to the
  published premeasure scratch (commit 682ab904) in closure-classes.csv,
  per-root-coverage.csv and probe-worklist.csv; refresh-summary.json
  differs only in the disclosed cache-path field (sha 3bf2f189).

## ERRATUM: owner union of s5 415099

The k11 adoption kit README and completion log state the graph-level
owner union of s5 415099 as [12264, 12273, 12274, 24674], wording
inherited from the k10 Part.  MEASURED at the frozen graph (54f9c364)
the owner union is [12264, 12269, 12270, 34326]; the classes 12273,
12274, 24674 do NOT own the k11 row.  No cache row, verdict, merge byte
or census quantity is affected; the error was confined to the
descriptive owner-union wording.  The declaration pre-registers this
erratum and the measurer uses the MEASURED union throughout.

## Measured deltas (all pre-registered in the declaration, all confirmed)

- ZERO class-status flips (census unknown 34,334 / excluded_now 186 /
  free_now 39 / excluded 390 IDENTICAL both sides; a LOSS row excludes
  nothing; serving class 12264 pre-excluded at BASE and stays
  excluded_now; measured co-owners 12269, 12270, 34326 stay unknown).
- Closure ladder 796 -> 796 STAY, zero entries, zero exits, exactly ZERO
  rank churn (the third consecutive no-movement Part of the chain);
  serving class 12264 stays rank 1, unknown_now 31 -> 30 via its OWN
  row; the off-ladder co-owners drop 108 -> 107, 111 -> 110, 110 -> 109
  via the same row.
- update8: resolved 304 -> 305 (415099 inserted at index 120 between
  415098 and 423887), remaining_now 31,321 unchanged, win-hit groups 40
  unchanged, groups_free_now 131 unchanged.
- Worklist 64,236 -> 64,235 (-1: the single s5 415099 probe row; new
  head s5 415100 key 1152921504606852129:0 legal 78, class_unknown_now
  30; second row s5 415101 legal 87).  Joint greedy 43,173 -> 43,172;
  exactly one per-root re-route (root 5: 2,863 -> 2,862);
  group_best_options_nonfree 2,076 unchanged; inputs cache_rows 6,918
  -> 6,919 (WIN 234 unchanged, LOSS 6,684 -> 6,685),
  cache_rows_in_universe 1,074 -> 1,075, known_universe_indices 1,097
  -> 1,098.

## Verification

- Refresh reaudit/scripts/refresh-adoption-k11-415099.py (3-region
  byte-clone of the published k10 reaudit refresh 2dd55a03, sha
  0db5f2ad) run x3 fresh post-declaration: outputs byte-identical
  across runs and to the pre-registered scratch shas (closure
  a8f0b238, per-root cc61435f, summary 3bf2f189, worklist 7d4a2333).
- Measurer scripts/measurer-adoption-k11-415099.py (structural
  descendant of the published k10 measurer 19a0619d, sha 9a2bf11f) run
  x3 fresh post-declaration: census json byte-identical x3, sha
  1717315d; all fail-closed pins and pre-registered assertions PASS;
  the G6 hand-merge amendment re-verifies the three published
  hand-merge audits; the internal tamper battery confirms the
  LOSS->WIN counterfactual win-hits ALL FOUR measured owner classes
  [12264, 12269, 12270, 34326] (census unknown 34,331 /
  excluded_now 189).
- External battery scripts/battery-external-k11-415099.py (sha
  c6daae4c): MT1 SCEN-verdict-flip, MT2 BASE-closure byte-tamper, MT3
  adoption-manifest nodes tamper, MT4 SCEN-worklist row deletion 4/4
  fail-closed + clean control PASS (output/tamper-battery-stdout.log,
  sha 16b2282a).
- probe-worklist.csv (3,713,555 bytes, sha 7d4a2333) is UNPUBLISHED per
  the size policy, pinned by sha and re-derived byte-identically by
  every fresh refresh run.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264, 12269, 12270, 34326 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs without
access to the user's computer (scheduled task); publication is via the
GitHub API only.
