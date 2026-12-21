# Declaration: n11 k04 941211 15M adoption reaudit flip-census (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane. Published BEFORE
the SCEN refresh fresh runs of this Part. Any parallel lane must not
measure this adoption's flip-census until this Part's completion log
appears.

## Scope

WIN-side flip-census review of the k04 941211 15M canonical adoption
(declaration `52734d0e`, kit `7112f647`;
new head of record `d1d68c24...` 6,912 rows WIN 230 / LOSS 6,682):
BASE = the k03 900687 15M head of record `251b04c8...` (6,911 rows
WIN 229 / LOSS 6,682; BASE-side census unknown 34,343 / excluded_now
177 / free_now 39 / excluded 390, from the published k03 900687
adoption reaudit refresh outputs), SCEN = the k04 941211 15M head of
record `d1d68c24...`.
Declaration HEAD pin:
`974cd780ccbc8a3885ffd01399982097934c510f` (current main HEAD at
declaration time, re-fetched immediately before publication).

## Pre-registered prediction (with caveat)

- Adopted row: k04 `1152921504624689152:68719476736` (serving class
  34269, s5_index 941211, legal 83, WIN(1) nodes 14,853,857 @15M;
  increment `5bcffe98...`). Owner class union INHERITED from the
  published twenty-third remainder k04 reescalation batch-summary
  (graph-invariant from the frozen graph 54f9c364, NOT recomputed at
  the adoption): **[32720, 32748, 32861, 34269]** (4 owner classes).
- Pre-declaration precheck (published BASE bytes + frozen graph
  54f9c364 + update8 b658290a only, this host, replicating the
  refresh's own status logic, executed BEFORE any SCEN run): at BASE,
  the non-serving owner classes 32720, 32748 and 32861 are ALL
  `unknown`; the serving class 34269 (ladder rank 1, unknown_now 5
  after the k03 900687 adoption) is ALREADY `excluded_now` - the
  standing shared-owner PRE-EXCLUSION caveat MATERIALIZES for the
  serving class. BASE census recount on this host: unknown 34,343 /
  excluded_now 177 / free_now 39 / excluded 390, identical to the
  published k03 900687 adoption reaudit SCEN census.
- Predicted (naive, graph-derived, registered before any SCEN run):
  exactly the THREE non-serving owner classes,
  **[32720, 32748, 32861]**, flip unknown -> excluded_now (the
  measured flip list is a STRICT SUBSET of the owner union; the
  class20421 k05 / k01 355050 precedents; the FIRST THREE-flip
  adoption in this chain). Naive census unknown 34,343 -> 34,340 /
  excluded_now 177 -> 180 / free_now 39 / excluded 390.
- Disclosed ordering: after this naive prediction was registered, one
  pre-declaration scratch SCEN run (3-region byte-clone of the
  published k03 900687 refresh: docstring, CACHE path to the k04
  941211 adoption kit head cache, expected cache sha `d1d68c24...`)
  was executed on this host and CONFIRMED the prediction exactly:
  census 34,340 / 180 / 39 / 390, flip list [32720, 32748, 32861],
  closure diff rank-1 row only (serving class 34269 unknown_now
  5 -> 4), ladder rows 797 -> 797 (entered [], left [], rank 1 -> 1,
  ZERO rank-churn cells, NO ladder EXIT), per-root re-routes root 24
  2,769 -> 2,768 and root 12 2,925 -> 2,924, update8 resolved
  297 -> 298 (the adopted s5 index 941211 sits INSIDE the frozen
  update8 baseline requirement), win-hit groups 40 -> 40, joint
  greedy 43,178 -> 43,177, worklist 64,245 -> 64,244. Post-declaration
  fresh runs must be byte-identical to this scratch run's outputs
  (summary `1d5ccb8b...`, closure `89b6317d...`, per-root
  `036cca1f...`, worklist `866057fa...` / 3,713,562 B).
- The serving class 34269 STAYS in the closure ladder (unknown_now
  5 -> 4 != 0). The owner classes 32720, 32748 and 32861 stay
  outside the ladder.
- **Caveat (standing)**: an owner class may hold further unknown
  children and merely decrement, or shared-owner pre-exclusion may
  suppress a flip (it does here, for the serving class 34269); greedy
  re-routes may churn per-root and joint quantities; the measured
  census replaces this prediction. The ladder STAY is a MEASURED
  quantity of this Part, not an assumption.

## Method (fail-closed, template = k03 900687 reaudit kit)

- Refresh: 3-region byte-clone of the published k03 900687
  adoption-reaudit refresh (docstring, CACHE path to the k04 941211
  adoption kit head cache, expected cache sha `d1d68c24...`); 3
  sequential fresh runs must be byte-identical; outputs to the kit
  reaudit/output.
- BASE-side pin reproduction (disclosed standing anchor, reads BASE
  bytes only, executed BEFORE this declaration): 1 run of the
  published k03 900687 refresh (unchanged bytes, CACHE `251b04c8...`)
  reproduced the published k03 reaudit outputs byte-for-byte on this
  host (summary `ee213f44...`, closure `5514de23...`, per-root
  `8d3ea34c...`, worklist regen `1a56c242...` / 3,713,626 B).
- Measurer: structural adaptation of the published k03 900687
  measurer; BASE-side non-serving owner statuses 32720/32748/32861
  are MEASURED here at BASE (the adoption manifest inherited the
  owner union without recomputation); 3 runs byte-identical (census
  json `output/census-deltas-k04-941211-adoption.json`).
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
