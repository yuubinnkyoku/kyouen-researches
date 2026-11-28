# Declaration: n11 twenty-first ladder-top k02 adoption reaudit flip-census/refresh (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane. Published BEFORE
the SCEN refresh runs of this Part. Any parallel lane must not measure
this adoption's flip-census until this Part's completion log appears.

## Scope

WIN-side flip-census review of the twenty-first ladder-top k02
canonical adoption (declaration `827fc07d`, completion `e3eba074`;
new head of record `b6defe10...` 6,907 rows WIN 225 / LOSS 6,682):
BASE = the twentieth ladder-top k01 head of record `1f1430f3...`
(6,906 rows WIN 224 / LOSS 6,682; BASE-side census unknown 34,350 /
excluded_now 170 / free_now 39 / excluded 390, from the published
twentieth k01 reaudit refresh outputs `7e69da46`), SCEN = the
twenty-first ladder-top k02 head of record `b6defe10...`.
Declaration HEAD pin:
`e3eba074f3260586adb2609024ddef6c3ba40330` (twenty-first k02
adoption completion log; this lane).

## Pre-registered prediction (with caveat)

- Adopted row: k02 `1153484454578094080:68719476736` (serving class
  34269, s5_index 178184, legal 85, WIN(1) nodes 8,036,766; increment
  `a9bef92d...`). Owner class union derived from the frozen graph via
  `idx in s4_cost[ci]` (s5_index 178184): **[4715, 34269]** (2 owner
  classes; matches the adoption kit's owner-union precheck).
- Pre-declaration precheck (published BASE bytes only, this host,
  replicating the refresh's own status logic): at BASE, owner class
  4715 is `unknown` (unknown_now 104, cost 104) and the serving class
  34269 is ALREADY `excluded_now` (unknown_now 10, ladder rank 1) -
  the standing shared-owner PRE-EXCLUSION caveat MATERIALIZES in this
  Part (the serving class was win-hit by its own twentieth k01 child
  in the previous reaudit).
- Predicted: exactly ONE owner class, **[4715]**, flips unknown ->
  excluded_now (the measured flip list is a STRICT SUBSET of the
  owner union; the class20421 k05 precedent). Naive census unknown
  34,350 -> 34,349 / excluded_now 170 -> 171 / free_now 39 /
  excluded 390.
- The serving class 34269 STAYS in the closure ladder (unknown_now
  10 -> 9 != 0; ladder rows predicted 797 -> 797, entered [], left
  []; rank churn measured - its unknown_now decrement may re-sort
  the cheapest-option ranking; NO ladder EXIT). Owner class 4715 is
  predicted to STAY outside the ladder (104 remaining unknowns keep
  it out of the cheapest-option ranking; re-routes measured).
- Probing worklist naive 64,250 -> 64,249 (the adopted key's own
  membership row leaves; serving-class re-ranking may churn the
  composition further; measured, NOT a coverage claim). Joint greedy
  43,183 measured both sides; per-root greedy re-routes measured.
- The adopted s5 index 178184 sits INSIDE the frozen update8 baseline
  requirement (predicted resolved 292 -> 293, remaining_now predicted
  unchanged 31,321 because neither owner's plan-group membership
  changes it - 4715 is NOT an update8 plan group class and 34269's 5
  plan groups are ALREADY win-hit at BASE; groups_free_now 131).
  Win-hit group set predicted unchanged 40 -> 40 (measured).
- **Caveat (standing)**: an owner class may hold further unknown
  children and merely decrement, or shared-owner pre-exclusion may
  suppress a flip (it does here, for 34269); greedy re-routes may
  churn per-root and joint quantities; the measured census replaces
  this prediction. The ladder STAY is expected but is a MEASURED
  quantity of this Part, not an assumption.

## Method (fail-closed, template = twentieth k01 reaudit kit `d2d3c398`)

- Refresh: 3-region byte-clone of the published twentieth k01
  reaudit refresh (docstring, CACHE path to the twenty-first k02
  adoption kit head cache, expected cache sha `b6defe10...`); 3
  sequential runs must be byte-identical; outputs to the kit
  reaudit/output.
- BASE-side pin reproduction (disclosed standing anchor, reads BASE
  bytes only, executed BEFORE this declaration): 1 run of the
  published twentieth k01 refresh (unchanged bytes, CACHE
  `1f1430f3...`) reproduced the published twentieth reaudit outputs
  byte-for-byte on this host (summary `7e69da46`, closure `1a96311e`,
  per-root `f83a73c5`, BASE worklist regen pin `55778a3f...` /
  3,713,956 B, unpublished per size policy).
- Measurer: structural adaptation of the twentieth k01 measurer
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
