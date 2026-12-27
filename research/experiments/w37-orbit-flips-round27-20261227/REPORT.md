# Round27 report: component-flip census on sampled full known Sp orbit transports

Task **task-124**; scope **scratch-only** (`scratch/orbit-flips-round27/`), no commits, no tracked edits. All 12.75 MB of artifacts are new under this directory.

## 1. Result in one paragraph

Round26 proved that every signed difference between two of the literal 10080 B-fixed known masks is connected (K3522). A natural loophole was that the full known Sp orbit contains many covers that are not fixed by the chosen pseudo-involution `B` (e.g. the `k=82` transport in round24), and their pairwise differences might split into proper balanced components whose flip produces a cover outside the literal census. We closed that loophole **for a large sample**: 39,000 explicit known-orbit covers `s=g(K)` were generated and verified, 26,000 pairs were decomposed with C++ bitsets, and an independent Python verifier reproduced every count. **All 26,000 pairs have nc=1 under both all-support and cross-sign adjacency. There are zero disconnected pairs, zero proper components, zero candidate flips, zero walk-resistant candidates.** 38,993 of 39,000 sampled covers are non-B-fixed and outside literal `known10080`; hence the census is genuinely extended to non-B-fixed transports, yet the component-flip route stays negative. Whole-support B-instability is common (25,997 pairs) but irrelevant to novelty: flipping the whole support literally yields the known partner.

## 2. Objects and the extension beyond K3522

* `known10080` = literal B-fixed census from tracked `w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json` (normalizer transports of old1428; all fixed by tracked pseudo-involution `B`).
* `known1428` = tracked pool `B` (`w37-m2-hybrids-round13-20261226/among186/pools.json.gz`), 1428 B-fixed covers inner to `known10080`, used as spwalk target in round19/24.
* The full known Sp orbit is `Sp(4,7)·K` for any `K∈known10080`; it is much larger than the B-fixed census. A cover `s=g(K)` with `g` a product of tracked symplectic transvections is proven in that orbit by construction. It is generally **not** B-fixed and **not** in literal `known10080`.
* Round26 scanned pairs inside literal `known10080`; here every pair contains at least one non-B-fixed transport except for 7 incidental literal hits among sampled covers, and schemes B/D pair literal masks with transports.

## 3. Tracked input verification (`src/build_assets.py`)

All tracked inputs were read-only and cross-checked; results in [out/asset_check.json](out/asset_check.json).

| item | check / value |
|---|---|
| geometry `N.npy`, `H.npy` from tracked round24 `out/` | 400×400; rebuilt independently with tracked `wplane.build(7)` gives identical 400 lines × 8 points; `N^T N - 8I = H`, `H` symmetric loopless binary, each line/point degree 8 |
| `S_known.npy` vs `orbit_closure.json["mask_hex"]` | 10080 masks; all distinct; all popcount100; all loads `{2:400}`; rows equal `S_known.npy` one-by-one; all B-fixed under `line_perm_B.npy` |
| `line_perm_B.npy` | involution on 400 lines; 8 fixed lines `[180,186,223,241,272,290,327,333]` matching round24 report |
| `pools.json.gz` key B | 1428 distinct covers, subset of `known10080`, all B-fixed; dumped/verified against tracked `known1428_hex.txt` SHA256 `ebfdd531...2594b` and tracked prep meta |
| tracked `transvections.bin` | SHA256 `864964c94b0e574b616f2f30a38a2efd46e6e2f4c83568874ebf8989300417b1` matches tracked `prep_meta.json` and round26 expected hash; 2400×400 little-endian uint16; all 2400 rows permutations of 0..399 |
| transvection matrices | all 2400 saved `transvection_mats.npy` are symplectic mod7: `M^T J M = J` |
| transvection action on geometry | all 2400 line permutations preserve `H` adjacency: `H[P_r][:,P_r]=H`; hence they are collineations of the line-intersection geometry and map isotropic line sets preserving incidence/loads |
| derived scratch binaries | `H400.bin`, `N400.bin`, `line_perm_B.bin`, `known10080.u64.bin`, `transvections.bin`, `known1428_hex.txt`; hashes recorded in asset check and results.json |

