# n11 k08 958143 15M adoption reaudit flip-census 2026-11-29

Kit of the k08 958143 15M adoption reaudit flip-census declared
single-owner publish-then-execute (declaration commit `67a242b2`,
kit DECLARATION
research/experiments/n11-k08-958143-15m-adoption-reaudit-20261129/DECLARATION.md,
HEAD pin `2bd9e553`) measuring the WIN-side flip-census of the k08
958143 15M canonical adoption (declaration `1477f7f4`, kit
`33d7f16d`, completion log `2bd9e553`; new head of record
`420644be...` 6,916 rows WIN 234 / LOSS 6,682) against BASE
`5a4234a1...` (6,915 rows WIN 233 / LOSS 6,682, the k07 958080
15M head of record).

## Result (all MEASURED, fail-closed)

- Adopted row: k08 `1152921504607899648:73014444032` (s5 index
  958143, serving class 34269, WIN(1) nodes 2,236,690 @15M).
  Owner class union [34269, 34912] (INHERITED from the published
  reescalation batch-summary, recomputed at BASE in the measurer);
  the BASE-side statuses of both owners are MEASURED HERE at BASE.
- **Measured status flips: ZERO** (the declaration's
  pre-registered ZERO-flip prediction HOLDS EXACTLY with ZERO
  deviation): BOTH owner classes 34269 and 34912 are ALREADY
  excluded_now at BASE - the standing shared-owner PRE-EXCLUSION
  caveat MATERIALIZES for BOTH owners.
- Census: unknown 34,334 / excluded_now 186 / free_now 39
  (Board-verified both sides) / excluded 390 - IDENTICAL on both
  sides.
- Serving class 34269 EXITS the closure ladder: 797 -> 796 rows,
  unknown_now 1 -> 0, rank 1 at BASE (k08 IS its last
  cost-unknown) - the FIRST serving-class ladder exit in the
  adoption chain; NO class enters; the new ladder rank 1 is class
  12264 (unknown_now 33).
- **Rank churn, exactly as pre-registered**: 781 churn cells, 780
  of them shifting by exactly -1, the single exception class 34912
  rank 46 -> 30 with unknown_now 55 -> 54 (via its own row);
  classes 34255, 34266 and 721 stay OUTSIDE the ladder on both
  sides.
- update8: resolved 301 -> 302 (the adopted s5 index 958143 sits
  INSIDE the frozen baseline requirement, new_resolved [958143]),
  remaining_now 31,321 unchanged, groups_free_now 131 unchanged,
  win-hit group set IDENTICAL 40 -> 40.
- Scheduling quantities: joint greedy 43,175 -> 43,175 (NO
  re-route); probing worklist 64,240 -> 64,238 (-2, measured: the
  TWO s5 958143 probe rows - probe_order 1 under serving class
  34269 and probe_order 2352 under serving class 34912 - both
  removed; the remaining 34912 block rows re-emit with
  class_unknown_now 55 -> 54; regen content sha differs from the
  BASE pin; worklist UNPUBLISHED per size policy, pinned in the
  census json: base 88c0b187/3,713,843 B, scen
  0fdb7d03/3,713,714 B); per-root coverage MEASURES ONE individual
  greedy re-route DOWNWARD (root 24 drops 2,765 -> 2,764;
  free_now/uncovered identical on all 20 roots);
  group_best_options_nonfree 2,080 -> 2,076.

## Method (fail-closed, template = k07 958080 reaudit kit 67b2aef0)

- Refresh `reaudit/scripts/refresh-adoption-k08-958143.py`:
  3-region byte-clone of the published k07 958080 refresh
  (docstring line, CACHE path, expected cache sha `420644be...`);
  script sha `815573e5...` matches the declaration pin. **3 fresh
  runs on this host, all four outputs byte-identical across runs
  and to the scratch-disclosed declaration shas** (closure
  `4a345d68`, per-root `d9668bab`, summary `b74df42d`, worklist
  `0fdb7d03`).
- Measurer `scripts/measurer-adoption-k08-958143.py`: structural
  descendant of the published k07 measurer (adapted D/EV/T2 anchors
  and the pre-registered expected values). **Run x3, census json
  byte-identical across runs** (`c140926f...`). Fail-closed pins:
  graph `54f9c364`, update8 `b658290a`, merger `90711961`,
  manifest `52802f95`, base cache `5a4234a1`, scen cache
  `420644be`, increment `6a96271b`, BASE reaudit outputs
  (summary `e2b7b346`, closure `2c3c8d00`, per-root `7bbe943a`),
  BASE worklist pin `88c0b187`, SCEN worklist pin `0fdb7d03`.
- External tamper battery
  `scripts/battery-external-k08-958143.py` (fresh minimal ROOT copy
  per case): **4/4 fail-closed + clean control PASS** (log:
  output/tamper-battery-stdout.log).

## Standing status guard

Adopting solver-trusted S5 labels flips class-status bookkeeping
only: no root verdict is consumed, no root freed, no root excluded,
no coverage claim is made or changed. The 34269 EXIT is a
closure-ladder scheduling/census statement, NOT a claim that class
34269 is completely resolved (its win_hit groups still have
unknown_s5_children 54 at SCEN). The standard 11x11 empty board and
every one of the 19 central-reply roots stay UNKNOWN; 11x11 is
unsolved. Next chain event: the 25th fresh closure-ladder-top
selection (new ladder top class 12264).
