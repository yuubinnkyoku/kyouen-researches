# Completion: n11 k12 415100 15M canonical LOSS-row adoption reaudit (2026-11-29)

Single-owner publish-then-execute chain completed on main: reaudit
kit commit `5b6307d9` (11 files + the size-policy worklist pin,
research/experiments/n11-k12-415100-15m-adoption-reaudit-20261129/),
head pin `86175b2e` (the k12 adoption completion log).  Fetch-back
11/11 byte-exact at the kit commit.

## Confirmed deltas (BASE dd36b1df -> SCEN ad76f552, ALL ten
pre-registered items of the declaration confirmed, ZERO deviation)

- ZERO class-status flips; census unknown 34,334 / excluded_now 186
  / free_now 39 / excluded 390 IDENTICAL on both sides.
- Closure ladder 796 -> 796 STAY, zero entries, zero exits,
  exactly ZERO rank churn (FOURTH consecutive no-movement Part);
  serving class 12264 stays ladder rank 1, unknown_now 30 -> 29
  via its OWN row.
- Owner union of s5 415100 RE-MEASURED at the frozen graph:
  [12264, 12267, 12268, 34880] (no erratum this Part; confirms the
  adoption kit wording).  Off-ladder co-owners drop 96 -> 95,
  103 -> 102, 99 -> 98 via the SAME row.
- update8: resolved 305 -> 306 (415100 at index 121, between
  415099 and 423887); remaining_now 31,321; win-hit groups 40
  unchanged; groups_free_now 131, total_groups 2,261,
  union_size_baseline 31,859 unchanged.
- Worklist 64,235 -> 64,234; new head s5 415101 key
  1152921504611042337:0 legal 87 class_unknown_now 29 (second
  s5 415102 key 1152921504615236641:0 legal 92).
- Joint greedy 43,172 -> 43,171 (exactly 1 reroute: root 5
  2,862 -> 2,861); group_best_options_nonfree 2,076 unchanged.
- Inputs 6,919 -> 6,920 rows (LOSS 6,685 -> 6,686),
  cache_rows_in_universe 1,075 -> 1,076, known_universe_indices
  1,098 -> 1,099.
- No WIN/LOSS conflict; SCEN == BASE + exactly the k12 increment
  (three published hand-merge audits re-verified).

## Verification runs

- Refresh (3-region byte-clone of the k11 reaudit refresh,
  sha bb2e93c9) x3: closure f09bedb8 / per-root aab5113f /
  worklist ac11dc55 (3,713,502 B, unpublished per size policy)
  byte-identical to the published premeasure SCEN outputs
  (commit c5708906); summary d1a7772f differs from the premeasure
  summary 4b6c9b06 in exactly the one cache-path field.
- Measurer (sha 8faa5433) x3: census json a27f2eff byte-identical
  every run, all fail-closed pins verified, internal tamper
  battery 4/4 (flip-to-WIN counterfactual win-hits all four owner
  classes to unknown 34,331 / excluded_now 189 exactly).
- External battery (sha 808d37ac): MT1-MT4 4/4 fail-closed +
  clean control PASS, census byte-identical to the accepted pin
  (output/tamper-battery-stdout.log, e74f47dd).

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair
{100,108}: UNKNOWN.  Every closure class (12264, 12267, 12268,
34880 included): UNKNOWN.  Nodes and wall_s are bookkeeping.
This lane runs without access to the user's computer (scheduled
task); publication is via the GitHub API only.  Next chain step:
the k13 candidate is the new worklist head s5 415101 (key
1152921504611042337:0, legal 87, serving class 12264); the k13
15M reescalation -> premeasure -> adoption -> reaudit cycle
repeats the k12 template.
