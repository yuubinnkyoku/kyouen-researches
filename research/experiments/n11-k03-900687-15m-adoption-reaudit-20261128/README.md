# n11 k03 900687 15M adoption reaudit flip-census 2026-11-28

Kit of the k03 900687 15M adoption reaudit flip-census declared
single-owner publish-then-execute (declaration commit `67d7b596`,
`research/log/2026-11-28-n11-k03-900687-15m-adoption-reaudit-declaration.md`)
measuring the WIN-side flip-census of the k03 900687 15M canonical
adoption (declaration `d3c04cdf`, kit `b96cf050` + amendment `0fe1369f`;
new head of record `251b04c8...` 6,911 rows WIN 229 / LOSS 6,682)
against BASE `3b83d82a...` (6,910 rows WIN 228 / LOSS 6,682, the k01
355050 L50M head of record).

## Result (all MEASURED, fail-closed)

- Adopted row: k03 `1152921504624672768:68720525312` (s5 index
  900687, serving class 34269, WIN(1) nodes 2,593,751).  Owner
  class union from the frozen graph: [30341, 34269].
- **Measured status flips: exactly ONE owner class, 30341, flips
  unknown -> excluded_now** (the declaration's naive graph-derived
  ONE-flip prediction HOLDS EXACTLY; the measured flip list is a
  STRICT SUBSET of the owner union).  The serving class 34269 is
  ALREADY excluded_now at BASE - the standing shared-owner
  PRE-EXCLUSION caveat MATERIALIZES for the serving class.
- Census: unknown 34,344 -> 34,343 / excluded_now 176 -> 177 /
  free_now 39 (Board-verified both sides) / excluded 390.
- Serving class 34269 STAYS in the closure ladder: 797 -> 797 rows,
  entered [], left [], unknown_now 6 -> 5, rank 1 -> 1 kept, ZERO
  rank-churn cells; NO class exit.  30341 sits OUTSIDE the ladder on
  both sides.
- update8: resolved 296 -> 297 (the adopted s5 index 900687 sits
  INSIDE the frozen baseline requirement), remaining_now 31,321
  unchanged, groups_free_now 131 unchanged, win-hit group set
  IDENTICAL 40 -> 40 (30341 is NOT an update8 plan group class; the
  serving class 34269's plan groups are ALREADY win-hit at BASE).
- Scheduling quantities: joint greedy 43,179 -> 43,178; probing
  worklist 64,246 -> 64,245 (the adopted key's own membership row
  leaves; regen content sha differs from the BASE pin; worklist
  UNPUBLISHED per size policy, pinned in the census json:
  base 51ef6c6c/3,713,690 B, scen 1a56c242/3,713,626 B); per-root
  coverage MEASURES two individual greedy re-routes (root 24 drops
  2,770 -> 2,769, root 12 drops 2,926 -> 2,925; free_now/uncovered
  identical on all 20 roots).

## Method (fail-closed, template = k01 355050 reaudit kit)

- Refresh `reaudit/scripts/refresh-adoption-k03-900687.py`:
  3-region byte-clone of the published k01 355050 refresh
  (docstring, CACHE path, expected cache sha `251b04c8...`); **3
  sequential fresh runs byte-identical** (summary `ee213f44`,
  closure `5514de23`, per-root `8d3ea34c`, worklist `1a56c242`),
  each also byte-identical to the disclosed pre-declaration
  scratch run.
- BASE-side pin reproduction (standing anchor, executed BEFORE the
  declaration): 1 run of the published k01 355050 refresh
  (unchanged bytes, CACHE `3b83d82a...`) reproduced the published
  k01 reaudit outputs byte-for-byte on this host (summary
  `f8c1dbe4`, closure `d2a838dd`, per-root `c23ec9eb`, worklist
  regen `51ef6c6c`).
- Measurer `scripts/measurer-adoption-k03-900687.py`: structural
  adaptation of the published k01 355050 measurer, full pin
  battery (graph, update8, merger `90711961`, adoption manifest
  `bcfb4ac2`, increment `d3ec5a0c`, BASE/SCEN cache shas, BASE-side
  reaudit outputs, worklist regen pins) + independent census
  recount + churn/greedy/update8/worklist measurement + internal
  tamper battery; **3 runs byte-identical** (census json
  `0c73c501`).  Two transcription slips in pinned constants (a
  BASE closure sha digit, a BASE per-root sha digit) and two
  mis-adapted expectations (serving-class mask, owner-count hist)
  were caught by the measurer's own fail-closed asserts and fixed
  BEFORE any census json was accepted; the accepted json is the
  3-run byte-identical pin.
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
{100,108}: UNKNOWN. Every closure class (34269, 30341 included):
UNKNOWN. Nodes are bookkeeping, never verdicts.
