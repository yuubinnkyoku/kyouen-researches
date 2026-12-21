# Declaration: n11 k08 958143 15M canonical adoption reaudit (publish-then-execute)

Head pin: this declaration is published at repo main HEAD `2bd9e553b7f77519d681b0932e8ffba2fcfb38dc` (completion log of the k08 958143 15M canonical adoption). It pre-registers, before the measurer and its census outputs are published, the full structure and every expected measured delta of the reaudit Part `n11-k08-958143-15m-adoption-reaudit-20261129`.

## Scope and standing anchors

- BASE side: the published k07 958080 15M adoption-reaudit kit (commit `67b2aef0`, declaration `ff0afb6e`, completion log `89ed9e03`), i.e. the standing head of record `5a4234a1a42f1d364100a6e50b38dca9908657d568fc9b7b5fdf214883bb4396` (merged-exact-s5-chain-plus-k07-958080-15m-20261129.cache, 6,915 rows WIN 233 / LOSS 6,682) and its reaudit outputs.
- SCEN side: the new head of record `420644bea094a2ebcfb6ec7fd629bba4b3b592a85a0667a5cea603640cc3126e` (merged-exact-s5-chain-plus-k08-958143-15m-20261129.cache, 6,916 rows WIN 234 / LOSS 6,682), adopted by the published k08 adoption kit (declaration `1477f7f4`, kit `33d7f16d`, completion log `2bd9e553`).
- The adopted row is exactly one WIN increment row `s5verdict,1152921504607899648,73014444032,5,1,2236690` (s5 index 958143, serving class 34269), increment sha `6a96271b17983e777c26cd3b3234e55ce0666f562fd0c7c174dca577cf7d2139`, adoption manifest sha `52802f957c326746c529ce6c0136d02d4f0dd205aa41827615a026542227458b`.
- Fail-closed pins re-verified by the measurer before any census is written: dependency graph `54f9c3643eeba139ea5e8d3babb1db9744d19f00f3cf024bbf192ec0d408c00b`, update8 repaired joint plan `b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719`, evidence policy `78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2`, quarantine `81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9`, independent board source `954d3a104c1723ebb15b8c9bae63a4494f07f9eb73446a6d067c4fd6a4ba189f`, union merger `907119610034fb2aebfde012550a4129dfa3b086c6de11194e856747ac74606a`.

## Scratch disclosure (k07-precedent pattern)

The SCEN-side refresh was executed locally in scratch BEFORE this declaration was drafted, exactly as in the k07 reaudit (its outputs were then re-measured by the published fail-closed measurer; the same happens here). The refresh script `reaudit/scripts/refresh-adoption-k08-958143.py` is a 3-region byte-clone of the published k07 refresh (docstring, CACHE path, expected cache sha; script sha `815573e510207e5387a4742d5a2d9f41390970f52544131d752c2e2e066ca392`). Scratch output shas, to be byte-reproduced by the published kit's three fresh refresh runs:

- closure-classes.csv `4a345d6837981b449b90717c8e1ab980f2e19b86cd74943af6aa8079a85b87ee`
- per-root-coverage.csv `d9668bab479d844d22fb142c97ab2d3194369e8c8ed8b78a3f5497a20832b503`
- refresh-summary.json `b74df42dd99bae54fa7b4acc8c3b09a5d03aea10d9cf4a770866c763913fa229`
- probe-worklist.csv `0fdb7d0327b0bf63308dd76f956252e10f46fb8ce6187824aa4cf248c1b86e1e`, size 3,713,714 bytes (unpublished in the kit per the size policy; pinned by sha and re-derived byte-identically by each fresh run)

BASE-side reaudit output shas (byte-reproduced locally from the published k07 reaudit kit and re-pinned here): refresh-summary `e2b7b346f68f61692fc234d049d0f2876dfb30188361951d2810258e9ece62c3`, closure-classes `2c3c8d00e726df32137435265513c5d0539014c858b7c53a2823f36dabdf76c6`, per-root-coverage `7bbe943a19eaed24552cca8c219e5e432dafc4fc7fa290aee0a5e4376621a440`, probe-worklist `88c0b187f6d60f4ce0e56831d93efa26b4d050515a267f0190c3153d9ec28349` (size 3,713,843, unpublished per size policy), census-deltas-k07-958080-adoption.json `5b9693ab104460ffcf165a58563d300127a1fd67a88291e2002d684f37908bcd`.

## Pre-registered measured deltas (BASE vs SCEN)

