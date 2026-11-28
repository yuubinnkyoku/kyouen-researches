# 2026-11-28 n11 twenty-second ladder-top k02 adoption reaudit completion

Completion log for the single-owner publish-then-execute Part
declared at `21f287b9`
(`research/log/2026-11-28-n11-twentysecond-ladder-top-k02-adoption-reaudit-declaration.md`).

## Chain

- declaration `21f287b9`
- reaudit kit `d1c2f02d`
  (`research/experiments/n11-twentysecond-ladder-top-k02-adoption-reaudit-20261128/`):
  fetch-back 10/10 byte-exact (probe-worklist.csv UNPUBLISHED per
  size policy, pinned in the census json: base dfc6fec4/3,713,882 B,
  scen 29a81538/3,713,818 B).
- this completion log.

## Measured result (all fail-closed, x3 byte-identical)

- Adopted row: k02 `1152921504624705536:68719476736` (s5 index
  809575, serving class 34269, WIN(1) nodes 9,765,071); owner
  class union [25815, 25867, 26064, 34269].
- **Measured status flips: exactly TWO owner classes, 25815 and
  26064, flip unknown -> excluded_now** - the declaration's naive
  graph-derived TWO-flip prediction HOLDS EXACTLY.  The serving
  class 34269 AND the owner class 25867 are ALREADY excluded_now
  at BASE (shared-owner PRE-EXCLUSION materializes for both; the
  measured flip list is a STRICT SUBSET of the owner union).
  Census: unknown 34,349 -> 34,347 / excluded_now 171 -> 173 /
  free_now 39 (Board-verified both sides) / excluded 390.
- Serving class 34269 STAYS in the closure ladder (797 -> 797 rows,
  entered [], left [], unknown_now 9 -> 8, rank 1 -> 1 kept, ZERO
  rank-churn cells; NO class exit).  25815 and 26064 sit OUTSIDE
  the ladder on both sides.
- update8: resolved 293 -> 294 (the adopted s5 index 809575 sits
  INSIDE the frozen baseline requirement), remaining_now 31,321
  unchanged, groups_free_now 131 unchanged, win-hit group set
  IDENTICAL 40 -> 40 (25815/26064 are NOT update8 plan group
  classes; 34269's 5 plan groups are ALREADY win-hit at BASE).
- Scheduling quantities (NOT coverage claims): joint greedy
  43,182 -> 43,181; probing worklist 64,249 -> 64,248; per-root
  greedy re-routes root 24 2,773 -> 2,772 and root 12 2,929 ->
  2,928, free_now/uncovered identical on all 20 roots.

## Method record

- BASE-side pin reproduction (standing anchor, executed BEFORE
  the declaration): the published twenty-first k02 refresh
  (CACHE `b6defe10...`) reproduced the published twenty-first
  reaudit outputs byte-for-byte on this host (summary `98ed6ef3`,
  closure `6f185058`, per-root `faf8e1f2`, worklist `dfc6fec4`).
- Refresh `refresh-adoption-twentysecond-k02.py` (3-region
  byte-clone of the twenty-first k02 refresh): 3 sequential runs
  byte-identical (summary `32dc2595`, closure `b5a0675b`, per-root
  `196d3b65`, worklist `29a81538`).
- Measurer `measurer-adoption-twentysecond-k02.py`: full pin
  battery (graph, update8, merger `90711961`, adoption manifest
  `960a0c06`, increment `25a7f908`, BASE/SCEN cache shas, BASE-side
  reaudit outputs, worklist regen pins) + independent census
  recount + churn/greedy/update8/worklist measurement + internal
  tamper battery; 3 runs byte-identical (census json `97d5cbd5`).
- External tamper battery 4/4 fail-closed (SCEN-cache verdict
  flip, BASE closure byte-tamper, adoption-manifest byte-tamper,
  SCEN worklist row deletion - all abort at their sha/size pins
  before the census json is written) + clean control re-PASS
  byte-identical.  Disclosed battery-process issue: the first
  battery attempt's RUN variable did not re-parse `&&` as an
  operator, so the probes never ran the measurer; re-run with a
  shell function, all probes executed fail-closed
  (`output/tamper-battery-stdout.log`).

## Claim status

NO verdict consumed. Class-status flips and ladder membership are
census bookkeeping, not class closures and not root verdicts. The
standard 11x11 empty board: UNKNOWN. All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair
{100,108}: UNKNOWN. Every closure class (34269 included): UNKNOWN.
Nodes are bookkeeping, never verdicts.
