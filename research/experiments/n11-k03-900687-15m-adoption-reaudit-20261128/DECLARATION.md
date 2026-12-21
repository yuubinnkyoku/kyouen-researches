# Declaration: n11 k03 900687 15M adoption reaudit flip-census (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane. Published BEFORE
the SCEN refresh fresh runs of this Part. Any parallel lane must not
measure this adoption's flip-census until this Part's completion log
appears.

## Scope

WIN-side flip-census review of the k03 900687 15M canonical adoption
(declaration `d3c04cdf`, kit `b96cf050` + amendment `0fe1369f`;
new head of record `251b04c8...` 6,911 rows WIN 229 / LOSS 6,682):
BASE = the k01 355050 L50M head of record `3b83d82a...` (6,910 rows
WIN 228 / LOSS 6,682; BASE-side census unknown 34,344 / excluded_now
176 / free_now 39 / excluded 390, from the published k01 355050
adoption reaudit refresh outputs), SCEN = the k03 900687 15M head of
record `251b04c8...`.
Declaration HEAD pin:
`95275d55eace71b3c251b6954df772d425e02cd1` (current main HEAD at
declaration time, re-fetched immediately before publication).

## Pre-registered prediction (with caveat)

- Adopted row: k03 `1152921504624672768:68720525312` (serving class
  34269, s5_index 900687, legal 80, WIN(1) nodes 2,593,751 @15M;
  increment `d3ec5a0c...`). Owner class union derived from the frozen
  graph via `900687 in s4_cost[ci]`: **[30341, 34269]** (2 owner
  classes; matches the adoption kit's owner-union precheck,
  graph-recomputed and batch-summary-inherited with exact agreement).
- Pre-declaration precheck (published BASE bytes + frozen graph
  54f9c364 + update8 b658290a only, this host, replicating the
  refresh's own status logic, executed BEFORE any SCEN run): at BASE,
  owner class 30341 is `unknown`; the serving class 34269 (ladder rank
  1, unknown_now 6 after the k01 355050 adoption) is ALREADY
  `excluded_now` - the standing shared-owner PRE-EXCLUSION caveat
  MATERIALIZES for the serving class. BASE census recount on this
  host: unknown 34,344 / excluded_now 176 / free_now 39 / excluded
  390, identical to the published k01 355050 adoption reaudit SCEN
  census.
- Predicted (naive, graph-derived, registered before any SCEN run):
  exactly ONE owner class, **[30341]**, flips unknown -> excluded_now
  (the measured flip list is a STRICT SUBSET of the owner union; the
  class20421 k05 / k01 355050 precedents). Naive census unknown
  34,344 -> 34,343 / excluded_now 176 -> 177 / free_now 39 / excluded
  390.
- Disclosed ordering: after this naive prediction was registered, one
  pre-declaration scratch SCEN run (3-region byte-clone of the
  published k01 355050 refresh: docstring, CACHE path to the k03
  900687 adoption kit head cache, expected cache sha `251b04c8...`)
  was executed on this host and CONFIRMED the prediction exactly:
  census 34,343 / 177 / 39 / 390, flip list [30341], closure diff
  rank-1 row only (serving class 34269 unknown_now 6 -> 5), ladder
  rows 797 -> 797 (entered [], left [], rank 1 -> 1, ZERO rank-churn
  cells, NO ladder EXIT), per-root re-routes root 24 2,770 -> 2,769
  and root 12 2,926 -> 2,925, update8 resolved 296 -> 297 (the adopted
  s5 index 900687 sits INSIDE the frozen update8 baseline
  requirement), win-hit groups 40 -> 40, joint greedy 43,179 ->
  43,178, worklist 64,246 -> 64,245. Post-declaration fresh runs must
  be byte-identical to this scratch run's outputs (summary
  `ee213f44...`, closure `5514de23...`, per-root `8d3ea34c...`,
  worklist `1a56c242...` / 3,713,626 B).
- The serving class 34269 STAYS in the closure ladder (unknown_now
  6 -> 5 != 0). The owner class 30341 stays outside the ladder.
- **Caveat (standing)**: an owner class may hold further unknown
  children and merely decrement, or shared-owner pre-exclusion may
  suppress a flip (it does here, for the serving class 34269); greedy
  re-routes may churn per-root and joint quantities; the measured
  census replaces this prediction. The ladder STAY is a MEASURED
  quantity of this Part, not an assumption.

## Method (fail-closed, template = k01 355050 reaudit kit)

- Refresh: 3-region byte-clone of the published k01 355050
  adoption-reaudit refresh (docstring, CACHE path to the k03 900687
  adoption kit head cache, expected cache sha `251b04c8...`); 3
  sequential fresh runs must be byte-identical; outputs to the kit
  reaudit/output.
- BASE-side pin reproduction (disclosed standing anchor, reads BASE
  bytes only, executed BEFORE this declaration): 1 run of the
  published k01 355050 refresh (unchanged bytes, CACHE `3b83d82a...`)
  reproduced the published k01 reaudit outputs byte-for-byte on this
  host (summary `f8c1dbe4...`, closure `d2a838dd...`, per-root
  `c23ec9eb...`, worklist regen `51ef6c6c...` / 3,713,690 B).
- Measurer: structural adaptation of the published k01 355050
  measurer with expected values pinned from the first measured run
  (two transcription slips in pinned BASE sha constants and the
  serving-class mask were caught by the measurer's own fail-closed
  asserts and fixed before any census json was accepted); 3 runs
  byte-identical (census json `output/census-deltas-k03-900687-adoption.json`).
  External tamper battery 4/4 fail-closed (SCEN-cache verdict flip,
  BASE closure byte-tamper, adoption-manifest byte-tamper, SCEN
  worklist row deletion - all abort before the census json is
  written) + clean control re-PASS.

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
