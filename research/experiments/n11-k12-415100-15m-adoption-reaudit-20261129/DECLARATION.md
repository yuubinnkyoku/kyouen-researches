# Declaration: n11 k12 415100 15M canonical LOSS-row adoption reaudit (publish-then-execute)

Head pin: this declaration is published at repo main HEAD `86175b2e3f1194ac9e7cd407682f8f3d8063562f` (completion log of the k12 415100 15M canonical LOSS-row adoption). It pre-registers the full structure and every expected measured delta of the reaudit Part `n11-k12-415100-15m-adoption-reaudit-20261129`.

## Scope and standing anchors

- BASE side: the published k11 415099 15M adoption-reaudit kit (commit `2c261504`), i.e. the standing head of record `dd36b1dff81429c02659b29866e850e026e18edd99eb937e1c30a2d6408cfeba` (merged-exact-s5-chain-plus-k11-415099-15m-20261129.cache, 6,919 rows WIN 234 / LOSS 6,685) and its reaudit outputs (summary `3bf2f189`, closure `a8f0b238`, per-root `cc61435f`, worklist `7d4a2333` unpublished per size policy, census json `1717315d`).
- SCEN side: the new head of record `ad76f55218f8556f56f972fa568e983cd51dc35543295d6e9f467d51e1a27864` (merged-exact-s5-chain-plus-k12-415100-15m-20261129.cache, 6,920 rows WIN 234 / LOSS 6,686), adopted by the published k12 adoption kit (declaration `09c11c88`, kit commit `4dce7a04` + full-file fix `2d9356a2`, completion log `86175b2e`).
- The adopted row is exactly one LOSS increment row `s5verdict,1152921504606852129,0,5,2,2367729` (s5 index 415100, serving class 12264, the FOURTH consecutive worklist-head LOSS row of the chain), increment sha `32ad8aee09f859577b94de500a2c27335444da8b738dbb021dc2c6d9d67f8c95`, adoption manifest sha `3a9beab67836a726a910ddf0926d4302c949e2d09d66773ab6cb48337a06720d` (schema n11-k12-415100-15m-loss-adoption-manifest-v1, expected_merged_sha256 ad76f552).
- G6 hand-merge AMENDMENT (inherited from the adoption kit): the pinned merger s5_union_merge.py (sha256 90711961...) is NOT republished in main and is not reconstructible in this environment; the measurer instead re-verifies the adoption kit's three published hand-merge audits (`9d35ce97` / `7307f810` / `f159e1cf`, each base dd36b1df + increment 32ad8aee -> out ad76f552, rows 6,920 -> 6,920).
- Fail-closed pins re-verified before any census is written: dependency graph `54f9c3643eeba139ea5e8d3dabb1db9744d19f00f3cf024bbf192ec0d408c00b`, update8 repaired joint plan `b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719`, evidence policy `78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2`, quarantine `81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9`, independent board source `954d3a104c1723ebb15b8c9bae63a4494f07f9eb73446a6d067c4fd6a4ba189f`.

## Owner union (graph-measured, no erratum this Part)

The graph-level owner union of s5 415100 is **[12264, 12267, 12268, 34880]** - graph-measured fresh at the premeasure (commit `c5708906`) and RE-MEASURED here at the frozen graph (54f9c364) by the measurer, CONFIRMING the adoption kit README/declaration wording. No erratum is needed this Part (unlike the k11 reaudit, whose kit README had inherited stale owner-union wording).

## Scratch disclosure (k09/k10/k11-precedent pattern)

The SCEN-side refresh was executed locally in scratch BEFORE this declaration was drafted (the published premeasure kit c5708906 script `refresh-premeasure-k12-415100.py` already measured the same SCEN cache byte-identically: summary `4b6c9b06`, closure `f09bedb8`, per-root `aab5113f`, worklist `ac11dc55`). The reaudit refresh script `reaudit/scripts/refresh-adoption-k12-415100.py` (sha `bb2e93c9dfc099043e733ff5e249b66217de8c7d8c8a75395fb2cc42cdd1e2d7`) is a 3-region byte-clone of the published k11 reaudit refresh (docstring, CACHE path, expected cache sha; base script sha `0db5f2ad395265bb27d0220758b57df886b83781266f5ca20364cfa37c08d43e`). Scratch output shas (3 runs, all byte-identical), to be byte-reproduced by the published kit's fresh refresh runs:

- closure-classes.csv `f09bedb8078bd4e46b75c63d59502b091beaab661ea46887aaef52c94432e526` (byte-identical to the premeasure SCEN closure)
- per-root-coverage.csv `aab5113ffc73033f47299482be5dd133b59a6f803d8ec8a461023b34951f4a2d` (byte-identical to the premeasure SCEN per-root)
- refresh-summary.json `d1a7772f856ba31f81290e26683f275029a032e04390e0fd7c9cd45e9c4aae1d` (differs from the premeasure summary 4b6c9b06 in EXACTLY the one cache-path field)
- probe-worklist.csv `ac11dc554b477464a3b2a2a6b7c327d3490e7cbeb4f0698d0ba35d3c668c7cec`, size 3,713,502 bytes (unpublished in the kit per the size policy; pinned by sha and re-derived byte-identically by each fresh run)

BASE-side reaudit output shas (byte-reproduced locally from the published k11 reaudit kit and re-pinned here): refresh-summary `3bf2f18978934972e7d3a991ce330e2e7425ed5c8e69be2427031e25f0807b7d`, closure-classes `a8f0b23899ff20474ef0e939ad6d418025dd87d112d02a3446eb83ee08955410`, per-root-coverage `cc61435ff7ed26da66134159f85b0894107c48bb57487e382d7f691677e775fc`, probe-worklist `7d4a2333137641d05f14f4687f7e2e3f1548abc16312c12bd12473c8ea4c3e5a` (size 3,713,555, unpublished per size policy), census-deltas-k11-415099-adoption.json `1717315d61f1703182eb7562915772cf558d31d7b1ee95bc44de8a199d7231f3`.

