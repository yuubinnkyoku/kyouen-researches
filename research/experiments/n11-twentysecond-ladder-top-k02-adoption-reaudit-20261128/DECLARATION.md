# Declaration: n11 twenty-second ladder-top k02 adoption reaudit flip-census/refresh (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane. Published BEFORE
the SCEN refresh runs of this Part. Any parallel lane must not measure
this adoption's flip-census until this Part's completion log appears.

## Scope

WIN-side flip-census review of the twenty-second ladder-top k02
canonical adoption (declaration `f263af6a`, completion `a803025a`;
new head of record `de640809...` 6,908 rows WIN 226 / LOSS 6,682):
BASE = the twenty-first ladder-top k02 head of record `b6defe10...`
(6,907 rows WIN 225 / LOSS 6,682; BASE-side census unknown 34,349 /
excluded_now 171 / free_now 39 / excluded 390, from the published
twenty-first k02 reaudit refresh outputs `9a62770d`), SCEN = the
twenty-second ladder-top k02 head of record `de640809...`.
Declaration HEAD pin:
`a803025a5abc3fa9271a6590c0d9ff907aad6101` (twenty-second k02
adoption completion log; this lane).

## Pre-registered prediction (with caveat)

- Adopted row: k02 `1152921504624705536:68719476736` (serving class
  34269, s5_index 809575, legal 90, WIN(1) nodes 9,765,071; increment
  `25a7f908...`). Owner class union derived from the frozen graph via
  `809575 in s4_cost[ci]`: **[25815, 25867, 26064, 34269]** (4 owner
  classes; matches the adoption kit's owner-union precheck).
- Pre-declaration precheck (published BASE bytes + frozen graph only,
  this host, replicating the refresh's own status logic): at BASE,
  owner classes 25815 (cost 105, all unknown) and 26064 (cost 111,
  all unknown) are `unknown`; owner class 25867 (cost 103, 100
  unknowns) and the serving class 34269 (cost 54, unknown_now 9,
  ladder rank 1) are ALREADY `excluded_now` - the standing
  shared-owner PRE-EXCLUSION caveat MATERIALIZES for both.
- Predicted: exactly TWO owner classes, **[25815, 26064]**, flip
  unknown -> excluded_now (the measured flip list is a STRICT SUBSET
  of the owner union; the class20421 k05 / twenty-first k02
  precedents). Naive census unknown 34,349 -> 34,347 / excluded_now
  171 -> 173 / free_now 39 / excluded 390.
- The serving class 34269 STAYS in the closure ladder (unknown_now
  9 -> 8 != 0; ladder rows predicted 797 -> 797, entered [], left
  []; rank churn measured - its unknown_now decrement may re-sort
  the cheapest-option ranking; NO ladder EXIT). Owner classes 25815
  and 26064 are predicted to STAY outside the ladder (105/111
  remaining unknowns keep them out of the cheapest-option ranking;
  re-routes measured).
- Probing worklist naive 64,249 -> 64,248 (the adopted key's own
  membership row leaves; serving-class and newly-excluded re-ranking
  may churn the composition further; measured, NOT a coverage claim).
  Joint greedy re-measured both sides; per-root greedy re-routes
  measured.
- The adopted s5 index 809575: update8 baseline requirement change
  measured (25815/26064 are NOT known to be update8 plan-group
  classes; resolved/remaining_now and groups_free_now are MEASURED
  quantities of this Part). Win-hit group set predicted to possibly
  GROW (25815/26064 newly excluded_now may add win-hit groups;
  measured, NOT a prediction).
- **Caveat (standing)**: an owner class may hold further unknown
  children and merely decrement (they do not here: 25815/26064 have
  no WIN child at BASE and their flip is driven solely by the
  adopted row), or shared-owner pre-exclusion may suppress a flip
  (it does here, for 25867 and 34269); greedy re-routes may churn
  per-root and joint quantities; the measured census replaces this
  prediction. The ladder STAY is expected but is a MEASURED
  quantity of this Part, not an assumption.

## Method (fail-closed, template = twenty-first k02 reaudit kit `9a62770d`)

- Refresh: 3-region byte-clone of the published twenty-first k02
  adoption-reaudit refresh (docstring, CACHE path to the
  twenty-second k02 adoption kit head cache, expected cache sha
  `de640809...`); 3 sequential runs must be byte-identical; outputs
  to the kit reaudit/output.
- BASE-side pin reproduction (disclosed standing anchor, reads BASE
  bytes only, executed BEFORE this declaration): 1 run of the
  published twenty-first k02 refresh (unchanged bytes, CACHE
  `b6defe10...`) reproduced the published twenty-first reaudit
  outputs byte-for-byte on this host.
- Measurer: structural adaptation of the twenty-first k02 measurer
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
