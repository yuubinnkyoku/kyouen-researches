# orbit-flips-round27 (task-124; scratch only, no tracked edits, no commits)

Round27: extend the round26 closest-cover component-flip negative beyond the literal B-fixed `known10080` census to **non-B-fixed known Sp-orbit transports**. All new files are under `scratch/orbit-flips-round27/` (12.75 MB total).

## Headline

**Negative on the sampled full known orbit.** We generated **39,000 explicit known-orbit 2-covers** `s = g(K)` (`K` uniform tracked B-fixed `known10080`; `g` random product of tracked symplectic transvections), independently re-verified all of them as size100 with point loads `{2:400}`, and decomposed the signed difference of **26,000 pairs**:

* **26,000 / 26,000 pairs have a single connected support** under the all-support line-intersection graph.
* **26,000 / 26,000 pairs also have a single connected support** under the finer cross-sign-only graph; the two component partitions agree on every pair (`cross_equal=26000`).
* Therefore **no proper component exists**, **zero candidate flips are emitted**, and **no new explicit cover / no walk-resistant candidate** arises from this route. The whole-support flip from `s` is literally the sampled partner `t` (and vice versa); both are known-orbit covers, and its 2-cover validity was checked for all 26,000 pairs.
* **38,993 / 39,000 sampled covers are non-B-fixed and outside literal `known10080`**; the remaining 7 are incidental hits that are both B-fixed and literally in `known10080` (all 7 listed in [results.json](results.json)).
* Whole-support B-stability fails for 25,997 pairs; the 3 B-stable whole supports are exactly the 3 pairs whose both covers landed in literal `known10080`. Whole-support B-instability is real here, but flipping the whole support only returns the known partner, never a new cover.
* `spwalk` was compiled from tracked `w37-cegar-asym-round19-20261226/src/spwalk.c` and the tracked transvection-table hash matched, but it was **not invoked** because the candidate list is empty. No Aut run was needed.

## Sample design

Seed `270127`, `src/gen_covers.py --nA 10000 --nB 10000 --nC 3000 --nD 3000`. Each `g` is an ordered product of `L~Uniform{20..100}` uniformly random rows of the tracked 2400×400 transvection permutation table; the short `h` in targeted strata has `Lh~Uniform{1..6}`.

| scheme | pairs | pair definition |
|---|---|---|
| A | 10,000 | independent random orbit covers `s=g1(K1)`, `t=g2(K2)` |
| B | 10,000 | literal B-fixed `K` (uniform `known10080`, tracked mask) vs random orbit `t=g(K')` |
| C_same | 1,500 | targeted close pairs: shared random prefix `g`, `s=g(K)`, `t=g(h(K))` |
| C_diff | 1,500 | targeted close pairs: shared random prefix `g`, `s=g(K1)`, `t=g(h(K2))`, independent `K1,K2` |
| D_same | 1,500 | targeted: literal `K` vs short transport `t=h(K)` |
| D_diff | 1,500 | targeted: literal `K` vs short transport `t=h(K')`, independent `K'` |
| **total** | **26,000** | |

A preliminary pilot (`--tag pilot`, seed 270127: 900 covers / 600 pairs = 200 A + 200 B + 50+50 C + 50+50 D) was run first through the same pipeline and likewise gave nc=1 for all 600 pairs, zero candidates; its outputs are the `out/*_pilot*` files (kept as pipeline-test evidence; not included in the main counts below).

## Exact counts

| quantity | value |
|---|---|
| sampled orbit covers `s=g(K)` | 39,000 (38,996 distinct masks; 7 literal `known10080`, 38,989 distinct non-literal) |
| all sampled covers size100 / loads `{2:400}` | **39,000 / 39,000** (15,600,000 point loads all =2) |
| non-B-fixed sampled covers | **38,993 / 39,000** (B-fixed = 7, all 7 literally in `known10080`) |
| outside literal `known10080` | **38,993 / 39,000** |
| pairs scanned | **26,000** |
| nc(all-support) = 1 / >1 | **26,000 / 0** |
| nc(cross-sign) = 1 / >1 | **26,000 / 0** |
| cross-sign partition equals all-support partition | **26,000 / 26,000** |
| pairs with unbalanced component | **0** |
| pairs with a proper component | **0** |
| proper components (total) | **0** |
| candidate flips emitted / valid / invalid | **0 / 0 / 0** |
| whole-support B-stable / B-unstable (nc=1) | **3 / 25,997** |
| whole-support flip identity `s XOR supp = t`, `t XOR supp = s`, both loads2 | **26,000 / 26,000** |

Per-scheme counts (overlap = `|s∩t|`, support `= 2*(100-overlap)`):