## 4. Explicit known-orbit cover generation (`src/gen_covers.py`)

Seed `270127`; numpy PCG64 (`default_rng`). For each cover: draw `K` uniformly from the 10080 tracked masks, draw `L`, draw `L` independent indices uniform over 2400 transvections, and apply them in order to the 100 lines of `K`: `cur = P[r_L] ... P[r_1](K)`. Saved as 7-word uint64 masks (`out/orbit_covers_main.u64.bin`) with per-cover meta (`out/orbit_covers_main_meta.tsv`) and per-cover validation (`out/orbit_covers_main_validation.tsv`).

| role | covers | walk length | B-fixed hits | literal known10080 hits |
|---|---|---|---|---|
| A_s / A_t | 20,000 | `L~U{20..100}` each, independent | 4 | 4 |
| B_t | 10,000 | `L~U{20..100}` | 1 | 1 |
| C_s / C_t | 6,000 | `Lg~U{20..100}`, `t` also short `h~U{1..6}` | 0 | 0 |
| D_t | 3,000 | short `h~U{1..6}` | 2 | 2 |
| **total** | **39,000** | | **7** | **7** |

Direct validation, independently repeated by `src/verify.py` using point masks from `N400.bin`:

* all 39,000 masks have popcount 100; all 400 point loads are exactly 2 for every cover (15,600,000 point-load entries, no exception);
* 38,996 distinct masks among 39,000 occurrences (4 repeated occurrences); 38,989 distinct non-literal masks; 7 distinct literal masks;
* **38,993 covers are non-B-fixed and outside literal `known10080`**; B-fixed count = 7 and literal count = 7, with the same 7 covers both B-fixed and literal;
* the 7 incidental literal hits (orbit cover id, role): 2364 A_s, 15817 A_t, 18453 A_t, 18635 A_t, 22795 B_t, 37157 D_t, 37963 D_t; their hex masks are in [results.json](results.json) under `covers_verified_independently.incidental_Bfixed_or_literal`. They arise because random/short symplectic products occasionally land back on a B-fixed census mask (e.g. transvections/combinations normalizing `B`); all are genuine known covers and introduce no issue. No sampled cover was B-fixed outside the literal set.

Generation wall time 38.7 s (includes Python-side load/B/literal validation).

## 5. Pair sample and decomposition (`src/flip_scan.c`)

26,000 pairs:

* **A (10,000)** independent random-orbit pairs `s=g1(K1)`, `t=g2(K2)`: independent `K`, independent random walk lengths `L~U{20..100}` and transvection sequences. This is the primary full-orbit random-pair sample requested.
* **B (10,000)** literal tracked B-fixed `K` vs random orbit `t=g(K')`, `L~U{20..100}`: requested B-fixed-vs-random sample.
* **C_same/C_diff (1,500+1,500)** targeted close pairs with shared random prefix `g`: `s=g(K1)`, `t=g(h(K2))`, where `K1=K2` (C_same) or independent (C_diff), `Lg~U{20..100}`, short `h~U{1..6}`.
* **D_same/D_diff (1,500+1,500)** targeted literal-vs-short-transport pairs: `s=K` literal, `t=h(K')` with `K'=K` (D_same) or independent (D_diff), `h~U{1..6}`.

For each pair the scanner forms `plus = t\s`, `minus = s\t`, `support = plus ∪ minus`, `overlap = |s∩t|`, checks `|support| = 2(100-overlap)` and equal sign counts. It computes connected components by bitset BFS on the induced support under:

1. **all-support** adjacency: two support lines adjacent if they share a point (`H`), regardless of sign;
2. **cross-sign** adjacency: adjacent only if they share a point and carry opposite signs.

For every component it counts plus/minus lines, checks exact signed balance `N d_C = 0` on all 400 points, and checks B-stability: with `lp=line_perm_B`, a component `C` is B-stable iff `lp(C)=C` (equivalently every line of `C` maps inside `C`; note for non-B-fixed `s,t`, `B` need not even preserve the whole support). Input covers `s,t` are independently load-checked for every pair. If `nc>1`, every proper component would be flipped from both `s` and `t`, the flipped covers validated for size100/loads2 and emitted. In this run that branch never executed; no invalid candidate exists.

