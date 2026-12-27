# Round33 kernel-circuits: spread-exchange trades in the W(3,7) trade kernel

Task-160, scratch only. No commits, no tracked edits. All numbers below are exact
finite computations on the tracked W(3,7) objects (`N.npy`, tracked1176 pack,
tracked K3430 `D.npy`, tracked known10080 masks). Size of this directory: 0.09 MB.

## Headline

Let `V_ex` be the set of signed line vectors of all tracked spread-exchange
trades: for tracked spreads `U,V`, `D=U∩V` (size 1 or 8),
`R=U\D`, `A=V\D`, and

```
v(U,V) = 1_R - 1_A = 1_U - 1_V  in {-1,0,1}^400.
```

There are 690,900 unordered spread pairs -> 1,381,800 ordered/oriented vectors
`±v` (a42: 1,029,000; a49: 352,800). Every `v` satisfies `N v = 0` over `Z`
exactly (checked explicitly on samples; follows from equal point incidence of
R and A).

Results:

| field | rank of `V_ex` span | dim ker(N) | equal? |
|---|---:|---:|---|
| F2 | **175** | 175 | **YES, full kernel** |
| F3 | **175** | 175 | **YES, full kernel** |
| F5 | **175** | 175 | **YES, full kernel** |
| F13 | **175** | 175 | **YES, full kernel** |
| F257 | **175** | 175 | **YES, full kernel** |
| Q | **175** | 175 | **YES, full kernel** |
| **F7** | **140** | 175 | **NO; codimension 35** |

So the exchange trades generate the whole rational trade space
`ker_Q(N) = row_Q(V_ex)` (dimension 175), and they span the full kernel modulo
`p` for `p=2,3,5,13,257`. But in characteristic 7 they only span a 140-dimensional
subspace: there are 35 independent mod-7 linear invariants vanishing on every
exchange trade. This is a genuine characteristic-7 phenomenon, not an integer
or rational obstruction.

## 1. Independent incidence ranks

`scripts/01_ranks_incidence.py`, certificate `results/incidence_ranks.json`.

- Input: tracked `research/experiments/w37-bminus-round24-20261227/out/N.npy`
  (400x400 point-by-line 0/1 matrix; every row and column sums to 8; 3200 ones).
- Recomputed `H = N^T N - 8I` exactly equals tracked `H.npy`.
- Dense modular Gaussian elimination gives `rank(N mod p) = 225`, hence
  `dim ker_{F_p}(N) = 175`, for
  `p ∈ {2,3,5,7,11,13,1000003,1000033,1000037,998244353}`.
- Numeric SVD: rank 225, singular gap `3.741657386773938` vs `1.285e-14`,
  corroborating nullity 175.
- Over Q: `rank_Q(N) >= rank_Fp(N) = 225` from any large prime. The upper bound
  `rank_Q(N) <= 225` is the known K3430/round14 computation. Thus
  `dim ker_Q(N) = 175` (conditional on that tracked upper bound; independent mod-p
  lower bounds and SVD agree). A dense Sympy QQ rank was started but exceeded the
  timebox and is not used.

## 2. Method for exchange spans

Tracked pack `research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json`
SHA256 `1a9720d0bc308764aa87daf88102d92608e9e1d356a4dcb408d77776dd1f11d9`,
1176 spreads, all size 50. Every unordered pair has `|U∩V| ∈ {1,8}`.

- `scripts/02_f2_exchange_span.py`: F2 uses `v mod 2 = 1_U xor 1_V` as a 400-bit
  Python integer and incremental XOR basis.
- `scripts/03_odd_char_span.py`, `03b_odd_diag.py`: F3/F5/F13/F257 use sparse
  signed `v` and incremental row-echelon basis over Fp.
- `scripts/05_f7_full_span.py`: F7 full scan using an RREF basis plus BLAS
  reduction of every pair's `v = S[i]-S[j] (mod 7)` (`S` =1176x400 spread
  incidence rows).