| scheme | pairs | nc=1 (both graphs) | overlap min / mean / max | support size min..max | whole B-stable |
|---|---|---|---|---|---|
| A | 10,000 | 10,000 | 8 / 25.0405 / 51 | 98..184 | 0 |
| B | 10,000 | 10,000 | 7 / 24.9987 / 48 | 104..186 | 1 |
| C_same | 1,500 | 1,500 | 6 / 23.4567 / 44 | 112..188 | 0 |
| C_diff | 1,500 | 1,500 | 9 / 25.0767 / 46 | 108..182 | 0 |
| D_same | 1,500 | 1,500 | 8 / 23.7080 / 50 | 100..184 | 0 |
| D_diff | 1,500 | 1,500 | 9 / 25.0180 / 50 | 100..182 | 2 |
| **all** | **26,000** | **26,000** | 6 / 24.8570 / 51 | 98..188 | 3 |

Full overlap/support histograms are in [out/aggregates_main.txt](out/aggregates_main.txt).

## Why a single component yields no flip

For `d = t - s` (`+1` on `P=t\\s`, `-1` on `M=s\\t`), both covers have load2 at each point. At a point where `d` is nonzero, the support lines through it split into `m_p` plus and `m_p` minus lines with `m_p ∈ {1,2}`. Under all-support adjacency they form a clique; under cross-sign adjacency they form a complete bipartite `K_{m_p,m_p}`. Either way all support lines through a point lie in one component, and `N d = 0` summed over any component shows each component is a balanced signed trade. If the support is connected, the only component is the whole support, so flipping it replaces `M` by `P`, i.e. `s XOR supp = t` (known partner); flipping from `t` returns `s`. No proper component choice exists. Our C scanner and independent Python verifier both confirm connectivity for every sampled pair under both adjacency definitions.

## Verification / evidence

* `src/build_assets.py` -> `out/asset_check.json`: tracked `N/H/S_known/line_perm_B.npy`, `orbit_closure.json`, `transvections.bin`, `pools.json.gz` verified: geometry rebuild matches tracked `N.npy`; all 10080 masks size100/loads2/all B-fixed and equal `S_known.npy`; known1428 subset (1428) all B-fixed; transvection SHA256 `864964...17b1` matches tracked meta, all 2400 rows permutations, all 2400 matrices symplectic mod7, all 2400 line permutations preserve H.
* `src/gen_covers.py` -> `out/gen_summary_main.json`, `out/orbit_covers_main_validation.tsv`: every sampled orbit cover directly checked size100 and point loads2 via incidence; B-fixedness and literal census membership recorded per cover.
* `src/flip_scan.c` -> `out/pair_summary_main.tsv`, `out/candidates_main.tsv` (header only), `out/aggregates_main.txt`: C++ bitset BFS decomposition, component balance/B-stability, candidate flip loads validation. Wall **1.95 s** for 39,000 covers / 26,000 pairs.
* `src/verify.py` -> `out/verify_summary.json`, `out/verify_main.log`: separate Python integer-bitset implementation on **all 39,000 covers and all 26,000 pairs**, recomputing point loads from `N`, B-fixedness, literal membership, both component graphs, per-component signed balance, whole-difference flip identity, and matching every field of the C `pair_summary_main.tsv`. **ALL PASS**, 36.46 s.
* `src/spwalk.exe`: compiled `g++ -O3 -fopenmp` from tracked `w37-cegar-asym-round19-20261226/src/spwalk.c`; not run (0 candidates).

## Files

* [results.json](results.json) — machine-readable summary (includes the 7 incidental literal hit cover ids/hex).
* [REPORT.md](REPORT.md) — detailed method, evidence, audit trail and limits.
* `src/` — `build_assets.py`, `gen_covers.py`, `flip_scan.c`, `flip_scan.exe`, `spwalk.exe`, `verify.py`, `summarize.py`.
* `out/` — `asset_check.json`, `gen_summary_main.json`, `gen_main.log`, `orbit_covers_main.u64.bin`, `orbit_covers_main_meta.tsv`, `orbit_covers_main_validation.tsv`, `pair_specs_main.tsv`, `pair_summary_main.tsv`, `candidates_main.tsv`, `aggregates_main.txt`, `flip_scan_main.stdout/.err`, `verify_summary.json`, `verify_main.log`. Scratch assets `H400.bin`, `N400.bin`, `line_perm_B.bin`, `known10080.u64.bin`, `transvections.bin`, `known1428_hex.txt` also live in `out/`.

## Limits

* Sampled 26,000 pairs, not exhaustive over the full known Sp orbit. Random products of 20–100 transvections (plus short `h` strata) are not proven uniform on `Sp(4,7)`; all covers are nevertheless proven known-orbit images by construction.
* Negative only for component-union flips under incidence/cross-sign connectivity in these sampled pairs, extending K3522 from literal B-fixed `known10080` to non-B-fixed known-orbit transports. It does not rule out conformal balanced sub-trades not aligned with incidence components, arbitrary 2-covers outside this orbit, m=4 covers, or other flip/switch constructions.
* All sampled covers are known orbit images, so the result is expected to give no new cover; it rules out the hope that transporting to non-B-fixed representatives would make differences disconnect into flippable components in the sampled range.
* No timeout or walk-cap event occurred; candidate list is empty by exhaustive decomposition of the sampled pairs.
