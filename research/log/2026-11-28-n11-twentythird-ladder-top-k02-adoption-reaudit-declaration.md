# Declaration: n11 twenty-third ladder-top k02 adoption reaudit flip-census/refresh (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane. Published BEFORE
the SCEN refresh runs of this Part. Any parallel lane must not measure
this adoption's flip-census until this Part's completion log appears.

## Scope

WIN-side flip-census review of the twenty-third ladder-top k02
canonical adoption (declaration `9e5ca1dd`, kit `4201aaf3`;
new head of record `56586289...` 6,909 rows WIN 227 / LOSS 6,682):
BASE = the twenty-second ladder-top k02 head of record `de640809...`
(6,908 rows WIN 226 / LOSS 6,682; BASE-side census unknown 34,347 /
excluded_now 173 / free_now 39 / excluded 390, from the published
twenty-second k02 reaudit refresh outputs `d1c2f02d`), SCEN = the
twenty-third ladder-top k02 head of record `56586289...`.
Declaration HEAD pin:
`84347694d6aeccc1eb49397ecaf50d7c3809a457` (current main HEAD at
declaration time; the k03 WIN pillars Part `2ed19169` is owned by a
parallel lane and is path-independent of this reaudit).

## Pre-registered prediction (with caveat)

- Adopted row: k02 `1152921573344149504:68719476736` (serving class
  34269, s5_index 900276, legal 82, WIN(1) nodes 3,036,572; increment
  `bc525128...`). Owner class union derived from the frozen graph via
  `900276 in s4_cost[ci]`: **[30322, 34269]** (2 owner classes;
  matches the adoption kit's owner-union precheck).
- Pre-declaration precheck (published BASE bytes + frozen graph only,
  this host, replicating the refresh's own status logic): at BASE,
  owner class 30322 (cost 100, all unknown) is `unknown`; the serving
  class 34269 (cost 54, unknown_now 8, ladder rank 1) is ALREADY
  `excluded_now` - the standing shared-owner PRE-EXCLUSION caveat
  MATERIALIZES for the serving class.
- Predicted: exactly ONE owner class, **[30322]**, flips
  unknown -> excluded_now (the measured flip list is a STRICT SUBSET
  of the owner union; the class20421 k05 / twenty-first k02 /
  twenty-second k02 precedents). Naive census unknown 34,347 ->
  34,346 / excluded_now 173 -> 174 / free_now 39 / excluded 390.
- The serving class 34269 STAYS in the closure ladder (unknown_now
  8 -> 7 != 0; ladder rows predicted 797 -> 797, entered [], left
  []; rank churn measured - its unknown_now decrement may re-sort
  the cheapest-option ranking; NO ladder EXIT). The owner class
  30322 is predicted to STAY outside the ladder (100 remaining
  unknowns keep it out of the cheapest-option ranking; re-routes
  measured).
- Probing worklist naive 64,248 -> 64,247 (the adopted key's own
  membership row leaves; serving-class and newly-excluded
  re-ranking may churn the composition further; measured, NOT a
  coverage claim). Joint greedy re-measured both sides; per-root
  greedy re-routes measured.
- The adopted s5 index 900276 sits INSIDE the frozen update8
  baseline requirement (precheck on the published update8 bytes),
  so resolved is predicted 294 -> 295; remaining_now / groups_free_now
  are MEASURED quantities of this Part. Win-hit group set predicted
  unchanged 40 -> 40 (30322 is NOT an update8 plan group class and
  the serving class 34269's 5 plan groups are ALREADY win-hit at
  BASE; measured, NOT a prediction).
- **Caveat (standing)**: an owner class may hold further unknown
  children and merely decrement (it does not here: 30322 has no WIN
  child at BASE and its flip is driven solely by the adopted row),
  or shared-owner pre-exclusion may suppress a flip (it does here,
  for the serving class 34269); greedy re-routes may churn per-root
  and joint quantities; the measured census replaces this
  prediction. The ladder STAY is expected but is a MEASURED
  quantity of this Part, not an assumption.

## Method (fail-closed, template = twenty-second k02 reaudit kit `d1c2f02d`)

- Refresh: 3-region byte-clone of the published twenty-second k02
  adoption-reaudit refresh (docstring, CACHE path to the
  twenty-third k02 adoption kit head cache, expected cache sha
  `56586289...`); 3 sequential runs must be byte-identical; outputs
  to the kit reaudit/output.
- BASE-side pin reproduction (disclosed standing anchor, reads BASE
  bytes only, executed BEFORE this declaration): 1 run of the
  published twenty-second k02 refresh (unchanged bytes, CACHE
  `de640809...`) reproduced the published twenty-second reaudit
  outputs byte-for-byte on this host (summary `32dc2595`, closure
  `b5a0675b`, per-root `196d3b65`, worklist regen `29a81538` /
  3,713,818 B).
- Measurer: structural adaptation of the twenty-second k02 measurer
  with expected values pinned from the first measured run; 3 runs
  byte-identical (census json). External tamper battery 4/4
  fail-closed (SCEN-cache verdict flip, BASE closure byte-tamper,
  adoption-manifest byte-tamper, SCEN worklist row deletion - all
  abort before the census json is written) + clean control re-PASS.

## Non-claims / status guard

- NO verdict consumed. Class-status flips and ladder membership are
  census bookkeeping, not class closures and not root verdicts. Even
  with the ladder STAY measured, the serving class 34269 exit/stay is
  a scheduling/census statement, NOT a class closure claim and NOT
  a root verdict.
- The standard 11x11 empty board, the 19 central-reply roots, the
  two-stone root {60,27} and its remaining third moves 100/108 stay
  UNKNOWN. Nodes are bookkeeping, never verdicts.
- This lane runs without access to the user's computer (scheduled
  task); publication is via the GitHub API only.
