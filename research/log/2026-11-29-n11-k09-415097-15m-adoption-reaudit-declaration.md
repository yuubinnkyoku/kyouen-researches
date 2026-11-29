# Declaration: n11 k09 415097 15M canonical LOSS-row adoption reaudit (publish-then-execute)

Head pin: this declaration is published at repo main HEAD `d88d62bebe08ffb3d7612c46e576837d73e385ff` (completion log of the k09 415097 15M canonical LOSS-row adoption). It pre-registers, before the measurer and its census outputs are published, the full structure and every expected measured delta of the reaudit Part `n11-k09-415097-15m-adoption-reaudit-20261129`.

## Scope and standing anchors

- BASE side: the published k08 958143 15M adoption-reaudit kit (commit `5762112e`, declaration `67a242b2`, completion log `690d3a1f`), i.e. the standing head of record `420644bea094a2ebcfb6ec7fd629bba4b3b592a85a0667a5cea603640cc3126e` (merged-exact-s5-chain-plus-k08-958143-15m-20261129.cache, 6,916 rows WIN 234 / LOSS 6,682) and its reaudit outputs.
- SCEN side: the new head of record `f532e6ed40b3983d1e0bed9942f975bdd05849c28a680b46696cd60204aaafcb` (merged-exact-s5-chain-plus-k09-415097-15m-20261129.cache, 6,917 rows WIN 234 / LOSS 6,683), adopted by the published k09 adoption kit (declaration `f7faf04d`, kit `97390d06`, completion log `d88d62be`).
- The adopted row is exactly one LOSS increment row `s5verdict,1152921504606864417,0,5,2,2373383` (s5 index 415097, serving class 12264, the FIRST worklist-head LOSS row of the k01-k09 chain), increment sha `5f34be8610dd4105027cab8d97e215e2008f4f24d7eb301d45936fd96fc12a22`, adoption manifest sha `40d0ac5a8288d8f377092f3ecbcd06b568833f362ece8157d2c7c2849b0dd1f5` (schema n11-k09-415097-15m-loss-adoption-manifest-v1, expected_merged_sha256 f532e6ed).
- Fail-closed pins re-verified by the measurer before any census is written: dependency graph `54f9c3643eeba139ea5e8d3dabb1db9744d19f00f3cf024bbf192ec0d408c00b`, update8 repaired joint plan `b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719`, evidence policy `78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2`, quarantine `81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9`, independent board source `954d3a104c1723ebb15b8c9bae63a4494f07f9eb73446a6d067c4fd6a4ba189f`, union merger `907119610034fb2aebfde012550a4129dfa3b086c6de11194e856747ac74606a`.

## Scratch disclosure (k07/k08-precedent pattern)

The SCEN-side refresh was executed locally in scratch BEFORE this declaration was drafted (the published premeasure commit `a522abe5` already measured the same SCEN cache byte-identically). The refresh script `reaudit/scripts/refresh-adoption-k09-415097.py` is a 3-region byte-clone of the published k08 reaudit refresh (docstring, CACHE path, expected cache sha; script sha `7643fe27efba4fbe37503976b6a7559159a474ce7146cdee6e8447b3a26c24a8`). Scratch output shas, to be byte-reproduced by the published kit's three fresh refresh runs:

- closure-classes.csv `ea99f7c73bae41b6fb74b065a00cbf6a536913b70ca2505e795fd617026a8e3a`
- per-root-coverage.csv `46f14f848cdb047425d2857bc2a3f6b43d5f5640e41d7f2704ceaf0f44385ab5`
- refresh-summary.json `6af243507cbf4c3caa7b2aa2c91a630d81e9c0d3e21fe62927aa53e1a71d4de9`
- probe-worklist.csv `bfaee1c73489f0ae943c1a8fac334381055a854e6d784f11bbf2b313066841e5`, size 3,713,661 bytes (unpublished in the kit per the size policy; pinned by sha and re-derived byte-identically by each fresh run)

Closure/per-root/worklist are additionally byte-identical to the published premeasure scratch outputs (commit a522abe5); only refresh-summary.json differs, in exactly the disclosed cache-path field.

BASE-side reaudit output shas (byte-reproduced locally from the published k08 reaudit kit and re-pinned here): refresh-summary `b74df42dd99bae54fa7b4acc8c3b09a5d03aea10d9cf4a770866c763913fa229`, closure-classes `4a345d6837981b449b90717c8e1ab980f2e19b86cd74943af6aa8079a85b87ee`, per-root-coverage `d9668bab479d844d22fb142c97ab2d3194369e8c8ed8b78a3f5497a20832b503`, probe-worklist `0fdb7d0327b0bf63308dd76f956252e10f46fb8ce6187824aa4cf248c1b86e1e` (size 3,713,714, unpublished per size policy), census-deltas-k08-958143-adoption.json `c140926fb563d07d89308e5821439eaa3aae935a5dceace27928f931c920e643`.

## Pre-registered measured deltas (BASE vs SCEN)

All values below were measured in the scratch premeasure (and independently in the published premeasure a522abe5) at the pinned inputs and are pre-registered cell-by-cell; the measurer must confirm every one, fail-closed, before writing `output/census-deltas-k09-415097-adoption.json` (accepted 3-run pin `67693c4ce7c1b821a1a5774d7fb1de070c77695b166d9b8e648fc364d65a80e5`).

