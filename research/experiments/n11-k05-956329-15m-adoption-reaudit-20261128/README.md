# n11 k05 956329 15M adoption reaudit flip-census 2026-11-28

Kit of the k05 956329 15M adoption reaudit flip-census declared
single-owner publish-then-execute (declaration commit `164877a2`,
`research/log/2026-11-28-n11-k05-956329-15m-adoption-reaudit-declaration.md`)
measuring the WIN-side flip-census of the k05 956329 15M canonical
adoption (declaration `22797323`, kit `cb5e9ed`, completion log
`92698622`; new head of record `dadd3d4d...` 6,913 rows WIN 231 /
LOSS 6,682) against BASE `d1d68c24...` (6,912 rows WIN 230 /
LOSS 6,682, the k04 941211 15M head of record).

## Result (all MEASURED, fail-closed)

- Adopted row: k05 `1152921504624672770:68719476736` (s5 index
  956329, serving class 34269, WIN(1) nodes 10,959,413 @15M).
  Owner class union [34080, 34081, 34269, 34903] (recomputed at
  BASE in the pre-declaration precheck, agrees with the inherited
  batch-summary); the BASE-side statuses of the non-serving owners
  are MEASURED HERE at BASE.
- **Measured status flips: exactly the THREE non-serving owner
  classes, [34080, 34081, 34903], flip unknown -> excluded_now**
  (the declaration's pre-registered THREE-flip prediction HOLDS
  EXACTLY with ZERO deviation; the measured flip list is a STRICT
  SUBSET of the owner union).  The serving class 34269 is ALREADY
  excluded_now at BASE - the standing shared-owner PRE-EXCLUSION
  caveat MATERIALIZES for the serving class, exactly as for k04.
- Census: unknown 34,340 -> 34,337 / excluded_now 180 -> 183 /
  free_now 39 (Board-verified both sides) / excluded 390.
- Serving class 34269 STAYS in the closure ladder: 797 -> 797
  rows, entered [], left [], unknown_now 4 -> 3, rank 1 -> 1 kept,
  ZERO rank-churn cells; NO class exit.  34080, 34081 and 34903
  sit OUTSIDE the ladder on both sides.
- update8: resolved 298 -> 299 (the adopted s5 index 956329 sits
  INSIDE the frozen baseline requirement, new_resolved [956329]),
  remaining_now 31,321 unchanged, groups_free_now 131 unchanged,
  win-hit group set IDENTICAL 40 -> 40.
- Scheduling quantities: joint greedy 43,177 -> 43,176; probing
  worklist 64,244 -> 64,243 (the adopted key's own membership row
  leaves; regen content sha differs from the BASE pin; worklist
  UNPUBLISHED per size policy, pinned in the census json:
  base 866057fa/3,713,562 B, scen e194a424/3,713,498 B); per-root
  coverage MEASURES two individual greedy re-routes (root 12 drops
  2,924 -> 2,923, root 24 drops 2,768 -> 2,767; free_now/uncovered
  identical on all 20 roots).

## Method (fail-closed, template = k04 941211 reaudit kit)

- Refresh `reaudit/scripts/refresh-adoption-k05-956329.py`:
  3-region byte-clone of the published k04 941211 refresh
  (docstring, CACHE path, expected cache sha `dadd3d4d...`); **3
  post-declaration sequential fresh runs byte-identical**
  (closure `f090a663`, per-root `eff8148b`, summary `1a6168bf`,
  worklist `e194a424`), each also byte-identical to the disclosed
  pre-declaration scratch run.
- BASE-side pin reproduction (standing anchor, executed BEFORE the
  declaration): 1 run of the published k04 941211 refresh
  (unchanged bytes, CACHE `d1d68c24...`) reproduced the published
  k04 reaudit outputs byte-for-byte on this host (closure
  `89b6317d`, per-root `036cca1f`, summary `1d5ccb8b`).
- Measurer `scripts/measurer-adoption-k05-956329.py`: structural
  adaptation of the published k04 941211 measurer, full pin
  battery (graph, update8, merger `90711961`, adoption manifest
  `c32b8d81`, increment `6a692143`, BASE/SCEN cache shas, BASE-side
  k04 reaudit outputs, worklist regen pins) + independent census
  recount + churn/greedy/update8/worklist measurement + internal
  tamper battery; **3 runs byte-identical** (census json
  `42301f2b`).
- External tamper battery `scripts/battery-external-k05-956329.py`
  (byte-clone of the published k04 941211 external battery):
  **4/4 fail-closed** (SCEN-cache verdict flip of the adopted WIN
  row, BASE closure byte-tamper, adoption-manifest byte-tamper,
  SCEN worklist row deletion - each on a fresh ROOT copy, all
  abort at the measurer's sha/size pins with NO census json
  written) + clean control re-PASS byte-identical
  (`output/tamper-battery-stdout.log`).
- **Disclosed deviation (declaration text, not measurement)**: the
  declaration's tamper-battery parenthetical enumerates the tamper
  sites as "SCEN closure / per-root / summary / census json"; the
  executed canonical battery (the declaration's operative
  "mirroring the k04 reaudit battery" clause) uses the k04
  battery's four sites (SCEN-cache verdict flip / BASE closure /
  adoption-manifest / SCEN worklist row deletion); the measurer's
  internal battery covers the verdict flip / row append / row
  delete / tampered-cache sha gate (all four internal flags PASS in
  the census json).  All executed cases PASS; no measured value is
  affected.

## Claim status

NO verdict consumed. Class-status flips and ladder membership are
census bookkeeping, not class closures and not root verdicts. The
standard 11x11 empty board: UNKNOWN. All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair
{100,108}: UNKNOWN. Every closure class (34269, 34080, 34081,
34903 included): UNKNOWN. Nodes are bookkeeping, never verdicts.