## Pre-registered measured deltas (BASE vs SCEN)

All values below were measured in the scratch premeasure (commit `c5708906`) at the pinned inputs and are pre-registered cell-by-cell; the measurer must confirm every one, fail-closed, before writing `output/census-deltas-k12-415100-adoption.json` (accepted 3-run pin `a27f2eff5a95a698aaf6873d5c7c95b05c5e9b3bab2c5bbbe4c5198c5b4a8105`).

1. Class-status census IDENTICAL (naive 0-flip; a LOSS row excludes nothing): unknown 34,334, excluded_now 186, free_now 39, excluded 390 on BOTH sides. EXPECTED_FLIPS = []. The adopted row's MEASURED owner union is [12264, 12267, 12268, 34880]: the serving class 12264 is already excluded_now at BASE (pre-excluded, win-hit by an earlier adopted child) and stays excluded_now; the three co-owners 12267, 12268, 34880 stay unknown on both sides.
2. Closure ladder: 796 -> 796 rows STAY; zero entries, zero exits; the serving class 12264 stays ladder rank 1 with unknown_now 30 -> 29 via its OWN row. Exactly ZERO rank churn (the FOURTH consecutive no-movement Part of the chain).
3. Off-ladder owner arithmetic: the three co-owners 12267, 12268, 34880 (all OUTSIDE the ladder on both sides) drop unknowns 96 -> 95, 103 -> 102 and 99 -> 98 via the SAME adopted row.
4. update8: resolved_among_baseline_requirement grows 305 -> 306 (415100 inserted into the sorted list at index 121, strictly between 415099 and 423887); resolved_count 305 -> 306; remaining_now 31,321 unchanged; win_hit_groups unchanged (same 40 entries); groups_free_now 131, total_groups 2,261, union_size_baseline 31,859 unchanged.
5. Worklist: 64,235 -> 64,234 (-1). The adopted position s5 415100 had exactly ONE probe row at BASE (probe_order 1 under serving class 12264, legal 78, class_unknown_now 30); it is removed at SCEN. The new first row is s5 415101, key 1152921504611042337:0, legal 87, serving class 12264, class_unknown_now 29 (second row s5 415102, key 1152921504615236641:0, legal 92).
6. Joint greedy union: 43,172 -> 43,171 (downward).
7. Per-root greedy: exactly ONE re-route, root 5 individual_greedy_union 2,862 -> 2,861; all 19 other roots byte-identical rows; free_now/uncovered identical on all 20 roots.
8. group_best_options_nonfree: 2,076 -> 2,076 UNCHANGED (a LOSS row frees no group option).
9. inputs: cache_rows 6,919 -> 6,920; cache_rows_in_universe 1,075 -> 1,076; cache_verdicts WIN 234 unchanged, LOSS 6,685 -> 6,686; known_universe_indices 1,098 -> 1,099; graph_counts unchanged.
10. WIN/LOSS conflict: none; SCEN cache == BASE cache + exactly the one increment row (G6 hand-merge already audited x3 at adoption; the measurer re-verifies the three published merge audits).

## Kit plan (published with this declaration)

- `reaudit/scripts/refresh-adoption-k12-415100.py` (sha `bb2e93c9...`): 3-region byte-clone of the published k11 reaudit refresh; run x3 fresh, all three output sets byte-identical to the scratch shas above.
- `scripts/measurer-adoption-k12-415100.py` (sha `8faa5433c8826ff11ab7c8e59a61c3e09f9296d6a8c522f4fdd1b374563b6b7f`): structural descendant of the published k11 measurer (`9a2bf11ff06787eb43050b809771aea8146c7bfa19413af370ad7bc378889a42`, kit commit `2c261504`), same fail-closed structure, adapted constants and the expected values above, with the G6 hand-merge amendment (the three merge audits re-verified in place of the non-reconstructible pinned merger) and the LOSS-row internal tamper battery re-based (tamper 1 flips the adopted LOSS row to WIN and must win-hit ALL FOUR measured owner classes [12264, 12267, 12268, 34880] - census unknown 34,331 / excluded_now 189 exactly; tamper 2 restores the BASE census; tamper 3 reproduces the SCEN census; tamper 4 breaks the sha gate). Run x3, all three census outputs byte-identical.
- `scripts/battery-external-k12-415100.py` (sha `808d37acff5eea1dc59dba95264173dc9ff6593e520b5d61b618dc6be81eee86`): external tamper battery MT1 (SCEN verdict flip LOSS -> WIN), MT2 (BASE closure byte-tamper), MT3 (adoption-manifest nodes tamper), MT4 (SCEN worklist row deletion) 4/4 fail-closed + clean control PASS (census byte-identical to the accepted pin); stdout log published as output/tamper-battery-stdout.log (`e74f47ddf653b811927aaeb01ed38771a974b731b1a6967404039cba161743d5`).
- Kit publishes: DECLARATION.md, README.md, MANIFEST-sha256.txt, reaudit/scripts/refresh-adoption-k12-415100.py, reaudit/output/{refresh-summary.json, closure-classes.csv, per-root-coverage.csv} (probe-worklist.csv UNPUBLISHED per size policy, pinned by sha), scripts/{measurer, battery-external}, output/{census-deltas-k12-415100-adoption.json, tamper-battery-stdout.log}.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed. The standard 11x11 empty board: UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every closure class (12264, 12267, 12268, 34880 included): UNKNOWN. Nodes and wall_s are bookkeeping. This lane runs without access to the user's computer (scheduled task); publication is via the GitHub API only.
