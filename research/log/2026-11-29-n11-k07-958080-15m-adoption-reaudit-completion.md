# Completion log: n11 k07 958080 15M adoption reaudit flip-census COMPLETE (2026-11-29)

Single-owner publish-then-execute Part COMPLETE.  Declaration
`ff0afb6e` (HEAD pin `33977a3c`, declaration copy published as
research/log/2026-11-29-n11-k07-958080-15m-adoption-reaudit-declaration.md);
kit `67b2aef0`; fetch-back 12/12 files byte-identical (DECLARATION,
README, MANIFEST, measurer, external battery, refresh, closure,
per-root, summary, census json, tamper log, declaration log copy).

## Measured result (all fail-closed; NO DEVIATION from the
pre-registered values)

- The k07 958080 15M canonical adoption (declaration `02068ad7`,
  kit `4a56c4ea`, completion `1e6d8555`; adopted WIN row k07
  `1152921508919640064:68719476736`, s5 958080, serving class
  34269) advances the head of record `30c2e418...` (6,914/232/6,682)
  -> `5a4234a1...` (6,915/233/6,682).
- **Status flips measured EXACTLY as pre-registered: exactly
  [34255, 34266] unknown -> excluded_now** (2 flips; strict subset
  of the owner union [34255, 34266, 34269]; the serving class
  34269 is pre-excluded at BASE).  Census unknown 34,336 -> 34,334,
  excluded_now 184 -> 186, free_now 39 (Board-verified), excluded
  390.
- **ZERO ladder churn measured EXACTLY as pre-registered**: 797 ->
  797 rows, no entry, no exit, no rank-churn cells; serving class
  34269 STAYS (rank 1, unknown_now 2 -> 1); 34255/34266 outside
  the ladder both sides; the k06-entered 34912 stays INSIDE at
  rank 46 both sides; 721 outside both sides.
- update8: resolved 300 -> 301 (new_resolved [958080], inside the
  frozen baseline requirement); remaining_now 31,321;
  groups_free_now 131; win-hit groups 40 -> 40 IDENTICAL.
- Scheduling: joint greedy 43,176 -> 43,175; worklist 64,241 ->
  64,240; per-root greedy re-routes root 2 6,131 -> 6,130, root 12
  2,924 -> 2,923, root 24 2,766 -> 2,765 (all DOWNWARD;
  free_now/uncovered identical on all 20 roots).
- Fresh runs: refresh x3 byte-identical (closure `2c3c8d00`,
  per-root `7bbe943a`, summary `e2b7b346`, worklist `88c0b187`
  3,713,843 B unpublished per size policy, pinned in the census
  json); measurer x3 census json byte-identical (`5b9693ab`);
  BASE standing anchor reproduced the published k06 reaudit
  outputs byte-for-byte before the declaration.
- External tamper battery **4/4 fail-closed + clean control
  PASS** (MT1 SCEN verdict flip, MT2 BASE closure tamper, MT3
  manifest tamper, MT4 SCEN worklist row delete; clean control
  byte-identical to the accepted x3 pin).

## Status guard

Reaudit bookkeeping only; NO verdict consumed.  The standard
11x11 empty board: UNKNOWN.  All 19 central-reply roots: UNKNOWN.
Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (34269, 34255, 34266, 34912, 721
included): UNKNOWN.  Nodes/expansions/wall_s are bookkeeping.
This lane runs without access to the user's computer (scheduled
task); publication is via the GitHub API only.