Scan wall time **1.95 s** for 39,000 covers and 26,000 pairs; outputs `out/pair_summary_main.tsv`, `out/aggregates_main.txt`, `out/candidates_main.tsv` (header only). A preliminary pilot (seed 270127, tag `pilot`, 900 covers / 600 pairs: 200 A + 200 B + 50+50 C + 50+50 D) ran through the same pipeline first and also gave nc=1 for all 600 pairs and zero candidates (`out/*_pilot*`); main counts below exclude the pilot.

## 6. Exact counts and why no proper flip exists

Overall: **26,000 pairs, 26,000 with nc(all-support)=1, 26,000 with nc(cross-sign)=1, 26,000 with identical partitions, 0 with nc>1, 0 proper components, 0 candidates, 0 unbalanced components.** Whole-support flips: 25,997 B-unstable / 3 B-stable; every whole flip from `s` equals `t`, from `t` equals `s`, both verified loads2 for all 26,000 pairs.

| scheme | pairs | nc=1 | overlap min/mean/max | support min/max | whole B-stable / unstable |
|---|---|---|---|---|---|
| A | 10,000 | 10,000 | 8 / 25.0405 / 51 | 98 / 184 | 0 / 10,000 |
| B | 10,000 | 10,000 | 7 / 24.9987 / 48 | 104 / 186 | 1 / 9,999 |
| C_same | 1,500 | 1,500 | 6 / 23.4567 / 44 | 112 / 188 | 0 / 1,500 |
| C_diff | 1,500 | 1,500 | 9 / 25.0767 / 46 | 108 / 182 | 0 / 1,500 |
| D_same | 1,500 | 1,500 | 8 / 23.7080 / 50 | 100 / 184 | 0 / 1,500 |
| D_diff | 1,500 | 1,500 | 9 / 25.0180 / 50 | 100 / 182 | 2 / 1,498 |
| **total** | **26,000** | **26,000** | 6 / 24.8570 / 51 | 98 / 188 | **3 / 25,997** |

The three B-stable whole supports are pairs 12795 (B), 24157 (D_diff), 24963 (D_diff), and in each case both `s` and `t` are literal `known10080` masks; B-fixedness of both covers forces `B(supp)=supp`. Their difference is still connected (nc=1), a known B-fixed closest-type pair. All other 25,997 pairs have non-B-stable whole support; flipping the whole support from `s` still produces exactly `t` (the sampled known partner), not a new cover.

Structural reason for nc=1 and balance: at any point `p` where `d=t-s` is nonzero, `s` and `t` each have load 2, so the support lines through `p` have `m_p` plus and `m_p` minus lines, `m_p∈{1,2}`. In the all-support graph they are a clique; in the cross-sign graph they are a complete bipartite `K_{m_p,m_p}`; in both graphs they belong to one component. Summing `N d=0` over a component gives `N d_C=0`, i.e. every component is a balanced signed trade. With one component `C=supp`, `s XOR supp=t`, so the only flips yield the two sampled known covers. `cross_equal=26000` is an extra empirical confirmation that the two adjacency definitions induce the same partition here (as the K_{1,1}/K_{2,2} argument predicts on support).

## 7. Candidate testing / membership / Aut

* `candidates_main.tsv` contains only the header: zero candidate covers were produced by proper-component flips. Whole-support flips are not candidates; they are literally the sampled partner `t`/`s`, which is known orbit by construction and verified valid.
* Tracked `spwalk.exe` was compiled with `g++ -O3 -fopenmp` from tracked `w37-cegar-asym-round19-20261226/src/spwalk.c`; the tracked transvection table hash matched expected `864964...17b1`. It was **not invoked**, because the candidate list is empty (no walk-cap-exhausted event, no walk-resistant candidate).
* Literal census check of candidates: none to check.
* Graph Aut / trivial-stabilizer tests: none needed; no non-partner candidate exists.
* Therefore no "HUGE / walk-resistant / Aut1" alert condition was triggered.

## 8. Independent Python verification (`src/verify.py`)

A separate integer-bitset implementation (no call into `flip_scan.exe`) re-read the raw covers/assets and all outputs:

