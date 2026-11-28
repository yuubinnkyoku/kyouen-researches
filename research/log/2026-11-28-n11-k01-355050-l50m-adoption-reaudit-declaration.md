# Declaration: n11 k01 355050 L50M adoption reaudit flip-census/refresh (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane. Published BEFORE
the SCEN refresh runs of this Part. Any parallel lane must not measure
this adoption's flip-census until this Part's completion log appears.

## Scope

WIN-side flip-census review of the k01 355050 L50M canonical adoption
(declaration `45225e06`, kit `5d31ea52`; new head of record
`3b83d82a...` 6,910 rows WIN 228 / LOSS 6,682):
BASE = the twenty-third ladder-top k02 head of record `56586289...`
(6,909 rows WIN 227 / LOSS 6,682; BASE-side census unknown 34,346 /
excluded_now 174 / free_now 39 / excluded 390, from the published
twenty-third k02 reaudit refresh outputs `9504469c`), SCEN = the k01
355050 L50M head of record `3b83d82a...`.
Declaration HEAD pin:
`56edd09f9bc1f7774581e66004386a2c14126cfc` (current main HEAD at
declaration time).

## Pre-registered prediction (with caveat)

- Adopted row: k01 `1152921504624738304:68719476736` (serving class
  34269, s5_index 355050, legal 85, WIN(1) nodes 18,182,847 @50M;
  increment `a5f89d6b...`). Owner class union derived from the frozen
  graph via `355050 in s4_cost[ci]`: **[10153, 10691, 34269]**
  (3 owner classes; matches the adoption kit's owner-union precheck,
  graph-recomputed and batch-summary-inherited with exact agreement).
- Pre-declaration precheck (published BASE bytes + frozen graph only,
  this host, replicating the refresh's own status logic): at BASE,
  owner classes 10153 (cost 104, unknown_now 102) and 10691 (cost 96,
  unknown_now 95) are `unknown`; the serving class 34269 (cost 54,
  unknown_now 7, ladder rank 1) is ALREADY `excluded_now` - the
  standing shared-owner PRE-EXCLUSION caveat MATERIALIZES for the
  serving class.
- Predicted: exactly TWO owner classes, **[10153, 10691]**, flip
  unknown -> excluded_now (the measured flip list is a STRICT SUBSET
  of the owner union; the class20421 k05 / twenty-first k02 /
  twenty-second k02 / twenty-third k02 precedents). Naive census
  unknown 34,346 -> 34,344 / excluded_now 174 -> 176 / free_now 39 /
  excluded 390.
- The serving class 34269 STAYS in the closure ladder (unknown_now
  7 -> 6 != 0; ladder rows predicted 797 -> 797, entered [], left
  []; rank churn measured - its unknown_now decrement may re-sort
  the cheapest-option ranking; NO ladder EXIT). The owner classes
  10153 and 10691 are predicted to STAY outside the ladder (their
  remaining unknowns keep them out of the cheapest-option ranking;
  re-routes measured).
- Probing worklist naive 64,247 -> 64,246 (the adopted key's own
  membership row leaves; serving-class and newly-excluded re-ranking
  may churn the composition further; measured, NOT a coverage claim).
  Joint greedy re-measured both sides; per-root greedy re-routes
  measured.
- The adopted s5 index 355050 sits INSIDE the frozen update8 baseline
  requirement (precheck on the published update8 bytes:
  `355050 in required_new_s5`), so resolved is predicted 295 -> 296;
  remaining_now / groups_free_now are MEASURED quantities of this
  Part. Win-hit group set predicted unchanged 40 -> 40 (10153 and
  10691 are NOT update8 plan group classes and the serving class
  34269's plan groups are ALREADY win-hit at BASE; measured, NOT a
  prediction).
- **Caveat (standing)**: an owner class may hold further unknown
  children and merely decrement (it does not here: neither 10153 nor
  10691 has any WIN child at BASE other than via the adopted row),
  or shared-owner pre-exclusion may suppress a flip (it does here,
  for the serving class 34269); greedy re-routes may churn per-root
  and joint quantities; the measured census replaces this
  prediction. The ladder STAY is expected but is a MEASURED
  quantity of this Part, not an assumption.

## Method (fail-closed, template = twenty-third k02 reaudit kit `9504469c`)

- Refresh: 3-region byte-clone of the published twenty-third k02
  adoption-reaudit refresh (docstring, CACHE path to the k01 355050
  adoption kit head cache, expected cache sha `3b83d82a...`); 3
  sequential runs must be byte-identical; outputs to the kit
  reaudit/output.
- BASE-side pin reproduction (disclosed standing anchor, reads BASE
  bytes only, executed BEFORE this declaration): 1 run of the
  published twenty-third k02 refresh (unchanged bytes, CACHE
  `56586289...`) reproduced the published twenty-third reaudit
  outputs byte-for-byte on this host (summary `4911a25f`, closure
  `a50ee4a1`, per-root `993bac6b`, worklist regen `73b5fb09` /
  3,713,754 B).
- Measurer: structural adaptation of the twenty-third k02 measurer
  with expected values pinned from the first measured run; 3 runs
  byte-identical (census json). External tamper battery 4/4
  fail-closed (SCEN-cache verdict flip, BASE closure byte-tamper,
  adoption-manifest byte-tamper, SCEN worklist row deletion - all
  abort before the census json is written) + clean control re-PASS.

## Non-claims / status guard

- NO verdict consumed. Class-status flips and ladder membership are
  census bookkeeping, not class closures and not root verdicts. Even
  with the ladder STAY measured, the serving class 34269 exit/stay is
  a scheduling/census statement, NOT a class closure claim and NOT a
  root verdict.
- The standard 11x11 empty board, the 19 central-reply roots, the
  two-stone root {60,27} and its remaining third moves 100/108 stay
  UNKNOWN. Nodes are bookkeeping, never verdicts.
- This lane runs without access to the user's computer (scheduled
  task); publication is via the GitHub API only.