Certificate files: `results/f2_exchange_span.json`,
`results/odd_char_exchange_span.json`,
`results/f7_exchange_span_full.json`,
`results/f7_exchange_rref.npz`, `results/f7_full_run.log`.

### Early-stop full-span certificates

For F2 the rank reaches 175 already at unordered pair 1029 (2,058 oriented
vectors); for F3,F5,F13,F257 rank reaches 175 at the same pair 1029.
Since every exchange vector lies in `ker_{F_p}(N)` of dimension 175, a 175-rank
prefix already equals the whole kernel; all remaining exchange vectors are
necessarily in that span. No sampling is involved in these full-span claims:
all pairs of the prefix are exhaustively enumerated, and the structural
containment plus dimension equality closes the rest. The scripts scanned 1030
pairs only because the outer row loop completed. Exact trade checks `N v=0`
passed for sampled vectors (53 in 03, 48 in 05).

### F7 exact rank 140

`05_f7_full_span.py`:

- Incremental rank on first pairs: pair100:72, 250:114, 500:133, 1000:139,
  1029:140; stays 140 at 2000,3000,5000.
- Build RREF `B` (140x400) over F7 from first 5000 pairs, pivots `P` (140 cols).
  Sanity: `B[:,P]` is the identity mod7.
- Stream **all 690,900 unordered pairs** (1,381,800 oriented). For each vector
  `V`, compute residual `V - V[:,P] B mod 7`. All residuals are zero:
  `residual_nonzero_rows_over_all_pairs = 0`, `pairs_processed = 690900`,
  float rounding error before rounding is exactly `0.0`.
- Therefore every exchange vector lies in the 140-dimensional prefix span, and
  rank is exactly **140**. Codimension in the 175-dimensional kernel: **35**.
- Rerun output in `results/f7_full_run.log`; runtime 27.3 s.

## 3. Q-span and integer-lattice relation (no overclaim)

Because integer exchange vectors have an odd 175x175 minor (their mod-2 rank is
175), `rank_Q(V_ex) >= 175`. Together with `V_ex ⊂ ker_Q(N)` and
`dim ker_Q(N)=175`, this gives `span_Q(V_ex) = ker_Q(N)` exactly. Equivalently
the 175 F2-basis vectors form a Q-independent exchange set.

Let `L_ex = row_Z(V_ex)` and `K_Z = ker_Z(N)`. Every exchange vector is an
integer trade, so `L_ex ⊆ K_Z`. Both have rank 175. K3430 computed a different
lattice `L_known1620 = K_Z` (index 1) generated by known-cover differences.
That does **not** imply `L_ex = K_Z`, and we do not claim it. In fact mod-7
rank 140 yields the exact lattice consequence

```
dim_F7 (K_Z / L_ex) ⊗ F7 = 175 - 140 = 35,
```

so the finite index `[K_Z : L_ex]` is **divisible by 7^35**; in particular
`L_ex ≠ K_Z`. Conversely full rank mod `p` for `p=2,3,5,13,257` implies none of
those primes divides the index. The full integer Smith form / exact index of
`L_ex` was not computed. No claim is made about integer-lattice equality.

## 4. Known10080 and tracked K3430 differences; explicit F7 dual invariant

`scripts/06_f7_known_vs_lattice.py`, certificate `results/f7_known_vs_lattice.json`.
It loads the full-exchange RREF `B` and tracked:

- known10080 B-fixed covers (`w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json`),
  differences `m_k - m_0 ∈ {-1,0,1}^400`;
- tracked K3430 integer-trade difference matrix
  `research/experiments/w37-trade-lattice-round15-20261226/D.npy` (1620x400,
  entries ±1/0; `A D^T=0`; rank over F7 independently recomputed here as 175).

Results:

- Over F2: all 10,080 differences lie in the exchange span; rank of the known
  differences themselves over F2 is 91 (matches round24 B-fixed reduced
  nullity `K`: 204-113=91).
