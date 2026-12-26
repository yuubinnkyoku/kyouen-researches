# trade-lattice-round15 — task-66 report

**Headline (exact):** `[K_Z : L] = 1`. The 1620 known differences `D` relative to base cover `m0`
generate the **full integer kernel** `K_Z = {t in Z^400 : A t = 0}` as a Z-lattice.
Equivalently, `D^T` (400×1620) is primitive and all 175 nonzero Smith invariant factors of `D^T` are 1.
There is **no hidden integer-lattice trade direction** outside the known span.

## Inputs (all tracked, read-only)

- Geometry: `wplane.build(7)` isotropic lines sorted as in `hyb_common.py`; 400 lines × 8 points, 400 points × 8 lines.
  Built integer `A[p,l] = 1[p in l]`, shape 400×400, total 3200 ones.
- Pools: `research/experiments/w37-m2-hybrids-round13-20261226/among186/pools.json.gz`
  (A=186, B=1428, E=7; 1621 distinct masks).
- All 1621 masks independently revalidated here: exactly 100 bits/lines and `A m = 2*1_400` (`loads {2:400}`).
- Base `m0` = A pool idx 0 (`cid gen2_853`, profile H_B, overlap_Y0=29).
  D rows = `m_i - m0` for the other 1620 masks, entries in `{-1,0,1}`.
  `A D^T = 0` verified exactly (integer product).

## Why index = determinantal divisor, without a K_Z basis

- `K_Z` is the kernel of an integer linear map, hence primitive (saturated) in `Z^400`, rank 175.
- `L = row_Z(D) ⊆ K_Z`, rank 175 over Q.
- The torsion subgroup of `Z^400/L` is exactly `K_Z/L` (if `k x ∈ L ⊆ K_Z` then `x ∈ K_Z`).
- For a generator matrix `D^T` (400×1620) of `L`, the order of `tors(Z^400/L)` is the product of its 175
  nonzero Smith invariant factors, which equals the gcd `d` of all 175×175 minors of `D^T`.
- Therefore `[K_Z:L] = d`. If `d=1`, then `L` is primitive in `Z^400`; with `L⊆K_Z`, equal rank and `K_Z`
  primitive, this forces `L=K_Z`.

## Exact computation of a multiple G of d

Random 175-row subsets of `D` were mostly rank-deficient mod 1000003 (rank 105–108), so
`minors_gcd.py` selects a 175-row basis greedily over F_1000003 (rank verified 175) and then random
175-column subsets, keeping only those nonsingular mod 1000003. Exact determinants are computed by
GMP C++ Bareiss (`det_tool.cpp`).

Six exact maximal minors had digit counts `[51,50,49,51,52,51]`; their gcd is

```
G = 11260921191492538648198114957579310560205790   (144 bits, 44 digits)
  = 2 * 3 * 5 * 7 * 13 * 257 * 36847 * 22859 * 8682694078311553 * 2194645036631
```

(sympy `factorint`, each exponent 1; product and gcd progression rechecked).
Because these are six of the maximal minors, `d | G` — **G is only an upper multiple of d**, not yet the index.
The individual determinants and row/column selections are in `minors_gcd_seed20261226.json`.
Independent check: first exact determinant mod 1000003 = `306495`, equal to an independent numpy modular
Gaussian determinant of the same submatrix mod 1000003.

## Ruling out every prime factor of G

A prime `p` divides `d` iff every 175×175 minor vanishes mod `p`, i.e. iff `rank(D^T mod p) < 175`.
`lattice_tool.exe rankmod data/DT.txt p` (int64 residues, `__int128` modular products, F_p elimination) gives:

| prime p | rank(D^T mod p) |
|---:|---:|
| 2 | 175 |
| 3 | 175 |
| 5 | 175 |
| 7 | 175 |
| 13 | 175 |
| 257 | 175 |
| 22859 | 175 |
| 36847 | 175 |
| 2194645036631 | 175 |
| 8682694078311553 | 175 |

The first five agree with tracked round14 (`kernel_span.json`, rankD=175). All ten prime factors of G
give full rank, so none divides `d`. Since every prime divisor of `d` would divide `G`, `d` has no prime
divisor, hence `d=1`.

## Conclusion and scope

- **`[K_Z:L]=1`; `L=K_Z`; SNF of `D^T` has 175 nonzero invariant factors all equal to 1.**
- Every balanced integer trade `t` (`A t=0`, `t∈Z^400`) is an integer linear combination of the 1620 explicit
  known differences `m_i-m0`. This upgrades round14's rational full-span result to integral saturation.
- This is a lattice statement, not a claim about `{-1,0,1}` coefficient combinations, minimal support, new 2-covers,
  asymmetric covers, m4 splitting, or fixed-Y0. No short-vector/LLL/CP-SAT low-weight search was performed in
  the final timebox after the index proof.
- Because index is 1, there is no integer kernel vector outside L to exhibit.

## Failed HNF attempts (honest runtime limits)

- Sympy `hermite_normal_form(Matrix(D.T))` on 400×1620: conversion 1.01 s; still unfinished after roughly
  a minute CPU with ~1 GB memory growth; killed to avoid memory pressure. No basis output.
- Custom C++/GMP row HNF of full D (1620×400): reached pivot 39 (column 44) at 85.45 s with ~6.2 GB RSS
  due to coefficient explosion; killed; no `B_L.txt`. Progress log in `data/row_hnf.log`.
- Neither HNF nor an explicit SNF transform was needed for the final exact proof. SNF invariants are
  inferred to be all 1 from the determinantal-divisor argument above.

## Files

- `build_matrices.py` → `data/A.npy`, `data/D.npy`, `data/meta.json`; input validation.
- `minors_gcd.py` (seed 20261226) → `minors_gcd_seed20261226.json` (explicit row/col indices and exact determinants),
  `data/DT.txt`, `data/det_sub.txt` temp.
- `det_tool.cpp` / `det_tool.exe`: exact Bareiss determinant via GMP.
- `lattice_tool.cpp` / `lattice_tool.exe`: rankmod (used); `hnf`/`snf` modes compiled but HNF abandoned, SNF path unused.
- `results_summary.json`: machine-readable evidence.
- `bench_hnf.py`, `bench_hnf_DT.log`: aborted Sympy HNF benchmark.
- `parallel_minors.py`, `hnf_tools.py`: prepared/exploratory helpers superseded by the prime-factor argument; not needed for result.
