# n7-all-maximal-20261221: Complete 7×7 Maximal Safe Enumeration & Fault-Tolerance Census

Complete zero-pruning enumeration of ALL safe subsets and ALL maximal safe configurations on the standard 7×7 square board (`q=4`, collinear or cocircular forbidden 4-tuples, complete-call normal play), closing the last two missing rows (`k=10` and `k=11`) of the 7×7 maximal-safe distribution and the `7x7 sizes 10-11` coverage gap in `K0328`.

## Headline Results (7×7, `F_7 = 6,364`, total safe subsets `179,810,350`)

- **Total maximal safe configurations**: `1,044,780` D4 orbits = `8,357,312` configurations (`40,610,454` empty `(orbit, point)` pairs).
- **Newly closed rows**:
  - `k=10`: **`593,210` orbits (`4,745,296` configs)** — the largest row on 7×7 (56.8% of all orbits, 3.66× `k=9`). All `593,210` orbits have `ρ = 1` (`minb`: `{1: 591,850, 2: 1,360}`; `max τ = 4`; `max b = 11`).
  - `k=11`: **`266,479` orbits (`2,131,684` configs)** — **`ρ = 2` first appears on 7×7 here**: `ρ` = `{1: 266,426, 2: 53}` (`412` configs, `0.0199%`, including 3 `C2_rot` orbits containing center point `24`). `minb`: `{1: 251,655, 2: 14,810, 3: 14}`; `max τ = 4`; `max b = 12`; hard points: `1,896` disjoint-pair + `118` intersecting-empty-intersection (exception family sizes `{3: 85, 4: 32, 5: 1}`, union sizes `{6: 88, 7: 30}`).
- **All 8 non-empty rows (`k=7..14`)**:
  - `ρ = 1`: `1,044,182` orbits (`8,352,548` configs)
  - `ρ = 2`: `598` orbits (`4,764` configs) — `k=11: 53`, `k=12: 472`, `k=13: 71`, `k=14: 2`
  - **`ρ ≥ 3`: `0` (absent across all 8,357,312 maximal safe configurations on 7×7)**
  - `C2_rot` (180° rotational symmetry): `232` orbits; **zero** reflection-symmetric or `C4` orbits (consistent with the elementary theorem `|S| ≥ 6 ⇒ Stab_{D4}(S) ⊆ {id, r180}`).
  - Guard intersection size `|G(p)|`: `{0: 25,705,055, 1: 8,446,530, 2: 0, 3: 6,458,869}` (`|G|=2` is identically 0 across all `40,610,454` pairs; `b==1 ⇔ |G|==3`, `τ==1 ⇔ |G|≥1`, `no-τ1 ⇔ ρ≥2` hold with 0 failures).

| `k` | Orbits | Configs | `C2_rot` | `ρ=1` (orb) | `ρ=2` (orb) | `ρ=2` (%) | `minb` (orb) | `max τ` | `max b` |
|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| 7 | 2 | 16 | 0 | 2 | 0 | 0.0000% | `{1:2}` | 2 | 4 |
| 8 | 3,722 | 29,752 | 6 | 3,722 | 0 | 0.0000% | `{1:3722}` | 3 | 7 |
| 9 | 162,015 | 1,295,820 | 75 | 162,015 | 0 | 0.0000% | `{1:162010, 2:5}` | 4 | 9 |
| **10** | **593,210** | **4,745,296** | **96** | **593,210** | **0** | **0.0000%** | `{1:591850, 2:1360}` | **4** | **11** |
| **11** | **266,479** | **2,131,684** | **37** | **266,426** | **53** | **0.0199%** | `{1:251655, 2:14810, 3:14}` | **4** | **12** |
| 12 | 19,106 | 152,776 | 18 | 18,634 | 472 | 2.4704% | `{1:12603, 2:6292, 3:211}` | 5 | 13 |
| 13 | 244 | 1,952 | 0 | 173 | 71 | 29.0984% | `{1:82, 2:114, 3:45, 4:3}` | 5 | 13 |
| 14 | 2 | 16 | 0 | 0 | 2 | 100.0000% | `{3:2}` | 4 | 10 |
| **Total** | **1,044,780** | **8,357,312** | **232** | **1,044,182** | **598** | **0.0572%** | `{1:1021924, 2:22581, 3:272, 4:3}` | **5** | **13** |