All values below were measured in the scratch premeasure at the pinned inputs and are pre-registered cell-by-cell; the measurer must confirm every one, fail-closed, before writing `output/census-deltas-k08-958143-adoption.json`.

1. Class-status census IDENTICAL (naive 0-flip; the adopted row's serving class 34269 is already excluded_now at BASE, and no other owner class exists for this single-position row): unknown 34,334, excluded_now 186, free_now 39, excluded 390 on BOTH sides. EXPECTED_FLIPS = [].
2. Closure ladder: 797 -> 796 rows; class 34269 EXITS the ladder (rank 1, unknown_now 1 -> 0) - the FIRST serving-class ladder exit in the chain (k07's adoption kept 34269 in the ladder with unknown 2 -> 1); zero ladder entries; new ladder rank 1 is class 12264 (unknown_now 33).
3. Rank churn: exactly 781 churn cells; 780 of them shift by exactly -1; the single exception is class 34912, rank 46 -> 30, unknown_now 55 -> 54 (its own ladder row is the 34269 EXIT's successor path).
4. update8: resolved_among_baseline_requirement grows 301 -> 302 (958143 inserted into the sorted list between 958125 and 962471); resolved_count 301 -> 302; remaining_now 31,321 unchanged; win_hit_groups unchanged (same 40 entries, unknown_s5_children unchanged); groups_free_now 131, total_groups 2,261, union_size_baseline 31,859 unchanged.
5. Worklist: 64,240 -> 64,238 (-2). The adopted position s5 958143 had TWO probe rows at BASE (probe_order 1 under serving class 34269, class_unknown_now 1; probe_order 2352 under serving class 34912, class_unknown_now 55); BOTH are removed at SCEN (an adopted position is no longer an unknown probe). The new first row is s5 415097, serving class 12264 (the former BASE rank-2 ladder class), and the former 34269-block rows renumber by -1. Additionally the remaining 34912 block rows (54 of them) are re-emitted with class_unknown_now 55 -> 54.
6. Joint greedy union: 43,175 -> 43,175 UNCHANGED (no joint re-route; contrast k07's 43,176 -> 43,175).
7. Per-root greedy: exactly ONE re-route, root 24 individual_greedy_union 2,765 -> 2,764; all 19 other roots byte-identical rows.
8. group_best_options_nonfree: 2,080 -> 2,076.
9. inputs: cache_rows 6,915 -> 6,916; cache_rows_in_universe 1,071 -> 1,072; cache_verdicts WIN 233 -> 234, LOSS 6,682 unchanged; known_universe_indices 1,094 -> 1,095; graph_counts unchanged (roots 20, s4_classes_total 34,949, s4_classes_unknown 34,527, s4_classes_loss 32, s4_classes_win_excluded 390, s5_cost_universe 962,525, exact_s5_cache_rows 5,851).
10. WIN/LOSS conflict: none; SCEN cache == BASE cache + exactly the one increment row (merger fail-closed, already audited x3 at adoption).

## Kit plan (published after this declaration)

- `reaudit/scripts/measurer-adoption-k08-958143.py`: structural descendant of the published k07 measurer (`eb231146f93de4b70dfe41541cd9ca44444146b29fc4367552ca7f39e03920de`, kit commit `67b2aef0`), same fail-closed structure, adapted constants (D = this reaudit dir, EV = the k07 reaudit dir as BASE standing anchor, T2 = the k08 adoption dir) and the expected values above. Run x3, all three census outputs byte-identical.
- `reaudit/scripts/battery-external-k08-958143.py`: external tamper battery adapted from the published k07 battery (`badbb79575de6a73b747646a62dae1c46c9bcc0a7fdc63d817e6386d7cd09a6c`), 4/4 fail-closed plus a clean control run.
- Kit carries the three reaudit refresh outputs (summary/closure/per-root) and the measurer census json; the 3.7 MB worklists stay unpublished per the size policy, pinned by sha and regenerated byte-identically by each fresh run.
- Completion log published last, with fetch-back byte verification of every kit file.

## Standing status guard

Adopting solver-trusted S5 labels flips class-status bookkeeping only. No root verdict is consumed, no root freed, no root excluded, no coverage claim is made or changed. The 34269 EXIT is a closure-ladder scheduling/census statement, NOT a claim that class 34269 is completely resolved (its win_hit groups still have unknown_s5_children 54 at SCEN). The standard 11x11 empty board and every one of the 19 central-reply roots remain UNKNOWN; 11x11 is unsolved.

