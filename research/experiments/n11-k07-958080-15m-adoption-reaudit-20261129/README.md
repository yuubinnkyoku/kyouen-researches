# n11 k07 958080 15M adoption reaudit flip-census 2026-11-29

Kit of the k07 958080 15M adoption reaudit flip-census declared
single-owner publish-then-execute (declaration commit `ff0afb6e`,
kit DECLARATION
research/experiments/n11-k07-958080-15m-adoption-reaudit-20261129/DECLARATION.md,
HEAD pin `33977a3c`; a copy is published as
research/log/2026-11-29-n11-k07-958080-15m-adoption-reaudit-declaration.md)
measuring the WIN-side flip-census of the k07 958080 15M canonical
adoption (declaration `02068ad7`, kit `4a56c4ea`, completion log
`1e6d8555`, independent verification log `33977a3c`; new head of
record `5a4234a1...` 6,915 rows WIN 233 / LOSS 6,682) against BASE
`30c2e418...` (6,914 rows WIN 232 / LOSS 6,682, the k06 957713
15M head of record).

## Result (all MEASURED, fail-closed)

- Adopted row: k07 `1152921508919640064:68719476736` (s5 index
  958080, serving class 34269, WIN(1) nodes 4,701,704 @15M).
  Owner class union [34255, 34266, 34269] (INHERITED from the
  published reescalation batch-summary, recomputed at BASE in the
  measurer); the BASE-side statuses of the non-serving owners are
  MEASURED HERE at BASE.
- **Measured status flips: exactly the TWO non-serving owner
  classes, [34255, 34266], flip unknown -> excluded_now** (the
  declaration's pre-registered TWO-flip prediction HOLDS EXACTLY
  with ZERO deviation; the measured flip list is a STRICT SUBSET
  of the owner union).  The serving class 34269 is ALREADY
  excluded_now at BASE - the standing shared-owner PRE-EXCLUSION
  caveat MATERIALIZES for the serving class.
- Census: unknown 34,336 -> 34,334 / excluded_now 184 -> 186 /
  free_now 39 (Board-verified both sides) / excluded 390.
- Serving class 34269 STAYS in the closure ladder: 797 -> 797
  rows, unknown_now 2 -> 1, rank 1 -> 1 kept, NO exit.
- **ZERO ladder churn, exactly as pre-registered**: no class
  enters or leaves the 797-row list and no cell churns rank;
  both flipping owner classes 34255 and 34266 sit OUTSIDE the
  ladder on both sides; the k06-entered class 34912 stays INSIDE
  at rank 46 on both sides; class 721 stays OUTSIDE on both sides
  (the k06 reaudit remains the FIRST and so far only ladder
  entry/exit churn in the adoption chain).
- update8: resolved 300 -> 301 (the adopted s5 index 958080 sits
  INSIDE the frozen baseline requirement, new_resolved [958080]),
  remaining_now 31,321 unchanged, groups_free_now 131 unchanged,
  win-hit group set IDENTICAL 40 -> 40.
- Scheduling quantities: joint greedy 43,176 -> 43,175 (-1
  re-route); probing worklist 64,241 -> 64,240 (-1, measured;
  regen content sha differs from the BASE pin; worklist
  UNPUBLISHED per size policy, pinned in the census json: base
  40cc11ca/3,713,907 B, scen 88c0b187/3,713,843 B); per-root
  coverage MEASURES three individual greedy re-routes all
  DOWNWARD (root 2 drops 6,131 -> 6,130, root 12 drops
  2,924 -> 2,923, root 24 drops 2,766 -> 2,765;
  free_now/uncovered identical on all 20 roots).

## Method (fail-closed, template = k06 957713 reaudit kit)

- Refresh `reaudit/scripts/refresh-adoption-k07-958080.py`:
  3-region byte-clone of the published k06 957713 refresh
  (docstring, CACHE path, expected cache sha `5a4234a1...`); **3
  post-declaration sequential fresh runs byte-identical**
  (closure `2c3c8d00`, per-root `7bbe943a`, summary `e2b7b346`,
  worklist `88c0b187`), each also byte-identical to the
  disclosed pre-declaration scratch runs (the summary sha
  differs from the premeasure scratch pin `5db8ab81` ONLY in
  the embedded cache path field, as pre-registered).
- BASE-side pin reproduction (standing anchor, executed BEFORE
  the declaration): 1 run of the published k06 957713 refresh
  (unchanged bytes, CACHE `30c2e418...`) reproduced the published
  k06 reaudit outputs byte-for-byte on this host (closure
  `296cfe0e`, per-root `90ee8a28`, summary `68137197`).
- Measurer `scripts/measurer-adoption-k07-958080.py`: structural
  adaptation of the published k06 957713 measurer, full pin
  battery (graph, update8, merger `90711961`, adoption manifest
  `1e6966a6`, increment `5f383214`, BASE/SCEN cache shas, BASE-
  side k06 reaudit outputs, worklist regen pins) + independent
  census recount + churn/greedy/update8/worklist measurement +
  internal tamper battery; **3 runs byte-identical** (census json
  `5b9693ab`).
- External tamper battery `scripts/battery-external-k07-958080.py`
  (adaptation of the published k06 957713 external battery):
  **4/4 fail-closed** (SCEN-cache verdict flip of the adopted WIN
  row, BASE closure byte-tamper, adoption-manifest byte-tamper,
  SCEN worklist row deletion - each on a fresh ROOT copy, all
  abort at the measurer's sha/size pins with NO census json
  written) + clean control re-PASS byte-identical
  (`output/tamper-battery-stdout.log`).

## Claim status

NO verdict consumed. Class-status flips and ladder membership are
census bookkeeping, not class closures and not root verdicts. The
standard 11x11 empty board: UNKNOWN. All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair
{100,108}: UNKNOWN. Every closure class (34269, 34255, 34266,
34912, 721 included): UNKNOWN. Nodes are bookkeeping, never
verdicts.
