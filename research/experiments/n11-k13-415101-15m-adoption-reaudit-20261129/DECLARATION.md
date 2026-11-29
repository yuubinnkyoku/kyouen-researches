# Declaration: n11 k13 415101 15M canonical LOSS-row adoption reaudit (publish-then-execute)

Head pin: this declaration is published at repo main HEAD `b6dfd24d1ee2f298732ae120472409e7559626cd` (completion log of the k13 415101 15M canonical LOSS-row adoption). It pre-registers the full structure and every expected measured delta of the reaudit Part `n11-k13-415101-15m-adoption-reaudit-20261129`.

## Scope and standing anchors

- BASE side: the published k12 415100 15M adoption-reaudit kit (commit `5b6307d9`), i.e. the standing head of record `ad76f55218f8556f56f972fa568e983cd51dc35543295d6e9f467d51e1a27864` (merged-exact-s5-chain-plus-k12-415100-15m-20261129.cache, 6,920 rows WIN 234 / LOSS 6,686) and its reaudit outputs (summary `d1a7772f`, closure `f09bedb8`, per-root `aab5113f`, worklist `ac11dc55` unpublished per size policy, census json `a27f2eff`).
- SCEN side: the new head of record `a53b5863975bca1a0704d0f02852ba8fd3ab14fa0839ea3732534b4308fbd939` (merged-exact-s5-chain-plus-k13-415101-15m-20261129.cache, 6,921 rows WIN 234 / LOSS 6,687), adopted by the published k13 adoption kit (declaration `11be4796`, kit commits `eee95d36` + `601f73f6` + `0362ef27`, completion log `b6dfd24d`).
- The adopted row is exactly one LOSS increment row `s5verdict,1152921504611042337,0,5,2,3565863` (s5 index 415101, serving class 12264, the FIFTH consecutive worklist-head LOSS row of the chain), increment sha `5388a8283a4df2236ccab0d68885ace35daf5425da567faf5bb392d927372bca`, adoption manifest sha `f053c96787eec63dc060a37436c816eca43aaf63e815132d08dc54c31ffe75e4` (schema n11-k13-415101-15m-loss-adoption-manifest-v1, expected_merged_sha256 a53b5863).
- G6 hand-merge AMENDMENT (inherited from the adoption kit): the pinned merger s5_union_merge.py (sha256 90711961...) is NOT republished in main and is not reconstructible in this environment; the measurer instead re-verifies the adoption kit's three published hand-merge audits (`caa5ba82` / `aab4493d` / `1eaafdda`, each base ad76f552 + increment 5388a828 -> out a53b5863, rows 6,921 -> 6,921).
- Fail-closed pins re-verified before any census is written: dependency graph `54f9c3643eeba139ea5e8d3dabb1db9744d19f00f3cf024bbf192ec0d408c00b`, update8 repaired joint plan `b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719`, evidence policy `78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2`, quarantine `81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9`, independent board source `954d3a104c1723ebb15b8c9bae63a4494f07f9eb73446a6d067c4fd6a4ba189f`.

## Owner union (graph-measured, no erratum this Part)

The graph-level owner union of s5 415101 is **[12264, 12275, 12276, 34702]** - graph-measured fresh at the premeasure (commit `548d959f`) and RE-MEASURED here at the frozen graph (54f9c364) by the measurer, CONFIRMING the adoption kit README/declaration wording. No erratum is needed this Part.

## Scratch disclosure (k09/k10/k11-precedent pattern)

The SCEN-side refresh was executed locally in scratch BEFORE this declaration was drafted (the published premeasure kit 548d959f script `refresh-premeasure-k13-415101.py` already measured the same SCEN cache byte-identically: summary `0958b404`, closure `bdfd369c`, per-root `375f7f7a`, worklist `aec7ffed`). The reaudit refresh script `reaudit/scripts/refresh-adoption-k13-415101.py` (sha `ab589b354bdf02ea094ee745b4339c60cfb48555f87f5e5a2864a014164be97a`) is a 3-region byte-clone of the published k13 premeasure refresh (docstring, CACHE path, expected cache sha; base script sha `73b8928e86848011af19e76c9aed456c10924553c54bf9c17c9615c992ae77b9`). Scratch output shas (3 runs, all byte-identical), to be byte-reproduced by the published kit's fresh refresh runs:

- closure-classes.csv `bdfd369c9900d6b0a2f81353208420f51fd468369152bb026ba97e6875340fa0` (byte-identical to the premeasure SCEN closure)
- per-root-coverage.csv `375f7f7ad01265b5e9ccd862c8c935769278b95f92b42d71be678004b387371c` (byte-identical to the premeasure SCEN per-root)
- refresh-summary.json `f89f3591c764821b5a3f07f4432cd53085983597fcfe08f877bb72bde7facc7d` (differs from the premeasure summary 0958b404 in EXACTLY the one cache-path field)
- probe-worklist.csv `aec7ffedb9b8240cd29c5a971379ebbb427c035725a4b203963b1747ca9f6420`, size 3,713,449 bytes (unpublished in the kit per the size policy; pinned by sha and re-derived byte-identically by each fresh run)

BASE-side reaudit output shas (byte-reproduced locally from the published k12 reaudit kit and re-pinned here): refresh-summary `d1a7772f856ba31f81290e26683f275029a032e04390e0fd7c9cd45e9c4aae1d`, closure-classes `f09bedb8078bd4e46b75c63d59502b091beaab661ea46887aaef52c94432e526`, per-root-coverage `aab5113ffc73033f47299482be5dd133b59a6f803d8ec8a461023b34951f4a2d`, probe-worklist `ac11dc554b477464a3b2a2a6b7c327d3490e7cbeb4f0698d0ba35d3c668c7cec` (size 3,713,502, unpublished per size policy), census-deltas-k12-415100-adoption.json `a27f2eff5a95a698aaf6873d5c7c95b05c5e9b3bab2c5bbbe4c5198c5b4a8105`.

