# Completion: n11 k13 415101 15M canonical LOSS-row adoption reaudit (2026-11-29)

Single-owner publish-then-execute chain completed on main: reaudit
kit commit `c21f2a67` (11 files + the size-policy worklist pin,
research/experiments/n11-k13-415101-15m-adoption-reaudit-20261129/),
head pin `b6dfd24d` (the k13 adoption completion log).  Fetch-back
10/10 byte-exact at the kit commit.

## Confirmed deltas (BASE ad76f552 -> SCEN a53b5863, ALL ten
pre-registered items of the declaration confirmed, ZERO deviation)

- ZERO class-status flips; census unknown 34,334 / excluded_now 186
  / free_now 39 / excluded 390 IDENTICAL on both sides.
- Closure ladder 796 -> 796 STAY, zero entries, zero exits,
  exactly ZERO rank churn (FIFTH consecutive no-movement Part);
  serving class 12264 stays ladder rank 1, unknown_now 29 -> 28
  via its OWN row.
- Owner union of s5 415101 RE-MEASURED at the frozen graph:
  [12264, 12275, 12276, 34702] (no erratum this Part; confirms the
  adoption kit wording).  Off-ladder co-owners drop 107 -> 106,
  111 -> 110, 107 -> 106 via the SAME row.
- update8: resolved 306 -> 307 (415101 at index 122, between
  415100 and 415102, baseline position 12020); remaining_now
  31,321; win-hit groups 40 unchanged; groups_free_now 131,
  total_groups 2,261, union_size_baseline 31,859 unchanged.
- Worklist 64,234 -> 64,233; new head s5 415102 key
  1152921504615236641:0 legal 92 class_unknown_now 28 (second
  s5 415103 key 1152921504623625249:0 legal 78).
- Joint greedy 43,171 -> 43,170 (exactly 1 reroute: root 5
  2,861 -> 2,860); group_best_options_nonfree 2,076 unchanged.
- Inputs 6,920 -> 6,921 rows (LOSS 6,686 -> 6,687),
  cache_rows_in_universe 1,076 -> 1,077, known_universe_indices
  1,099 -> 1,100.
- No WIN/LOSS conflict; SCEN == BASE + exactly the k13 increment
  (three published hand-merge audits caa5ba82/aab4493d/1eaafdda
  re-verified).

## Verification runs

- Refresh (3-region byte-clone of the k13 premeasure refresh,
  sha ab589b35) x3: closure bdfd369c / per-root 375f7f7a /
  worklist aec7ffed (3,713,449 B, unpublished per size policy)
  byte-identical to the published premeasure SCEN outputs
  (commit 548d959f); summary f89f3591 differs from the premeasure
  summary 0958b404 in exactly the one cache-path field.
- Measurer (sha 68a0ebf2) x3: census json 72e65bf9 byte-identical
  every run, all fail-closed pins verified, internal tamper
  battery 4/4 (flip-to-WIN counterfactual win-hits all four owner
  classes to unknown 34,331 / excluded_now 189 exactly).
- External battery (sha e7ef0a05): MT1-MT4 4/4 fail-closed +
  clean control PASS, census byte-identical to the accepted pin
  (output/tamper-battery-stdout.log, 7cb9cd1b).

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair
{100,108}: UNKNOWN.  Every closure class (12264, 12275, 12276,
34702 included): UNKNOWN.  Nodes and wall_s are bookkeeping.
This lane runs without access to the user's computer (scheduled
task); publication is via the GitHub API only.  Next chain step:
the k14 candidate is the new worklist head s5 415102 (key
1152921504615236641:0, legal 92, serving class 12264); the k14
15M reescalation -> premeasure -> adoption -> reaudit cycle
repeats the k13 template.
