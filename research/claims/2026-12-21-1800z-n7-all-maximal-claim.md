# claim: n7-all-maximal-20261221 (1800z) — CLOSED

- **status**: CLOSED (published as `K2793`, commits `78d2d5545`, `c39895d14`, `c41afd815`, closing the `7x7 sizes 10-11` coverage gap in `K0328`)
- **target**: Complete enumeration of ALL maximal safe sets on standard 7×7 (q=4, complete-call normal play), specifically closing the last two missing rows `k=10` and `k=11` (while reproducing `k=7,8,9,12,13,14` and total safe subsets `N_0..N_14` = 179,810,350), plus complete `ρ`, `minb`, `τ`, `b`, and guard (`G`) structure census across all 8 non-empty rows `k=7..14` (closing the `7x7 sizes 10-11` coverage gap in `K0328`).
- **K number**: `K2793` (published; `K2792` remained untouched for `restladder2`).
- **disjointness**: Checked `research/claims/2026-12-21-*.md` and `origin/main` (`c0788eb46`). Active lanes are `restladder2` (`Lambda_10..Lambda_18` / `e24`) and long-lane `n11` u59 batteries (`28003`, `29892`, `30208`). No active claim touches 7×7 maximal-safe rows or `K0328`/`K1917`/`K1919`/`K1926`.
- **results**:
  - `k=10`: `593,210` orbits (`4,745,296` configs), all `ρ=1`, `minb={1:591850, 2:1360}`, `max_tau=4`, `max_b=11`.
  - `k=11`: `266,479` orbits (`2,131,684` configs), `ρ={1:266426, 2:53}` (`412` configs, `0.0199%`), `minb={1:251655, 2:14810, 3:14}`, `max_tau=4`, `max_b=12`, hard `(disjoint: 1896, intersecting: 118)`.
  - Total 7×7 (`k=7..14`): `1,044,780` orbits (`8,357,312` configs), `ρ=1: 1,044,182`, `ρ=2: 598`, `ρ≥3: 0`.
  - Verified independently across C++20, Rust (bit-for-bit SplitMix64 XOR/SUM digest & aggregate match on `n=6,7`), and Python bigint 4×4 determinants (606 unique witness configs, 768 checks ALL PASS).
