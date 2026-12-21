# Completion log: n11 k09 415097 15M canonical LOSS-row adoption (2026-11-29)

COMPLETED per the k08 adoption precedent (kit 33d7f16d).  Declaration
`f7faf04d` (HEAD pin a522abe5), kit `97390d06`.

## Result

- New head of record `f532e6ed...`
  merged-exact-s5-chain-plus-k09-415097-15m-20261129.cache: 6,917 rows
  WIN 234 / LOSS 6,683 (BASE 420644be 6,916/234/6,682 + exactly 1
  LOSS row `s5verdict,1152921504606864417,0,5,2,2373383`) - the
  FIRST worklist-head LOSS-row adoption of the k01-k09 chain
  (WIN-stop did NOT fire; WIN-specific mechanism).
- Byte-identical to the published premeasure SCEN scratch cache
  (commit a522abe5), enforced by the NEW G6 expected-merged-sha
  maker gate: the pinned merger's output and the premeasure's
  manual SCEN insertion agree byte-for-byte, closing the loop
  between the two independently produced artifacts.
- All pre-registered shas matched the fresh post-declaration
  execution with ZERO deviation: increment `5f34be86`,
  adoption-manifest `40d0ac5a`, merge-audit x3 `747ac9d3`,
  new head `f532e6ed`, G1 live gate `87,15000000,2,2373383`.
- Kit fetch-back 12/12 byte-identical from main.
- Battery `battery_k09.py` (post-declaration): 9 cases ALL
  fail-closed + clean control re-PASS with kitout byte-identical
  (scripts/tamper-battery-stdout.log).  Maker executed fresh
  post-declaration: MAKER-PASS (plus x2 pre-declaration scratch
  runs and battery clean-control runs, kitout byte-identical
  across all runs).

## Census-side expectations now standing (inherited from premeasure
a522abe5, to be CONFIRMED by the follow-up flip-census reaudit
Part, NOT claimed here)

ZERO class-status flips; serving class 12264 rank-1 unknown_now
33 -> 32 via its OWN row; worklist 64,238 -> 64,237 (new head s5
415098, key 1152921504606880801:0, legal 85); update8 resolved
302 -> 303 inside baseline; joint greedy 43,175 -> 43,174;
exactly 1 per-root reroute.  Graph-level owner union of s5
415097: [12264, 12271, 12272, 32179]; only 12264 is inside the
current 796-row closure ladder.  LOSS rows do NOT drive
owner-class exclusion in the update8/refresh machinery.

## Next

1. k09 LOSS-row adoption flip-census reaudit at the new head
   f532e6ed (template: k08 reaudit kit 5762112e; naive prediction
   per premeasure: ZERO flips, ladder 796 stay, class 12264
   unknown_now 33 -> 32, update8 resolved 302 -> 303).
2. Next probe k10 = s5 415098 (key 1152921504606880801:0, legal
   85), the new worklist head, 15M reescalation.

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task);
publication is via the GitHub API only.
