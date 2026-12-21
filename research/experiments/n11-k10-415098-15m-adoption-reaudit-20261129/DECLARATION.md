# Declaration: n11 k10 415098 15M canonical LOSS-row adoption reaudit (publish-then-execute)

Head pin: this declaration is published at repo main HEAD `b7373876797a62e26d4f6e2005d1948c83fe0afa` (completion log of the k10 415098 15M canonical LOSS-row adoption). It pre-registers, before the measurer and its census outputs are published, the full structure and every expected measured delta of the reaudit Part `n11-k10-415098-15m-adoption-reaudit-20261129`.

## Scope and standing anchors

- BASE side: the published k09 415097 15M adoption-reaudit kit (commit `2fb0350c`, declaration `9729477b`, completion log `9e49f34a`), i.e. the standing head of record `f532e6ed40b3983d1e0bed9942f975bdd05849c28a680b46696cd60204aaafcb` (merged-exact-s5-chain-plus-k09-415097-15m-20261129.cache, 6,917 rows WIN 234 / LOSS 6,683) and its reaudit outputs.
- SCEN side: the new head of record `4dced10906a0600546cc83d351d87718f9237cd62efb4b08100378cf02afa37f` (merged-exact-s5-chain-plus-k10-415098-15m-20261129.cache, 6,918 rows WIN 234 / LOSS 6,684), adopted by the published k10 adoption kit (declaration `9fce1701`, kit `57b1a7fa`, completion log `b7373876`).
- The adopted row is exactly one LOSS increment row `s5verdict,1152921504606880801,0,5,2,3787250` (s5 index 415098, serving class 12264, the SECOND consecutive worklist-head LOSS row of the chain), increment sha `0632675a1b84e4370f488c780d51237df3a0de926cf1f9fe395b932402fea670`, adoption manifest sha `12e22b8f5fdac5843f50d16343318a5da5c92da703a7ff59c608f6d2719ac11a` (schema n11-k10-415098-15m-loss-adoption-manifest-v1, expected_merged_sha256 4dced109).
- Fail-closed pins re-verified by the measurer before any census is written: dependency graph `54f9c3643eeba139ea5e8d3dabb1db9744d19f00f3cf024bbf192ec0d408c00b`, update8 repaired joint plan `b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719`, evidence policy `78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2`, quarantine `81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9`, independent board source `954d3a104c1723ebb15b8c9bae63a4494f07f9eb73446a6d067c4fd6a4ba189f`, union merger `907119610034fb2aebfde012550a4129dfa3b086c6de11194e856747ac74606a`.

## Scratch disclosure (k08/k09-precedent pattern)

The SCEN-side refresh was executed locally in scratch BEFORE this declaration was drafted (the published premeasure commit `49950cd1` already measured the same SCEN cache byte-identically). The refresh script `reaudit/scripts/refresh-adoption-k10-415098.py` is a 3-region byte-clone of the published k09 reaudit refresh (docstring, CACHE path, expected cache sha; script sha `2dd55a039a6e5351577274b45c3a75adc17a3ded036558cad168248e304c508a`). Scratch output shas, to be byte-reproduced by the published kit's three fresh refresh runs:

- closure-classes.csv `09ded2c58e1e4ea3d9ef888dc009cc743e163db764785641dddc06943a529289`
- per-root-coverage.csv `a8f0397e436243dcc8ec3d138f8a097b69a06a9f41c4122e73aecc851b9c21cf`
- refresh-summary.json `d8b4c68817556c8b7a9810051f91f659049aa172bef8383ad226bba1a304baad`
- probe-worklist.csv `bb8d274cc35c72260c13c7c635e798318e47e96dcdec130d63b178d9092342fb`, size 3,713,608 bytes (unpublished in the kit per the size policy; pinned by sha and re-derived byte-identically by each fresh run)

Closure/per-root/worklist are additionally byte-identical to the published premeasure scratch outputs (commit 49950cd1); only refresh-summary.json differs, in exactly the disclosed cache-path field.

BASE-side reaudit output shas (byte-reproduced locally from the published k09 reaudit kit and re-pinned here): refresh-summary `6af243507cbf4c3caa7b2aa2c91a630d81e9c0d3e21fe62927aa53e1a71d4de9`, closure-classes `ea99f7c73bae41b6fb74b065a00cbf6a536913b70ca2505e795fd617026a8e3a`, per-root-coverage `46f14f848cdb047425d2857bc2a3f6b43d5f5640e41d7f2704ceaf0f44385ab5`, probe-worklist `bfaee1c73489f0ae943c1a8fac334381055a854e6d784f11bbf2b313066841e5` (size 3,713,661, unpublished per size policy), census-deltas-k09-415097-adoption.json `67693c4ce7c1b821a1a5774d7fb1de070c77695b166d9b8e648fc364d65a80e5`.

## Pre-registered measured deltas (BASE vs SCEN)

All values below were measured in the scratch premeasure (and independently in the published premeasure 49950cd1) at the pinned inputs and are pre-registered cell-by-cell; the measurer must confirm every one, fail-closed, before writing `output/census-deltas-k10-415098-adoption.json` (accepted 3-run pin `5a6e6bf387566b4509961a21f3cf18b87e979a6514b159ed6add41dc5f8274d1`).

