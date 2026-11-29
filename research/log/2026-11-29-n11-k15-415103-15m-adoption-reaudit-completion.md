# Completion: n11 k15 415103 15M canonical LOSS-row adoption reaudit (2026-11-29)

Single-owner publish-then-execute chain completed on main: reaudit
declaration + kit commit `4a5ebc40` (11 files + the size-policy
worklist pin,
research/experiments/n11-k15-415103-15m-adoption-reaudit-20261129/),
head pin `fe8bf42d` (the k15 adoption completion log).  Fetch-back
11/11 byte-exact at the kit commit (sha256sum -c against the
published MANIFEST, all OK, MANIFEST byte-identical).

## Confirmed deltas (BASE 2aa66d04 -> SCEN 54aaa796, ALL ten
pre-registered items of the declaration confirmed, ZERO deviation)

- ZERO class-status flips; census unknown 34,334 / excluded_now 186
  / free_now 39 / excluded 390 IDENTICAL on both sides.
- Closure ladder 796 -> 796 STAY with the FIRST membership churn
  since the k06 reaudit: exactly ONE swap at rank 471 - class
  32191 (unknown 97) EXITS, class 12279 (unknown 97) ENTERS at the
  same rank 471 - and ZERO rank churn at every other ladder cell;
  serving class 12264 stays ladder rank 1, unknown_now 27 -> 26
  via its OWN row.
- Owner union of s5 415103 RE-MEASURED at the frozen graph:
  [12264, 12279, 12280, 34055] (no erratum this Part; confirms the
  adoption kit wording; only 12264 shared with the k14 row's
  union [12264, 12277, 12278, 34336]).  Off-ladder co-owners
  12280/34055 drop 103 -> 102 and 101 -> 100 via the SAME row;
  the co-owner 12279 drops 98 -> 97 and crosses the unknown-97 tie
  at ladder rank 471, driving the membership swap.
- update8: resolved 308 -> 309 (415103 at index 124, between
  415102 and 423887, baseline position 12022); remaining_now
  31,321; win-hit groups 40 unchanged; groups_free_now 131,
  total_groups 2,261, union_size_baseline 31,859 unchanged.
- Worklist 64,232 -> 64,231; new head s5 415104 key
  1152921504640402465:0 legal 85 (second s5 415105 key
  1152921504606848033:8192 legal 88).
- Joint greedy 43,169 -> 43,163 - the FIRST multi-item
  joint-greedy drop of the chain (k09-k14 were all -1), with
  exactly 1 per-root reroute: root 5 2,859 -> 2,858;
  group_best_options_nonfree 2,076 unchanged.
- Inputs 6,922 -> 6,923 rows (LOSS 6,688 -> 6,689),
  cache_rows_in_universe 1,078 -> 1,079, known_universe_indices
  1,101 -> 1,102.
- No WIN/LOSS conflict; SCEN == BASE + exactly the k15 increment
  (three published hand-merge audits 09519fd1/7ad79edc/4dc38a43
  re-verified).

## Verification runs

- Refresh (byte-clone of the k15 premeasure refresh 1c1644e7,
  sha 37e164e1; docstring + CACHE path only) x3 fresh
  post-declaration: closure d64b8b1a / per-root b1f34723 /
  worklist 403bbc82 (3,713,343 B, unpublished per size policy)
  byte-identical to the published premeasure SCEN outputs (commit
  3606a1df); summary 039f62ad differs from the premeasure summary
  52e720ca in exactly the one cache-path field.
- Measurer (sha 04e540e8) x3 fresh post-declaration: census json
  7a845669 byte-identical every run, all fail-closed pins
  verified, internal tamper battery 4/4 (flip-to-WIN
  counterfactual win-hits all four owner classes to unknown
  34,331 / excluded_now 189 exactly).
- External battery (sha 1a7ee942): MT1-MT4 4/4 fail-closed +
  clean control PASS, census byte-identical to the accepted pin
  (output/tamper-battery-stdout.log, 54db7df7).

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair
{100,108}: UNKNOWN.  Every closure class (12264, 12279, 12280,
34055 included): UNKNOWN.  Nodes and wall_s are bookkeeping.
This lane runs without access to the user's computer (scheduled
task); publication is via the GitHub API only.  Next chain step:
the k16 candidate is the new worklist head s5 415104 (key
1152921504640402465:0, legal 85, serving class 12264); the k16
15M reescalation -> premeasure -> adoption -> reaudit cycle
repeats the k15 template.
