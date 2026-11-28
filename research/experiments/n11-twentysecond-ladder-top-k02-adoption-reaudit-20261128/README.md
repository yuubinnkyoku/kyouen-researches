# n11 twenty-second ladder-top k02 adoption reaudit flip-census 2026-11-28

Kit of the twenty-second ladder-top k02 adoption reaudit
flip-census/refresh declared single-owner publish-then-execute
(declaration commit `21f287b9`,
`research/log/2026-11-28-n11-twentysecond-ladder-top-k02-adoption-reaudit-declaration.md`)
measuring the WIN-side flip-census of the twenty-second k02 canonical
adoption (declaration `f263af6a`, completion `a803025a`; new head of
record `de640809...` 6,908 rows WIN 226 / LOSS 6,682) against BASE
`b6defe10...` (6,907 rows WIN 225 / LOSS 6,682).

## Result (all MEASURED, fail-closed)

- Adopted row: k02 `1152921504624705536:68719476736` (s5 index
  809575, serving class 34269, WIN(1) nodes 9,765,071).  Owner
  class union from the frozen graph: [25815, 25867, 26064, 34269].
- **Measured status flips: exactly TWO owner classes, 25815 and
  26064, flip unknown -> excluded_now** (the declaration's naive
  graph-derived TWO-flip prediction HOLDS EXACTLY; the measured
  flip list is a STRICT SUBSET of the owner union).  The serving
  class 34269 AND the owner class 25867 are ALREADY excluded_now
  at BASE - the standing shared-owner PRE-EXCLUSION caveat
  MATERIALIZES for both.
- Census: unknown 34,349 -> 34,347 / excluded_now 171 -> 173 /
  free_now 39 (Board-verified both sides) / excluded 390.
- Serving class 34269 STAYS in the closure ladder: 797 -> 797 rows,
  entered [], left [], unknown_now 9 -> 8, rank 1 -> 1 kept, ZERO
  rank-churn cells; NO class exit.  25815 and 26064 sit OUTSIDE the
  ladder on both sides.
- update8: resolved 293 -> 294 (the adopted s5 index 809575 sits
  INSIDE the frozen baseline requirement), remaining_now 31,321
  unchanged, groups_free_now 131 unchanged, win-hit group set
  IDENTICAL 40 -> 40 (25815/26064 are NOT update8 plan group
  classes; the serving class 34269's 5 plan groups are ALREADY
  win-hit at BASE).
- Scheduling quantities: joint greedy 43,182 -> 43,181; probing
  worklist 64,249 -> 64,248 (the adopted key's own membership row
  leaves; regen content sha differs from the BASE pin; worklist
  UNPUBLISHED per size policy, pinned in the census json:
  base dfc6fec4/3,713,882 B, scen 29a81538/3,713,818 B); per-root
  coverage MEASURES two individual greedy re-routes (root 24 drops
  2,773 -> 2,772, root 12 drops 2,929 -> 2,928; free_now/uncovered
  identical on all 20 roots).

## Method (fail-closed, template = twenty-first k02 reaudit kit `9a62770d`)

- Refresh `reaudit/scripts/refresh-adoption-twentysecond-k02.py`:
  3-region byte-clone of the published twenty-first k02 refresh
  (docstring, CACHE path, expected cache sha `de640809...`); **3
  sequential runs byte-identical** (summary `32dc2595`, closure
  `b5a0675b`, per-root `196d3b65`, worklist `29a81538`).
- BASE-side pin reproduction (standing anchor, executed BEFORE the
  declaration): 1 run of the published twenty-first k02 refresh
  (unchanged bytes, CACHE `b6defe10...`) reproduced the published
  twenty-first reaudit outputs byte-for-byte on this host (summary
  `98ed6ef3`, closure `6f185058`, per-root `faf8e1f2`, worklist
  regen `dfc6fec4`).
- Measurer `scripts/measurer-adoption-twentysecond-k02.py`:
  full pin battery (graph, update8, merger `90711961`, adoption
  manifest `960a0c06`, increment `25a7f908`, BASE/SCEN cache
  shas, BASE-side reaudit outputs, worklist regen pins) +
  independent census recount + churn/greedy/update8/worklist
  measurement + internal tamper battery; **3 runs byte-identical**
  (census json `97d5cbd5`).
- External tamper battery **4/4 fail-closed** (SCEN-cache verdict
  flip, BASE closure byte-tamper, adoption-manifest byte-tamper,
  SCEN worklist row deletion - all abort at their sha/size pins
  before the census json is written) + clean control re-PASS
  byte-identical.  Battery-process disclosure in
  `output/tamper-battery-stdout.log`: the first battery attempt's
  RUN variable did not re-parse `&&` as an operator, so the probes
  never ran the measurer; the battery was re-run with a shell
  function and all probes executed fail-closed.

## Claim status

NO verdict consumed. Class-status flips and ladder membership are
census bookkeeping, not class closures and not root verdicts. The
standard 11x11 empty board: UNKNOWN. All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair
{100,108}: UNKNOWN. Every closure class (34269 included): UNKNOWN.
Nodes are bookkeeping, never verdicts.