1. Class-status census IDENTICAL (naive 0-flip; a LOSS row excludes nothing): unknown 34,334, excluded_now 186, free_now 39, excluded 390 on BOTH sides. EXPECTED_FLIPS = []. The adopted row's owner union is [12264, 12273, 12274, 24674]: the serving class 12264 is already excluded_now at BASE (pre-excluded, win-hit by an earlier adopted child) and stays excluded_now; the three co-owners 12273, 12274, 24674 stay unknown on both sides.
2. Closure ladder: 796 -> 796 rows STAY; zero entries, zero exits; the serving class 12264 stays ladder rank 1 with unknown_now 32 -> 31 via its OWN row. Exactly ZERO rank churn (the second consecutive no-movement Part of the chain).
3. Off-ladder owner arithmetic: the three co-owners 12273, 12274, 24674 (all OUTSIDE the ladder on both sides) drop unknowns 106 -> 105, 104 -> 103 and 112 -> 111 via the SAME adopted row.
4. update8: resolved_among_baseline_requirement grows 303 -> 304 (415098 inserted into the sorted list at index 119, strictly between 415097 and 423887); resolved_count 303 -> 304; remaining_now 31,321 unchanged; win_hit_groups unchanged (same 40 entries); groups_free_now 131, total_groups 2,261, union_size_baseline 31,859 unchanged.
5. Worklist: 64,237 -> 64,236 (-1). The adopted position s5 415098 had exactly ONE probe row at BASE (probe_order 1 under serving class 12264, legal 85, class_unknown_now 32); it is removed at SCEN. The new first row is s5 415099, key 1152921504606856225:0, legal 91, serving class 12264, class_unknown_now 31 (second row s5 415100 legal 78).
6. Joint greedy union: 43,174 -> 43,173 (downward).
7. Per-root greedy: exactly ONE re-route, root 5 individual_greedy_union 2,864 -> 2,863; all 19 other roots byte-identical rows; free_now/uncovered identical on all 20 roots.
8. group_best_options_nonfree: 2,076 -> 2,076 UNCHANGED (a LOSS row frees no group option).
9. inputs: cache_rows 6,917 -> 6,918; cache_rows_in_universe 1,073 -> 1,074; cache_verdicts WIN 234 unchanged, LOSS 6,683 -> 6,684; known_universe_indices 1,096 -> 1,097; graph_counts unchanged (roots 20, s4_classes_total 34,949, s4_classes_unknown 34,527, s4_classes_loss 32, s4_classes_win_excluded 390, s5_cost_universe 962,525, exact_s5_cache_rows 5,851).
10. WIN/LOSS conflict: none; SCEN cache == BASE cache + exactly the one increment row (merger fail-closed, already audited x3 at adoption; the adoption kit's G6 gate additionally proved the merged output byte-identical to the published premeasure SCEN cache).

## Kit plan (published after this declaration)

- `reaudit/scripts/refresh-adoption-k10-415098.py` (sha `2dd55a03...`): 3-region byte-clone of the published k09 reaudit refresh; run x3 fresh post-declaration, all three output sets byte-identical to the scratch shas above.
- `scripts/measurer-adoption-k10-415098.py` (sha `19a0619d72d13cf0fae07f70d159ce46f58b477ee330bf141519421cf05d8ddf`): structural descendant of the published k09 measurer (`c3cc5e9aec7fedf3cbba8ac805276ceb7af68941d94fed0fd2b651f63c28e4e4`, kit commit `2fb0350c`), same fail-closed structure, adapted constants and the expected values above, with the LOSS-row internal tamper battery re-based (tamper 1 flips the adopted LOSS row to WIN and must win-hit ALL FOUR owner classes - census unknown 34,331 / excluded_now 189 exactly; tamper 2 restores the BASE census; tamper 3 reproduces the SCEN census; tamper 4 breaks the sha gate). Run x3, all three census outputs byte-identical.
- `scripts/battery-external-k10-415098.py` (sha `24de69e108826edabc19f03ac2bcfe324beef7151d0f5cd834f75790c260d61d`): external tamper battery MT1 (SCEN verdict flip LOSS -> WIN), MT2 (BASE closure byte-tamper), MT3 (adoption-manifest nodes tamper), MT4 (SCEN worklist row deletion) 4/4 fail-closed + clean control PASS (census byte-identical to the accepted pin); stdout log published as output/tamper-battery-stdout.log.
- Kit publishes: DECLARATION.md, README.md, MANIFEST-sha256.txt, reaudit/scripts/refresh..., reaudit/output/{refresh-summary.json, closure-classes.csv, per-root-coverage.csv} (probe-worklist.csv UNPUBLISHED per size policy, pinned by sha), scripts/{measurer, battery-external}, output/{census-deltas-k10-415098-adoption.json, tamper-battery-stdout.log}.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed. The standard 11x11 empty board: UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every closure class (12264, 12273, 12274, 24674 included): UNKNOWN. Nodes and wall_s are bookkeeping. This lane runs without access to the user's computer (scheduled task); publication is via the GitHub API only.
