# n11 twenty-third ladder-top k02 adoption reaudit flip-census 2026-11-28

Kit of the twenty-third ladder-top k02 adoption reaudit
flip-census/refresh declared single-owner publish-then-execute
(declaration commit `45bffb1f`,
`research/log/2026-11-28-n11-twentythird-ladder-top-k02-adoption-reaudit-declaration.md`)
measuring the WIN-side flip-census of the twenty-third k02 canonical
adoption (declaration `9e5ca1dd`, kit `4201aaf3`; new head of
record `56586289...` 6,909 rows WIN 227 / LOSS 6,682) against BASE
`de640809...` (6,908 rows WIN 226 / LOSS 6,682).

## Result (all MEASURED, fail-closed)

- Adopted row: k02 `1152921573344149504:68719476736` (s5 index
  900276, serving class 34269, WIN(1) nodes 3,036,572).  Owner
  class union from the frozen graph: [30322, 34269].
- **Measured status flips: exactly ONE owner class, 30322, flips
  unknown -> excluded_now** (the declaration's naive graph-derived
  ONE-flip prediction HOLDS EXACTLY; the measured flip list is a
  STRICT SUBSET of the owner union).  The serving class 34269 is
  ALREADY excluded_now at BASE - the standing shared-owner
  PRE-EXCLUSION caveat MATERIALIZES for the serving class.
- Census: unknown 34,347 -> 34,346 / excluded_now 173 -> 174 /
  free_now 39 (Board-verified both sides) / excluded 390.
- Serving class 34269 STAYS in the closure ladder: 797 -> 797 rows,
  entered [], left [], unknown_now 8 -> 7, rank 1 -> 1 kept, ZERO
  rank-churn cells; NO class exit.  30322 sits OUTSIDE the ladder
  on both sides.
- update8: resolved 294 -> 295 (the adopted s5 index 900276 sits
  INSIDE the frozen baseline requirement), remaining_now 31,321
  unchanged, groups_free_now 131 unchanged, win-hit group set
  IDENTICAL 40 -> 40 (30322 is NOT an update8 plan group class;
  the serving class 34269's 5 plan groups are ALREADY win-hit at
  BASE).
- Scheduling quantities: joint greedy 43,181 -> 43,180; probing
  worklist 64,248 -> 64,247 (the adopted key's own membership row
  leaves; regen content sha differs from the BASE pin; worklist
  UNPUBLISHED per size policy, pinned in the census json:
  base 29a81538/3,713,818 B, scen 73b5fb09/3,713,754 B); per-root
  coverage MEASURES two individual greedy re-routes (root 24 drops
  2,772 -> 2,771, root 12 drops 2,928 -> 2,927; free_now/uncovered
  identical on all 20 roots).

## Method (fail-closed, template = twenty-second k02 reaudit kit `d1c2f02d`)

- Refresh `reaudit/scripts/refresh-adoption-twentythird-k02.py`:
  3-region byte-clone of the published twenty-second k02 refresh
  (docstring, CACHE path, expected cache sha `56586289...`); **3
  sequential runs byte-identical** (summary `4911a25f`, closure
  `a50ee4a1`, per-root `993bac6b`, worklist `73b5fb09`).
- BASE-side pin reproduction (standing anchor, executed BEFORE the
  declaration): 1 run of the published twenty-second k02 refresh
  (unchanged bytes, CACHE `de640809...`) reproduced the published
  twenty-second reaudit outputs byte-for-byte on this host (summary
  `32dc2595`, closure `b5a0675b`, per-root `196d3b65`, worklist
  regen `29a81538`).
- Measurer `scripts/measurer-adoption-twentythird-k02.py`:
  full pin battery (graph, update8, merger `90711961`, adoption
  manifest `5fb5dfa3`, increment `bc525128`, BASE/SCEN cache
  shas, BASE-side reaudit outputs, worklist regen pins) +
  independent census recount + churn/greedy/update8/worklist
  measurement + internal tamper battery; **3 runs byte-identical**
  (census json `0c32e33b`).
- External tamper battery **4/4 fail-closed** (SCEN-cache verdict
  flip, BASE closure byte-tamper, adoption-manifest byte-tamper,
  SCEN worklist row deletion - all abort at their sha/size pins
  before the census json is written; each restore byte-verified)
  + clean control re-PASS byte-identical
  (`output/tamper-battery-stdout.log`).

## Claim status

NO verdict consumed. Class-status flips and ladder membership are
census bookkeeping, not class closures and not root verdicts. The
standard 11x11 empty board: UNKNOWN. All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair
{100,108}: UNKNOWN. Every closure class (34269 included): UNKNOWN.
Nodes are bookkeeping, never verdicts.
