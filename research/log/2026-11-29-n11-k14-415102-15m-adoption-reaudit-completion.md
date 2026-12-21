# Completion: n11 k14 415102 15M canonical LOSS-row adoption reaudit (2026-11-29)

Single-owner publish-then-execute chain completed on main: reaudit
declaration commit `9efb110e`, kit commit `4d58ff6c` (11 files + the
size-policy worklist pin,
research/experiments/n11-k14-415102-15m-adoption-reaudit-20261129/),
head pin `1c3ecf6e` (the k14 adoption completion log).  Fetch-back
10/10 byte-exact at the kit commit.

## Confirmed deltas (BASE a53b5863 -> SCEN 2aa66d04, ALL ten
pre-registered items of the declaration confirmed, ZERO deviation)

- ZERO class-status flips; census unknown 34,334 / excluded_now 186
  / free_now 39 / excluded 390 IDENTICAL on both sides.
- Closure ladder 796 -> 796 STAY, zero entries, zero exits,
  exactly ZERO rank churn (SIXTH consecutive no-movement Part);
  serving class 12264 stays ladder rank 1, unknown_now 28 -> 27
  via its OWN row.
- Owner union of s5 415102 RE-MEASURED at the frozen graph:
  [12264, 12277, 12278, 34336] (no erratum this Part; confirms the
  adoption kit wording; only 12264 shared with the k13 row's
  union [12264, 12275, 12276, 34702]).  Off-ladder co-owners drop
  108 -> 107, 111 -> 110, 110 -> 109 via the SAME row.
- update8: resolved 307 -> 308 (415102 at index 123, between
  415101 and 423887, baseline position 12021); remaining_now
  31,321; win-hit groups 40 unchanged; groups_free_now 131,
  total_groups 2,261, union_size_baseline 31,859 unchanged.
- Worklist 64,233 -> 64,232; new head s5 415103 key
  1152921504623625249:0 legal 78 (second s5 415104 key
  1152921504640402465:0 legal 85).
- Joint greedy 43,170 -> 43,169 (exactly 1 reroute: root 5
  2,860 -> 2,859); group_best_options_nonfree 2,076 unchanged.
- Inputs 6,921 -> 6,922 rows (LOSS 6,687 -> 6,688),
  cache_rows_in_universe 1,077 -> 1,078, known_universe_indices
  1,100 -> 1,101.
- No WIN/LOSS conflict; SCEN == BASE + exactly the k14 increment
  (three published hand-merge audits 97bc30c1/15faafeb/86c5c13f
  re-verified).

## Verification runs

- Refresh (byte-clone of the k14 premeasure refresh 8dd6d9f6,
  sha 87c3da9f; docstring + CACHE path only) x3 pre-declaration
  and x3 fresh post-declaration: closure e2629760 / per-root
  5b7eb1ab / worklist 9a33be7d (3,713,396 B, unpublished per size
  policy) byte-identical to the published premeasure SCEN outputs
  (commit 51075bfc); summary 39a9e6b0 differs from the premeasure
  summary 2d55d7d0 in exactly the one cache-path field (the
  premeasure summary was reproduced live on this host by running
  the published premeasure script against the published adopted
  head, byte-exact).
- Measurer (sha 97cb9a96) x3 pre-declaration and x3 fresh
  post-declaration: census json eb07e47a byte-identical every
  run, all fail-closed pins verified, internal tamper battery
  4/4 (flip-to-WIN counterfactual win-hits all four owner classes
  to unknown 34,331 / excluded_now 189 exactly).
- External battery (sha aba9aadf): MT1-MT4 4/4 fail-closed +
  clean control PASS, census byte-identical to the accepted pin
  (output/tamper-battery-stdout.log, b47412fa).

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair
{100,108}: UNKNOWN.  Every closure class (12264, 12277, 12278,
34336 included): UNKNOWN.  Nodes and wall_s are bookkeeping.
This lane runs without access to the user's computer (scheduled
task); publication is via the GitHub API only.  Next chain step:
the k15 candidate is the new worklist head s5 415103 (key
1152921504623625249:0, legal 78, serving class 12264); the k15
15M reescalation -> premeasure -> adoption -> reaudit cycle
repeats the k14 template.