1. Class-status census IDENTICAL (naive 0-flip; a LOSS row excludes nothing): unknown 34,334, excluded_now 186, free_now 39, excluded 390 on BOTH sides. EXPECTED_FLIPS = []. The adopted row's owner union is [12264, 12271, 12272, 32179]: the serving class 12264 is already excluded_now at BASE (pre-excluded, win-hit by an earlier adopted child) and stays excluded_now; the three co-owners 12271, 12272, 32179 stay unknown on both sides.
2. Closure ladder: 796 -> 796 rows STAY; zero entries, zero exits; the serving class 12264 stays ladder rank 1 with unknown_now 33 -> 32 via its OWN row. This is the first Part of the adoption chain with ZERO rank churn (no ladder cell moves rank at all).
3. Off-ladder owner arithmetic: the three co-owners 12271, 12272, 32179 (all OUTSIDE the ladder on both sides) drop unknowns 104 -> 103, 106 -> 105 and 108 -> 107 via the SAME adopted row.
4. update8: resolved_among_baseline_requirement grows 302 -> 303 (415097 inserted into the sorted list between 415096 and 423887); resolved_count 302 -> 303; remaining_now 31,321 unchanged; win_hit_groups unchanged (same 40 entries); groups_free_now 131, total_groups 2,261, union_size_baseline 31,859 unchanged.
5. Worklist: 64,238 -> 64,237 (-1). The adopted position s5 415097 had exactly ONE probe row at BASE (probe_order 1 under serving class 12264, class_unknown_now 33); it is removed at SCEN. The new first row is s5 415098, key 1152921504606880801:0, legal 85, serving class 12264, class_unknown_now 32.
6. Joint greedy union: 43,175 -> 43,174 (downward; contrast k08's unchanged).
7. Per-root greedy: exactly ONE re-route, root 5 individual_greedy_union 2,865 -> 2,864; all 19 other roots byte-identical rows; free_now/uncovered identical on all 20 roots.
8. group_best_options_nonfree: 2,076 -> 2,076 UNCHANGED (a LOSS row frees no group option).
9. inputs: cache_rows 6,916 -> 6,917; cache_rows_in_universe 1,072 -> 1,073; cache_verdicts WIN 234 unchanged, LOSS 6,682 -> 6,683; known_universe_indices 1,095 -> 1,096; graph_counts unchanged (roots 20, s4_classes_total 34,949, s4_classes_unknown 34,527, s4_classes_loss 32, s4_classes_win_excluded 390, s5_cost_universe 962,525, exact_s5_cache_rows 5,851).
10. WIN/LOSS conflict: none; SCEN cache == BASE cache + exactly the one increment row (merger fail-closed, already audited x3 at adoption; the adoption kit's G6 gate additionally proved the merged output byte-identical to the published premeasure SCEN cache).

## Kit plan (published after this declaration)

- `reaudit/scripts/refresh-adoption-k09-415097.py` (sha `7643fe27...`): 3-region byte-clone of the published k08 reaudit refresh; run x3 fresh post-declaration, all three output sets byte-identical to the scratch shas above.
- `scripts/measurer-adoption-k09-415097.py` (sha `c3cc5e9aec7fedf3cbba8ac805276ceb7af68941d94fed0fd2b651f63c28e4e4`): structural descendant of the published k08 measurer (`1fbda96054071e6d461f02e3985f345f34ec693fee904dcd5b92a24776d6aa96`, kit commit `5762112e`), same fail-closed structure, adapted constants and the expected values above, with the LOSS-row internal tamper battery re-based (tamper 1 flips the adopted LOSS row to WIN and must win-hit ALL FOUR owner classes - census unknown 34,331 / excluded_now 189 exactly; tamper 2 restores the BASE census; tamper 3 reproduces the SCEN census; tamper 4 breaks the sha gate). Run x3, all three census outputs byte-identical.
- `scripts/battery-external-k09-415097.py` (sha `36da3c3fababfeb02d7016bbd51beeca3528048942d5742694011df835d9b5a1`): external tamper battery MT1 (SCEN verdict flip LOSS -> WIN), MT2 (BASE closure byte-tamper), MT3 (adoption-manifest nodes tamper), MT4 (SCEN worklist row deletion) 4/4 fail-closed + clean control PASS (census byte-identical to the accepted pin); stdout log published as output/tamper-battery-stdout.log.
- Kit publishes: DECLARATION.md, README.md, MANIFEST-sha256.txt, reaudit/scripts/refresh..., reaudit/output/{refresh-summary.json, closure-classes.csv, per-root-coverage.csv} (probe-worklist.csv UNPUBLISHED per size policy, pinned by sha), scripts/{measurer, battery-external}, output/{census-deltas-k09-415097-adoption.json, tamper-battery-stdout.log}.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed. The standard 11x11 empty board: UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every closure class (12264, 12271, 12272, 32179 included): UNKNOWN. Nodes and wall_s are bookkeeping. This lane runs without access to the user's computer (scheduled task); publication is via the GitHub API only.
