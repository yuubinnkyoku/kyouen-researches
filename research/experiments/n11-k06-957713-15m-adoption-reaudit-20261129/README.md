# n11 k06 957713 15M adoption reaudit flip-census 2026-11-29

Kit of the k06 957713 15M adoption reaudit flip-census declared
single-owner publish-then-execute (declaration commit `f960a448`,
kit DECLARATION
research/experiments/n11-k06-957713-15m-adoption-reaudit-20261129/DECLARATION.md,
HEAD pin `a6ad56ce`; a copy is published as
research/log/2026-11-29-n11-k06-957713-15m-adoption-reaudit-declaration.md)
measuring the WIN-side flip-census of the k06 957713 15M canonical
adoption (declaration `babe9e73`, kit `bba7f133`, completion log
`e4b09c9ac`; new head of record `30c2e418...` 6,914 rows WIN 232 /
LOSS 6,682) against BASE `dadd3d4d...` (6,913 rows WIN 231 /
LOSS 6,682, the k05 956329 15M head of record).

## Result (all MEASURED, fail-closed)

- Adopted row: k06 `1152921504624676864:68719476736` (s5 index
  957713, serving class 34269, WIN(1) nodes 2,530,544 @15M).
  Owner class union [34207, 34269, 34912] (recomputed at BASE in
  the pre-declaration precheck, agrees with the adoption kit
  batch-summary); the BASE-side statuses of the non-serving
  owners are MEASURED HERE at BASE.
- **Measured status flips: exactly ONE non-serving owner class,
  [34207], flips unknown -> excluded_now** (the declaration's
  pre-registered ONE-flip prediction HOLDS EXACTLY with ZERO
  deviation; the measured flip list is a STRICT SUBSET of the
  owner union).  The serving class 34269 AND the non-serving
  owner 34912 are ALREADY excluded_now at BASE - the standing
  shared-owner PRE-EXCLUSION caveat MATERIALIZES for the serving
  class AND, for the first time in the adoption chain, for a
  non-serving owner too.
- Census: unknown 34,337 -> 34,336 / excluded_now 183 -> 184 /
  free_now 39 (Board-verified both sides) / excluded 390.
- Serving class 34269 STAYS in the closure ladder: 797 -> 797
  rows, unknown_now 3 -> 2, rank 1 -> 1 kept, NO exit.
- **Ladder entry/exit churn, the FIRST in the adoption chain
  (k01-k05 reaudits all measured zero churn)**: the pre-excluded
  owner class 34912 owns the adopted k06 row itself, so its
  cost-unknown drops 56 -> 55 (NOT via a status flip) and it
  CROSSES the ladder admission boundary: 34912 ENTERS the ladder
  at rank 46, displacing the previous rank-68 member class 721
  (unknown_now 56, unchanged) OUT of the 797-row list, with
  EXACTLY 22 rank-churn cells below rank 46, all 22 pre-registered
  cell-by-cell in the declaration and MEASURED EXACTLY.
- update8: resolved 299 -> 300 (the adopted s5 index 957713 sits
  INSIDE the frozen baseline requirement, new_resolved [957713]),
  remaining_now 31,321 unchanged, groups_free_now 131 unchanged,
  win-hit group set IDENTICAL 40 -> 40.
- Scheduling quantities: joint greedy 43,176 -> 43,176 (NO
  re-route, unlike the k05 adoption); probing worklist 64,243 ->
  64,241 (-2, measured; regen content sha differs from the BASE
  pin; worklist UNPUBLISHED per size policy, pinned in the census
  json: base e194a424/3,713,498 B, scen 40cc11ca/3,713,907 B);
  per-root coverage MEASURES two individual greedy re-routes in
  OPPOSITE directions (root 12 rises 2,923 -> 2,924, root 24
  drops 2,767 -> 2,766; free_now/uncovered identical on all 20
  roots).

## Method (fail-closed, template = k05 956329 reaudit kit)

- Refresh `reaudit/scripts/refresh-adoption-k06-957713.py`:
  3-region byte-clone of the published k05 956329 refresh
  (docstring, CACHE path, expected cache sha `30c2e418...`); **3
  post-declaration sequential fresh runs byte-identical**
  (closure `296cfe0e`, per-root `90ee8a28`, summary `68137197`,
  worklist `40cc11ca`), each also byte-identical to the
  disclosed pre-declaration scratch run.
- BASE-side pin reproduction (standing anchor, executed BEFORE
  the declaration): 1 run of the published k05 956329 refresh
  (unchanged bytes, CACHE `dadd3d4d...`) reproduced the published
  k05 reaudit outputs byte-for-byte on this host (closure
  `f090a663`, per-root `eff8148b`, summary `1a6168bf`).
- Measurer `scripts/measurer-adoption-k06-957713.py`: structural
  adaptation of the published k05 956329 measurer, full pin
  battery (graph, update8, merger `90711961`, adoption manifest
  `61b3a25b`, increment `d11cbfdd`, BASE/SCEN cache shas, BASE-
  side k05 reaudit outputs, worklist regen pins) + independent
  census recount + churn/greedy/update8/worklist measurement +
  internal tamper battery; **3 runs byte-identical** (census json
  `93e2e83b`).
- External tamper battery `scripts/battery-external-k06-957713.py`
  (adaptation of the published k05 956329 external battery):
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
{100,108}: UNKNOWN. Every closure class (34269, 34207, 34912, 721
included): UNKNOWN. Nodes are bookkeeping, never verdicts.
