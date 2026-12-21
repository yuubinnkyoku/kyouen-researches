# claim: n7-all-maximal-20261221 (1800z) — OPEN

- **status**: OPEN
- **target**: Complete enumeration of ALL maximal safe sets on standard 7×7 (q=4, complete-call normal play), specifically closing the last two missing rows `k=10` and `k=11` (while reproducing `k=7,8,9,12,13,14` and total safe subsets `N_0..N_14` = 179,810,350), plus complete `ρ`, `minb`, `τ`, `b`, and guard (`G`) structure census across all 8 non-empty rows `k=7..14` (closing the `7x7 sizes 10-11` coverage gap in `K0328`).
- **K number**: tentative `K2793` (`K2792` is staked by `2026-12-21-1710z-restladder2-claim.md`; will re-check `origin/main` immediately before publishing).
- **disjointness**: Checked `research/claims/2026-12-21-*.md` and `origin/main` (`c0788eb46`). Active lanes are `restladder2` (`Lambda_10..Lambda_18` / `e24`) and long-lane `n11` u59 batteries (`28003`, `29892`, `30208`). No active claim touches 7×7 maximal-safe rows or `K0328`/`K1917`/`K1919`/`K1926`.
- **plan**:
  1. C++20 `uint64_t` bitboard full ascending DFS (no symmetry prefix pruning) over all 179,810,350 safe subsets of `B_7`, extracting exact canonical D4 orbits for every row `k=0..14` and exact `ρ/minb/τ/b/G` census.
  2. Independent Rust enumerator (separate codebase, separate geometry / canonicalization) cross-checking `n=3..7` layer totals, maximal counts, orbit counts, orbit-size histograms, order-independent canonical-set SHA-256 digests, and exact `ρ/minb/τ/b/G` aggregates.
  3. Independent Python catalog-free integer-determinant verifier checking `n=3..6` regressions, `n=7` published rows (`k=7,8,9,12,13,14`), and all extreme/witness orbits (`ρ≥2`, `max τ`, `max b`, `minb≥3`, guard exceptions) of `k=10,11`.
  4. Publish `K2793` (or next free K), update `K0328` coverage gap, write session log, close claim, run `tools/knowledge/check.py`, tests, `build.py`, and push incrementally.
