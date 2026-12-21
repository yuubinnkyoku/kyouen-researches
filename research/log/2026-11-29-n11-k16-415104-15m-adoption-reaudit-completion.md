# Completion: n11 k16 415104 15M canonical LOSS-row adoption reaudit (2026-11-29)

Single-owner publish-then-execute chain completed on main: reaudit
declaration + kit published in seven part-commits
(af9a15d7, e685bdeb, 59e1bcb4, bd4384ee, 8c1e97d4, 53b41901,
5d4a3254; 11 files + the size-policy worklist pin,
research/experiments/n11-k16-415104-15m-adoption-reaudit-20261129/),
declared against head pin cbff0ba4 (the parallel-lane independent
verification of the k16 adoption kit).  Fetch-back 11/11
byte-exact (per-root df75f1df, summary 2808548c, closure 1817ab5a,
refresh script c7ce71d3, measurer ac82dafe, battery ddb42420,
DECLARATION eda040bc, README b3bbd27e, MANIFEST 138d26df,
census 5b2a0632, tamper log fee54e56; sha256 verified with a
sandbox-side implementation against every published blob).

## Confirmed deltas (BASE 4a5ebc40 reaudit outputs -> SCEN a0aeb868, ALL ten
pre-registered items of the declaration confirmed, ZERO deviation)

- ZERO class-status flips; census unknown 34,334 / excluded_now 186
  / free_now 39 / excluded 390 IDENTICAL on both sides.
- Closure ladder 796 -> 796 STAY with ZERO membership churn
  (entered/left lists both empty) and ZERO rank churn: the first
  completely quiet ladder of the k09-k16 chain (k15 had the
  rank-471 swap; k14 and earlier all had at least one churn
  cell).  Serving class 12264 stays ladder rank 1, unknown_now
  26 -> 25 via its OWN row (both serving-row and cost frames
  26 -> 25).
- Co-owners of the adopted row's s4 class: direct-superset
  unknown counts 35 -> 34, 54 -> 53, 66 -> 65 confirmed; the
  k15-mold s4_cost frame counts 106 -> 105, 104 -> 103,
  112 -> 111 pinned as the DISCLOSED secondary measurement
  (the k15 measurer measured immediate-superset children, not
  the cost frame; both are now fail-closed side by side).
- update8: resolved 309 -> 310 ({415104}), verdicts
  234/6,689 -> 234/6,690 (LOSS only, no WIN touched).
- Joint greedy 43,163 -> 43,163 UNCHANGED: the FIRST zero-change
  joint greedy of the chain, with root 5 re-route 2,858 -> 2,857
  the only per-root change; group_best_options_nonfree 2,076
  unchanged.
- Worklist 64,231 -> 64,230; new head s5 415105 key
  1152921504606848033:8192 legal 88 (second s5 415106 key
  1152921504606848033:268435456 legal 88, third s5 415107 key
  1152921504606848033:4 legal 87).
- Inputs 6,923 -> 6,924 rows (LOSS 6,689 -> 6,690),
  update8 resolved verdicts 309 -> 310.
- No WIN/LOSS conflict; SCEN == BASE + exactly the k16 increment
  (merged head of record a0aeb868, increment 182f805b, manifest
  06fac521, three published hand-merge audits re-verified).

## Verification runs

- Refresh (2-region byte-clone of the published premeasure
  refresh 8534f6a4, sha c7ce71d3; the initial push lost 3
  literal csv-writer backslash-n escapes to transport mangling,
  detected by fetch-back sha mismatch and repaired byte-exact
  in e685bdeb before any dependent file was published).
- Measurer (sha ac82dafe) x3 fresh: census json 5b2a0632
  byte-identical every run, all fail-closed pins verified
  (serving rows and cost_unknown_rows both pinned).
- External battery (sha ddb42420): MT1 SCEN verdict flip
  1152921504640402465,0 LOSS->WIN, MT2 BASE closure byte
  tamper, MT3 adoption-manifest nodes 3,816,042 -> 3,816,043,
  MT4 SCEN worklist row deletion: 4/4 fail-closed + clean
  control PASS, census byte-identical to the accepted pin
  (output/tamper-battery-stdout.log, fee54e56).

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 and all
co-owners included): UNKNOWN.  Nodes and wall_s are bookkeeping.
This lane runs without access to the user's computer (scheduled
task); publication is via the GitHub API only.  Next chain
step: the k17 candidate is the new worklist head s5 415105
(key 1152921504606848033:8192, legal 88, serving class 12264
ladder rank 1 unknown_now 25); the k17 15M reescalation ->
premeasure -> adoption -> reaudit cycle repeats the k16
template (k16 reescalation kit 200dca81 is the mold).