## Exact Agreement with Published Rows

All previously published values are reproduced exactly:
- `K0005`: `F_7 = 6,364`, total safe subsets `179,810,350`, plus `n=2..6` baselines (`15, 298, 5811, 151394, 5081289`) and `K0030` maximal distributions.
- `K0031`/`K1917` (`k=7`): `2` orbits, `16` configs, `ρ={1:2}`, `minb={1:2}`.
- `K1907`/`K1917` (`k=8`): `3,722` orbits, `29,752` configs, `ρ={1:3722}`, `minb={1:3722}`.
- `K1919`/`K1917` (`k=9`): `162,015` orbits, `1,295,820` configs, `ρ={1:162015}`, `minb={1:162010, 2:5}`.
- `K1926` (`k=12`): `19,106` orbits, `152,776` configs, `ρ={1:18634, 2:472}`, `minb={1:12603, 2:6292, 3:211}`, `τ={1:72374, 2:339478, 3:274249, 4:20800, 5:21}`, `|G|={0:634548, 1:51252, 2:0, 3:21122}`, `hard=(16934, 530)`, `exc_fam={3:394, 4:122, 5:14}`, `exc_union={6:404, 7:126}`.
- `K1924` (`k=13`): `244` orbits, `1,952` configs, `ρ={1:173, 2:71}`, `minb={1:82, 2:114, 3:45, 4:3}`, `τ max=5` (8 points), `b max=13` (1 point), `hard=(2532, 24)`.
- `K1923` (`k=14`): `2` orbits, `16` configs, `ρ={2:2}`, `minb={3:2}`, `τ={2:7, 3:33, 4:30}`, `max b=10`.

## Independent Verification Stack (3 separate implementations)

1. **C++20 primary (`enum_n7_maximal.cpp`, `rho_analyze.cpp`)**: `3×3` reduced determinant, `adj_mask + fourth_mask` packed triple table, zero-pruning ascending DFS (`5.43 s` for all of 7×7 on 4 threads; `2.63 s` for all `ρ/minb/τ/b/G` rows).
2. **Rust independent (`verify_n7.rs`)**: zero shared code; `i128` `4×4` cofactor determinant, `pair_triples_asc` / `quads_by_pair` geometry lists, independent D4 coordinate maps, independent hitting-set solver (`18.98 s` for all of 7×7 enum + full `ρ` analysis on 4 threads). Matches C++ bit-for-bit on every count, histogram, and order-independent SplitMix64 XOR/SUM canonical orbit digest on both `n=6` and `n=7`.
3. **Python catalog-free witness & cross-check (`verify_witnesses.py`)**: direct `itertools.combinations` + recursive bigint `4×4` determinant with zero bitboards or precomputed tables; validates C++/Rust field-by-field exact equality, accounting invariants, published baselines, and extreme/witness configurations. Log saved in `output/verify_witnesses.log`.

## Reproduce

```sh
g++ -O3 -std=c++20 -march=native -pthread -Wall -Wextra -Werror enum_n7_maximal.cpp -o enum_n7_maximal
g++ -O3 -std=c++20 -march=native -pthread -Wall -Wextra -Werror rho_analyze.cpp -o rho_analyze
rustc -O -C target-cpu=native verify_n7.rs -o verify_n7

./enum_n7_maximal 7 output_n7_tmp 4
for k in 7 8 9 10 11 12 13 14; do
  ./rho_analyze 7 $k output_n7_tmp/orbits_n7_k${k}.bin output/rho_n7_k${k}.json 4
done
./verify_n7 6 output/rust_verify_n6.json 4
./verify_n7 7 output/rust_verify_n7.json 4
python3 verify_witnesses.py
```

Raw per-orbit binary files (`~8 MB`) are regenerated deterministically and intentionally omitted from Git; canonical SplitMix64 XOR/SUM digests and summary/witness JSONs are committed under `output/` and pinned in `MANIFEST-sha256.txt`.
