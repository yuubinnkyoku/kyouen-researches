# n11 k04 941211 15M adoption reaudit flip-census 2026-11-28

Kit of the k04 941211 15M adoption reaudit flip-census declared
single-owner publish-then-execute (declaration commit `f6703e47`,
`research/log/2026-11-28-n11-k04-941211-15m-adoption-reaudit-declaration.md`)
measuring the WIN-side flip-census of the k04 941211 15M canonical
adoption (declaration `52734d0e`, kit `7112f647`; new head of record
`d1d68c24...` 6,912 rows WIN 230 / LOSS 6,682) against BASE
`251b04c8...` (6,911 rows WIN 229 / LOSS 6,682, the k03 900687 15M
head of record).

## Result (all MEASURED, fail-closed)

- Adopted row: k04 `1152921504624689152:68719476736` (s5 index
  941211, serving class 34269, WIN(1) nodes 14,853,857).  Owner
  class union inherited from the published twenty-third remainder
  k04 reescalation batch-summary: [32720, 32748, 32861, 34269];
  the BASE-side statuses of the non-serving owners are MEASURED
  HERE at BASE (the adoption manifest did not recompute them).
- **Measured status flips: exactly the THREE non-serving owner
  classes, [32720, 32748, 32861], flip unknown -> excluded_now**
  (the declaration's naive graph-derived THREE-flip prediction HOLDS
  EXACTLY with ZERO deviation; the first THREE-flip adoption in this
  chain; the measured flip list is a STRICT SUBSET of the owner
  union).  The serving class 34269 is ALREADY excluded_now at BASE
  - the standing shared-owner PRE-EXCLUSION caveat MATERIALIZES for
  the serving class.
- Census: unknown 34,343 -> 34,340 / excluded_now 177 -> 180 /
  free_now 39 (Board-verified both sides) / excluded 390.
- Serving class 34269 STAYS in the closure ladder: 797 -> 797 rows,
  entered [], left [], unknown_now 5 -> 4, rank 1 -> 1 kept, ZERO
  rank-churn cells; NO class exit.  32720, 32748 and 32861 sit
  OUTSIDE the ladder on both sides.
- update8: resolved 297 -> 298 (the adopted s5 index 941211 sits
  INSIDE the frozen baseline requirement), remaining_now 31,321
  unchanged, groups_free_now 131 unchanged, win-hit group set
  IDENTICAL 40 -> 40 (none of 32720/32748/32861 is an update8 plan
  group class; the serving class 34269's plan groups are ALREADY
  win-hit at BASE).
- Scheduling quantities: joint greedy 43,178 -> 43,177; probing
  worklist 64,245 -> 64,244 (the adopted key's own membership row
  leaves; regen content sha differs from the BASE pin; worklist
  UNPUBLISHED per size policy, pinned in the census json:
  base 1a56c242/3,713,626 B, scen 866057fa/3,713,562 B); per-root
  coverage MEASURES two individual greedy re-routes (root 24 drops
  2,769 -> 2,768, root 12 drops 2,925 -> 2,924; free_now/uncovered
  identical on all 20 roots).

## Method (fail-closed, template = k03 900687 reaudit kit)

- Refresh `reaudit/scripts/refresh-adoption-k04-941211.py`:
  3-region byte-clone of the published k03 900687 refresh
  (docstring, CACHE path, expected cache sha `d1d68c24...`); **3
  post-declaration sequential fresh runs byte-identical** (summary
  `1d5ccb8b`, closure `89b6317d`, per-root `036cca1f`, worklist
  `866057fa`), each also byte-identical to the disclosed
  pre-declaration scratch run.
- BASE-side pin reproduction (standing anchor, executed BEFORE the
  declaration): 1 run of the published k03 900687 refresh
  (unchanged bytes, CACHE `251b04c8...`) reproduced the published
  k03 reaudit outputs byte-for-byte on this host (summary
  `ee213f44`, closure `5514de23`, per-root `8d3ea34c`, worklist
  regen `1a56c242`/3,713,626 B).
- Measurer `scripts/measurer-adoption-k04-941211.py`: structural
  adaptation of the published k03 900687 measurer, full pin
  battery (graph, update8, merger `90711961`, adoption manifest
  `da9dbccd`, increment `5bcffe98`, BASE/SCEN cache shas, BASE-side
  k03 reaudit outputs, worklist regen pins) + independent census
  recount + churn/greedy/update8/worklist measurement + internal
  tamper battery; **3 runs byte-identical** (census json
  `af1e8b36`).  No transcription slip survived: every pinned sha was
  machine-fetched (the resume note's BASE worklist pin `51ef6c6c`
  was a stale carry-over from the k03 reaudit's own BASE and was
  corrected to the k03 census json's machine-read scen pin
  `1a56c242` BEFORE any census json was accepted).
- External tamper battery **4/4 fail-closed** (SCEN-cache verdict
  flip, BASE closure byte-tamper, adoption-manifest byte-tamper,
  SCEN worklist row deletion - all abort at their sha/size pins
  before the census json is written) + clean control re-PASS
  byte-identical (`output/tamper-battery-stdout.log`).

## Claim status

NO verdict consumed. Class-status flips and ladder membership are
census bookkeeping, not class closures and not root verdicts. The
standard 11x11 empty board: UNKNOWN. All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair
{100,108}: UNKNOWN. Every closure class (34269, 32720, 32748,
32861 included): UNKNOWN. Nodes are bookkeeping, never verdicts.
