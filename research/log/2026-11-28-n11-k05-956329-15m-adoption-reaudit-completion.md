# Completion: n11 k05 956329 15M adoption reaudit flip-census (COMPLETE)

Completion log of the k05 956329 15M adoption reaudit flip-census
Part declared single-owner publish-then-execute (declaration
commit `164877a2`, declaration HEAD pin `92698622`).  Kit
published in ONE commit `89a49cbb`
(`research/experiments/n11-k05-956329-15m-adoption-reaudit-20261128/`,
11 files, fetch-back verified 11/11 byte-identical against the
raw CDN at the kit commit; worklist regen pinned in the census
json `e194a424`/3,713,498 B, UNPUBLISHED per size policy).

## Result: declaration prediction HOLDS EXACTLY, ZERO deviation

- Status flips: exactly **[34080, 34081, 34903] unknown ->
  excluded_now** (3/3 predicted flips, no extras, strict subset of
  the owner union [34080, 34081, 34269, 34903]).  Serving class
  34269 already excluded_now at BASE (shared-owner PRE-EXCLUSION
  caveat MATERIALIZED, exactly as for k04).
- Census: unknown 34,340 -> 34,337 / excluded_now 180 -> 183 /
  free_now 39 / excluded 390.  Ladder: 34269 STAYS, rank 1 kept,
  unknown_now 4 -> 3, rows 797 -> 797, no exit, zero rank churn.
- update8: resolved 298 -> 299 (new_resolved [956329] inside the
  frozen baseline requirement), remaining_now 31,321,
  groups_free_now 131, win-hit groups 40 -> 40 identical.
- Scheduling: joint greedy 43,177 -> 43,176; worklist
  64,244 -> 64,243; per-root re-routes root 12 2,924 -> 2,923 and
  root 24 2,768 -> 2,767 (free_now/uncovered identical, 20 roots).

## Fresh post-declaration executions (all byte-identical)

- SCEN refresh x3 sequential fresh runs: closure `f090a663`,
  per-root `eff8148b`, summary `1a6168bf`, worklist `e194a424`
  (3,713,498 B), each byte-identical to the declared scratch pins.
- Measurer x3: census json `42301f2b` byte-identical; internal
  tamper battery 4/4 PASS flags.
- External tamper battery (byte-clone of the published k04
  external battery, fresh ROOT copy per case): **4/4 fail-closed**
  (MT1 SCEN-cache verdict flip of the adopted WIN row
  `1152921504624672770`, MT2 BASE closure byte-tamper, MT3
  adoption-manifest byte-tamper nodes 10959413 -> 10959414, MT4
  SCEN worklist row deletion; each aborts at a sha/size pin with
  NO census json written) + clean control re-PASS census
  byte-identical.  Log published as kit
  `output/tamper-battery-stdout.log`.
- BASE-side anchor (disclosed in the declaration): the published
  k04 941211 refresh re-run against BASE `d1d68c24` reproduced the
  published k04 reaudit outputs byte-identically x1.

## Disclosed deviation (declaration text, not measurement)

The declaration's tamper-battery parenthetical enumerated the
tamper sites as "SCEN closure / per-root / summary / census json";
the executed canonical battery follows the declaration's operative
clause ("mirroring the k04 reaudit battery") and uses the k04
battery's four sites (SCEN-cache verdict flip / BASE closure /
adoption-manifest / SCEN worklist row deletion).  All executed
cases PASS; no measured value is affected.  Disclosed in the kit
README.

## Non-claims / status guard

Reaudit bookkeeping only; NO verdict consumed.  The standard 11x11
empty board: UNKNOWN.  All 19 central-reply roots: UNKNOWN.
Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (34269, 34080, 34081, 34903
included): UNKNOWN.  Nodes are bookkeeping, never verdicts.  This
lane runs without access to the user's computer (scheduled task);
publication is via the GitHub API only.
