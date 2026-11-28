# n11 k01 355050 L50M adoption reaudit flip-census 2026-11-28

Kit of the k01 355050 L50M adoption reaudit flip-census/refresh
declared single-owner publish-then-execute (declaration commit
`17252ed3`,
`research/log/2026-11-28-n11-k01-355050-l50m-adoption-reaudit-declaration.md`)
measuring the WIN-side flip-census of the k01 355050 L50M canonical
adoption (declaration `45225e06`, kit `5d31ea52`; new head of record
`3b83d82a...` 6,910 rows WIN 228 / LOSS 6,682) against BASE
`56586289...` (6,909 rows WIN 227 / LOSS 6,682).

## Result (all MEASURED, fail-closed)

- Adopted row: k01 `1152921504624738304:68719476736` (s5 index
  355050, serving class 34269, WIN(1) nodes 18,182,847).  Owner
  class union from the frozen graph: [10153, 10691, 34269].
- **Measured status flips: exactly TWO owner classes, 10153 and
  10691, flip unknown -> excluded_now** (the declaration's naive
  graph-derived TWO-flip prediction HOLDS EXACTLY; the measured
  flip list is a STRICT SUBSET of the owner union).  The serving
  class 34269 is ALREADY excluded_now at BASE - the standing
  shared-owner PRE-EXCLUSION caveat MATERIALIZES for the serving
  class.
- Census: unknown 34,346 -> 34,344 / excluded_now 174 -> 176 /
  free_now 39 (Board-verified both sides) / excluded 390.
- Serving class 34269 STAYS in the closure ladder: 797 -> 797 rows,
  entered [], left [], unknown_now 7 -> 6, rank 1 -> 1 kept, ZERO
  rank-churn cells; NO class exit.  10153 and 10691 sit OUTSIDE the
  ladder on both sides.
- update8: resolved 295 -> 296 (the adopted s5 index 355050 sits
  INSIDE the frozen baseline requirement), remaining_now 31,321
  unchanged, groups_free_now 131 unchanged, win-hit group set
  IDENTICAL 40 -> 40 (10153 and 10691 are NOT update8 plan group
  classes; the serving class 34269's plan groups are ALREADY
  win-hit at BASE).
- Scheduling quantities: joint greedy 43,180 -> 43,179; probing
  worklist 64,247 -> 64,246 (the adopted key's own membership row
  leaves; regen content sha differs from the BASE pin; worklist
  UNPUBLISHED per size policy, pinned in the census json:
  base 73b5fb09/3,713,754 B, scen 51ef6c6c/3,713,690 B); per-root
  coverage MEASURES two individual greedy re-routes (root 24 drops
  2,771 -> 2,770, root 12 drops 2,927 -> 2,926; free_now/uncovered
  identical on all 20 roots).

## Method (fail-closed, template = twenty-third k02 reaudit kit `9504469c`)

- Refresh `reaudit/scripts/refresh-adoption-k01-355050.py`:
  3-region byte-clone of the published twenty-third k02 refresh
  (docstring, CACHE path, expected cache sha `3b83d82a...`); **3
  sequential runs byte-identical** (summary `f8c1dbe4`, closure
  `d2a838dd`, per-root `c23ec9eb`, worklist `51ef6c6c`).
- BASE-side pin reproduction (standing anchor, executed BEFORE the
  declaration): 1 run of the published twenty-third k02 refresh
  (unchanged bytes, CACHE `56586289...`) reproduced the published
  twenty-third reaudit outputs byte-for-byte on this host (summary
  `4911a25f`, closure `a50ee4a1`, per-root `993bac6b`, worklist
  regen `73b5fb09`).
- Measurer `scripts/measurer-adoption-k01-355050.py`: full pin
  battery (graph, update8, merger `90711961`, adoption manifest
  `16927ddc`, increment `a5f89d6b`, BASE/SCEN cache shas, BASE-side
  reaudit outputs, worklist regen pins) + independent census
  recount + churn/greedy/update8/worklist measurement + internal
  tamper battery; **3 runs byte-identical** (census json
  `b63e86d2`).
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
{100,108}: UNKNOWN. Every closure class (34269, 10153, 10691
included): UNKNOWN. Nodes are bookkeeping, never verdicts.