## Pre-registered measured deltas (BASE vs SCEN)

All values below were measured in the scratch premeasure (commit `548d959f`) at the pinned inputs and are pre-registered cell-by-cell; the measurer must confirm every one, fail-closed, before writing `output/census-deltas-k13-415101-adoption.json` (accepted 3-run pin `72e65bf9549d26f9edbf4afe47534adc8503a49be021f2018c8e785936961566`).

1. Class-status census IDENTICAL (naive 0-flip; a LOSS row excludes nothing): unknown 34,334, excluded_now 186, free_now 39, excluded 390 on BOTH sides. EXPECTED_FLIPS = []. The adopted row's MEASURED owner union is [12264, 12275, 12276, 34702]: the serving class 12264 is already excluded_now at BASE (pre-excluded, win-hit by an earlier adopted child) and stays excluded_now; the three co-owners 12275, 12276, 34702 stay unknown on both sides.
2. Closure ladder: 796 -> 796 rows STAY; zero entries, zero exits; the serving class 12264 stays ladder rank 1 with unknown_now 29 -> 28 via its OWN row. Exactly ZERO rank churn (the FIFTH consecutive no-movement Part of the chain).
3. Off-ladder owner arithmetic: the three co-owners 12275, 12276, 34702 (all OUTSIDE the ladder on both sides) drop unknowns 107 -> 106, 111 -> 110 and 107 -> 106 via the SAME adopted row.
4. update8: resolved_among_baseline_requirement grows 306 -> 307 (415101 inserted into the sorted list at index 122, strictly between 415100 and 415102; baseline position 12020); resolved_count 306 -> 307; remaining_now 31,321 unchanged; win_hit_groups unchanged (same 40 entries); groups_free_now 131, total_groups 2,261, union_size_baseline 31,859 unchanged.
5. Worklist: 64,234 -> 64,233 (-1). The adopted position s5 415101 had exactly ONE probe row at BASE (probe_order 1 under serving class 12264, legal 87, class_unknown_now 29); it is removed at SCEN. The new first row is s5 415102, key 1152921504615236641:0, legal 92, serving class 12264, class_unknown_now 28 (second row s5 415103, key 1152921504623625249:0, legal 78).
6. Joint greedy union: 43,171 -> 43,170 (downward).
7. Per-root greedy: exactly ONE re-route, root 5 individual_greedy_union 2,861 -> 2,860; all 19 other roots byte-identical rows; free_now/uncovered identical on all 20 roots.
8. group_best_options_nonfree: 2,076 -> 2,076 UNCHANGED (a LOSS row frees no group option).
9. inputs: cache_rows 6,920 -> 6,921; cache_rows_in_universe 1,076 -> 1,077; cache_verdicts WIN 234 unchanged, LOSS 6,686 -> 6,687; known_universe_indices 1,099 -> 1,100; graph_counts unchanged.
10. WIN/LOSS conflict: none; SCEN cache == BASE cache + exactly the one increment row (G6 hand-merge already audited x3 at adoption; the measurer re-verifies the three published merge audits).

## Kit plan (published with this declaration)

- `reaudit/scripts/refresh-adoption-k13-415101.py` (sha `ab589b35...`): 3-region byte-clone of the published k13 premeasure refresh; run x3 fresh, all three output sets byte-identical to the scratch shas above.
- `scripts/measurer-adoption-k13-415101.py` (sha `68a0ebf292a525e5b6004a34dfc8a054554ff2ecf688d63cc2d13043ef99f63f`): structural descendant of the published k12 measurer (`8faa5433c8826ff11ab7c8e59a61c3e09f9296d6a8c522f4fdd1b374563b6b7f`, kit commit `5b6307d9`), same fail-closed structure, adapted constants and the expected values above, with the G6 hand-merge amendment (the three merge audits re-verified in place of the non-reconstructible pinned merger) and the LOSS-row internal tamper battery re-based (tamper 1 flips the adopted LOSS row to WIN and must win-hit ALL FOUR measured owner classes [12264, 12275, 12276, 34702] - census unknown 34,331 / excluded_now 189 exactly; tamper 2 restores the BASE census; tamper 3 reproduces the SCEN census; tamper 4 breaks the sha gate). Run x3, all three census outputs byte-identical.
- `scripts/battery-external-k13-415101.py` (sha `e7ef0a0502ed8dd78b8683b01f9fe25f3e23a02caf63a5de03e18e242cb99944`): external tamper battery MT1 (SCEN verdict flip LOSS -> WIN), MT2 (BASE closure byte-tamper), MT3 (adoption-manifest nodes tamper), MT4 (SCEN worklist row deletion) 4/4 fail-closed + clean control PASS (census byte-identical to the accepted pin); stdout log published as output/tamper-battery-stdout.log.
- Kit publishes: DECLARATION.md, README.md, MANIFEST-sha256.txt, reaudit/scripts/refresh-adoption-k13-415101.py, reaudit/output/{refresh-summary.json, closure-classes.csv, per-root-coverage.csv} (probe-worklist.csv UNPUBLISHED per size policy, pinned by sha), scripts/{measurer, battery-external}, output/{census-deltas-k13-415101-adoption.json, tamper-battery-stdout.log}.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed. The standard 11x11 empty board: UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every closure class (12264, 12275, 12276, 34702 included): UNKNOWN. Nodes and wall_s are bookkeeping. This lane runs without access to the user's computer (scheduled task); publication is via the GitHub API only.