- Over F3 and F5: all 10,080 differences lie in the exchange span (full-kernel
  basis); known-difference rank 91. (Partial run of the slower
  `04_known_containment.py`, killed for time; values are in its stdout and are
  consistent with full-kernel spans.)
- Over F13, F257 and Q: containment is automatic from full exchange span.
- Over F7: **10079 of 10080 known differences are outside the exchange span**
  (only the zero difference `k=0` is inside). All 1620 tracked K3430 rows
  `D[0..1619]` are outside the exchange F7 span, even though those 1620 rows
  have F7 rank 175.

Explicit separator. From the RREF nullspace take the free-column-27 vector
`w ∈ F7^400` (25 nonzero coordinates):

```
col:   0  1  2  3  4  5  6  8  9 10 11 12 13 15 16 17 18 19 20 22 23 24 25 26 27
val:   3  6  5  4  3  2  1  4  1  5  2  6  3  1  2  3  4  5  6  6  5  4  3  2  1
all other columns: 0
```

Verification:

- `B @ w = 0 mod 7` for the 140-row RREF `B` spanning the full exchange span;
  hence `w · v ≡ 0 mod 7` for **every one of the 1,381,800 oriented exchange
  vectors**.
- Interpretation: `w·1_U ≡ 3 mod 7` for all 1176 tracked spreads `U`, so every
  spread difference is annihilated.
- For `D[0]` (support 154: 77 entries +1, 77 entries -1, 246 zeros), an
  integer trade difference from tracked K3430 pool,
  `w · D[0] ≡ 4 mod 7 ≠ 0`.
- Consequently any vector with `w·t ≠ 0 mod 7` cannot lie in the F7 span of
  exchanges, and in particular cannot be a `Z`-linear combination of exchange
  vectors. This proves `D[0] ∉ L_ex` (and similarly each individual `D` row is
  outside; 1374 of 1620 rows are already separated by this single `w`, the rest
  by other dual functionals).

This is a dual invariant in characteristic 7 only: over Q the exchange span is
the whole kernel, so no rational/integer-valued functional vanishes on all
exchanges and detects these trades. It should not be stated as an integer or
real invariant.

## 5. Circuit / bounded-search portion

Not performed within the timebox. The result is nevertheless a concrete
outside-the-exchange-lattice witness: every tracked K3430 `D` row is an
explicit integer trade (`N D^T=0`) outside `L_ex`, certified by mod-7
nonmembership (and `D[0]` explicitly by `w·D[0]=4`). No claim is made about its
minimal support, whether it is a circuit of the exchange configuration, or
about `{−1,0,1}` combinations of exchange vectors. No new trade, circuit,
2-cover, or small-support object is claimed.

## 6. Limitations

- Finite computations conditional on tracked W(3,7) geometry/pack/N/D/known
  masks. F2/F3/F5/F13/F257 full span and F7 rank 140 are exact finite linear
  algebra; Q full span is proved from the F2 rank plus the Q kernel dimension
  (known K3430 upper bound).
- F7 full-stream reduction uses float64 BLAS on small integers; integrality was
  checked (max rounding discrepancy 0.0), RREF identity sanity passed, and the
  result reproduces the scalar incremental rank at 5000 pairs.
- The exact index `[K_Z:L_ex]` beyond `7^35 | index` and `2,3,5,13,257 ∤ index`
  is not computed. No Smith normal form, no lattice equality claim.
- `04_known_containment.py` did not finish within the timebox; its F2/F3/F5
  partial stdout was not saved as JSON. The fast `06` script independently
  supplies the F7 known/tracked difference results.

## Reproduce

```
python scratch/kernel-circuits-round33/scripts/01_ranks_incidence.py
python scratch/kernel-circuits-round33/scripts/02_f2_exchange_span.py
python scratch/kernel-circuits-round33/scripts/03_odd_char_span.py
python scratch/kernel-circuits-round33/scripts/05_f7_full_span.py
python scratch/kernel-circuits-round33/scripts/06_f7_known_vs_lattice.py
```