* re-read 39,000 orbit covers; independently recomputed popcount, all 400 point loads from point masks, B-fixedness via `line_perm_B.bin`, literal membership via `known10080.u64.bin`; matched `orbit_covers_main_validation.tsv` for every row;
* for every one of 26,000 pair specs independently rebuilt `plus/minus/support`, ran Python bitset BFS for all-support and cross-sign adjacency, computed component sizes, checked signed balance from point-line incidence, checked B-stability `B(C)=C`, and for every connected pair verified `s XOR support = t`, `t XOR support = s` and loads2 of both;
* compared every field of the C `pair_summary_main.tsv` (`overlap`, `support`, `nc`, `nc_cross`, `cross_equal`, `max_comp`, `sizes`, `whole_Bstable`, `nBstable`, `nnonstable`, `nbal_bad`, `proper_comps`, `cand_emitted`) with independent values: all matched;
* confirmed `candidates_main.tsv` header-only and `aggregates_main.txt` totals match independent per-scheme counts.

Result: `out/verify_summary.json` (`elapsed_s=36.46`, full 26,000 pairs + 39,000 covers), log `out/verify_main.log`, all checks PASS.

## 9. Limits and honest scope

* **Sampled, not exhaustive.** 26,000 pairs from 39,000 covers; random `g` are products of `L~U{20..100}` uniformly chosen transvections (and short `h~U{1..6}` in targeted strata). This is not proven uniform on `Sp(4,7)`, and does not enumerate the full orbit or all of its pairs. It extends K3522 empirically from literal B-fixed 10080 to non-B-fixed known-orbit transports in the sampled range only.
* **Every sampled cover is a known-orbit image by construction**, so no claim of a new orbit/cover is made; the finding is a negative for the proposed route (component flips after transport), not a classification of arbitrary 2-covers.
* **Connected incidence/cross-sign support is not all balanced sub-trades.** A conformal balanced sub-trade not aligned with incidence components is not excluded by nc=1; that remains a different optimisation (as in K3522). The result does not touch m=4 covers, splittability, Y0 extension, or arbitrary covers outside the sampled orbit.
* **Whole-support B-instability is common** (25,997 pairs) but produces no novelty because the whole flip is the known partner; only a proper component could yield a different cover, and there are none in the sample.
* No timeouts, no capped walks, no inconclusive solver statuses: the C scan and Python verify completed on every sampled pair. `spwalk`/Aut were not triggered because candidate list is empty.
* All tests are exact finite computations on the listed masks/assets; no floating-point classification decisions (mean overlaps are display-only).

## 10. Reproduction and file manifest

From repository root (PowerShell):

```powershell
python scratch/orbit-flips-round27/src/build_assets.py
g++ -O3 -march=native -o scratch/orbit-flips-round27/src/flip_scan.exe scratch/orbit-flips-round27/src/flip_scan.c
g++ -O3 -fopenmp -o scratch/orbit-flips-round27/src/spwalk.exe research/experiments/w37-cegar-asym-round19-20261226/src/spwalk.c
python scratch/orbit-flips-round27/src/gen_covers.py --nA 10000 --nB 10000 --nC 3000 --nD 3000 --seed 270127 --tag main
$o='scratch/orbit-flips-round27/out'
.\scratch\orbit-flips-round27\src\flip_scan.exe $o "$o/orbit_covers_main.u64.bin" "$o/orbit_covers_main_meta.tsv" "$o/pair_specs_main.tsv" main
python scratch/orbit-flips-round27/src/verify.py
python scratch/orbit-flips-round27/src/summarize.py
```

Files: `README.md`, `REPORT.md`, `results.json`; sources `src/{build_assets.py,gen_covers.py,flip_scan.c,flip_scan.exe,spwalk.exe,verify.py,summarize.py}`; outputs `out/{asset_check.json,gen_summary_main.json,gen_main.log,orbit_covers_main.u64.bin,orbit_covers_main_meta.tsv,orbit_covers_main_validation.tsv,pair_specs_main.tsv,pair_summary_main.tsv,candidates_main.tsv,aggregates_main.txt,flip_scan_main.stdout,flip_scan_main.err,verify_summary.json,verify_main.log}` plus scratch binary assets listed in section 3. Total size 12.75 MB (<200 MB). No tracked file modified, no commit made.
