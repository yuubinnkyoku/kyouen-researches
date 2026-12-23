# Independent verification report — K3089 character fingerprint matrix

**Verdict: CONFIRM — all five claims are correct; no discrepancy found.**

- Verified on 2026-12-24 (JST) against the read-only repo checkout.
- Repo HEAD: `0d54576bfccd426290bd0a53aef9cd18cc9ed06a`
  (`2026-12-24 04:58:10 +0900`, "merge origin/main (round 350 retry 1)").
  The relevant files are tracked and clean at this commit.
- Independent evidence/scripts:
  [verify_fingerprint.py], [fingerprint_verify_result.json].
- The original solver was **not** executed (it writes into the repo). The
  matrix and all derived objects were rebuilt from scratch from the
  `cycle_types` in [we6_set_census.json] and compared to
  [character_fingerprint_matrix.json].

[verify_fingerprint.py]: <C:/Users/yuubi/zeta_round15/verify_fingerprint.py>
[fingerprint_verify_result.json]: <C:/Users/yuubi/zeta_round15/fingerprint_verify_result.json>
[we6_set_census.json]: <C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches/research/experiments/w3q-sixer-stabilizer-20261218/output/we6_set_census.json>
[character_fingerprint_matrix.json]: <C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches/research/experiments/w3q-sixer-stabilizer-20261218/output/character_fingerprint_matrix.json>
[character_fingerprint_matrix.py]: <C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches/research/experiments/w3q-sixer-stabilizer-20261218/character_fingerprint_matrix.py>
[w_e6_character_table.json]: <C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches/research/experiments/w3q-sixer-stabilizer-20261218/output/w_e6_character_table.json>
[field_spectrum.json]: <C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches/research/experiments/w3q-sixer-stabilizer-20261218/output/field_spectrum.json>
[character_fingerprint_matrix.log]: <C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches/research/experiments/w3q-sixer-stabilizer-20261218/output/character_fingerprint_matrix.log>
[run.py]: <C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches/research/experiments/w3q-sixer-stabilizer-20261218/run.py>

## 1. Source fingerprints (what exactly was verified)

| file | bytes | SHA-256 |
|---|---:|---|
| [character_fingerprint_matrix.py] | 5410 | `9488a0f58af62833aa98bc6b18afbfcacc1fadf6475da28db33a1c67e7466ae6` |
| [character_fingerprint_matrix.json] | 3948 | `ef1e496efbaec14dd1475e502e77735eb377bfda900563bc39a6f7e987698741` |
| [we6_set_census.json] | 119109 | `e0e4f04de1173ed296ae6c3bb2902c43df87be72bc0f41d7a0a8d6c8403bffed` |
| [w_e6_character_table.json] | 4938 | `bfcaaff2dbb9a5b6ddd71de6a301851edc0dd1c9b99e33ed2742ec2bddc52ee1` |
| [field_spectrum.json] | 90725 | `e9c923c6625d56b6c2169e9aac232743fc024e077ac02059a3fe3b739f7e6bb0` |

Canonical SHA-256 of the rebuilt matrix `M` (compact JSON, ints):
`a8ccee6b0bbd82b9c024cdf88568097dfeb388c637561fa6ca618b30b2719088`.
It is byte-for-byte the `matrix` field of
[character_fingerprint_matrix.json].

## 2. Method

1. Rebuilt `M[C][S] = #1-cycles(cycle_types[S][C])` for all 25 classes and
   all 10 schemes, in the orders given by the census's `schemes` list.
2. Checked the census structure and equality with the JSON fields
   (`matrix`, `schemes`, `classes`).
3. Computed ranks/SNF/nullspace independently with **sympy 1.14.0**
   (`Matrix.rank`, `invariant_factors`, `smith_normal_decomp`,
   `nullspace`, `rref`) and with **separately written pure-Python exact
   code** in [verify_fingerprint.py]: a textbook integer SNF, Fraction
   Gaussian rank, F_p Gaussian rank, and an explicit 7x7 determinant.
4. Cross-checked the multiplicity data against
   [w_e6_character_table.json] and [field_spectrum.json]: orthogonality of
   the character table, inner-product multiplicities, and reconstruction
   `X * Mult = M`.
5. Recomputed the eight entries of the JSON `checks` dictionary.

The pure-Python SNF/rank implementations were stress-tested against sympy
on random integer matrices (80 matrices for SNF/rank; 60 matrices x 6
primes for modular rank): zero mismatches.

Structural sanity checks, all passing:

- census `schemes` and sorted classes are exactly the expected 10 schemes
  and `C1..C25`; all 10 x 25 = 250 cycle-type lists are positive integers
  summing to `sizes[S]`;
- every cell of `M` equals the count of 1-cycles; `M` is 25 x 10;
- row `C1` equals the scheme sizes `[27, 36, 45, 72, 135, 216, 351, 135, 432, 432]`;
- `M` equals the JSON `matrix`; `classes` and `schemes` match;
- the 10 columns have **8 distinct values**, with duplicate groups
  `{int135, flags135}` and `{sixerline432, dsline432}` (K3089's "8 distinct
  columns / 2 duplicates" is correct).

## 3. Claim-by-claim results

### Claim 1 — rank_Q = 7, SNF [1,1,1,1,1,2,2], torsion (Z/2)^2, modular ranks — **CONFIRM**

| quantity | independently computed | claimed / JSON | match |
|---|---|---|---|
| rank over Q | **7** (sympy `rank`, Fraction elimination, own SNF, 7x7 minor witness) | 7 | yes |
| nonzero invariant factors | **[1, 1, 1, 1, 1, 2, 2]** (sympy and own SNF) | same | yes |
| full sympy diagonal (incl. zeros) | `[1,1,1,1,1,2,2,0,0,0]` | `snf_nonzero` = first seven | yes |
| torsion | **(Z/2)^2**; order 4; elementary factors [2,2] | `(Z/2)^2` | yes |
| free rank of coker(Z^10 -> Z^25) | 25 - 7 = **18** | Z^18 (+) (Z/2)^2 in K3089 | yes |
| saturation index of column lattice | product = **4** | 4 | yes |

- `smith_normal_decomp` gave a diagonal form `D` and integer transforms
  `L`, `R` with `D = L*A*R`, det(L) = -1, det(R) = -1 (unimodular), and
  `diag(D) = [1,1,1,1,1,2,2,0,0,0]`. This is an explicit SNF equivalence,
  not just a matching list.
- Rank >= 7 is witnessed by the nonzero 7x7 minor of the basis submatrix
  (rows C1,C2,C3,C4,C6,C7,C9; columns `lines27, ds36, tri45, sixers72,
  int135, skew216, sixerline432`), determinant
  `6718464 = 2^10 * 3^8 != 0`. Rank <= 7 because all ten columns are
  integer combinations of those seven (claim 2/3).
- Modular ranks (own F_p elimination, verified against sympy GF(p)):

| p | 2 | 3 | 5 | 7 | 11 | 13 | 17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97 |
|---|---:|---:|---:|---:|---:|---:|---|
| rank_Fp(M) | **5** | **7** | **7** | **7** | **7** | **7** | all 7 |

This matches the JSON `ranks_mod_p` exactly. For all 25 tested primes,
`rank_Q - rank_Fp = #(invariant factors divisible by p)` holds: 2 for
p=2, 0 for every other tested prime. Thus no torsion prime other than 2
is detected, consistent with SNF `[1^5, 2^2]`. (`rank_Q - rank_F2 = 2` =
the number of even invariant factors.)

### Claim 2 — exactly three independent relations, spanning the full nullspace — **CONFIRM**

Scheme order is `0 lines27, 1 ds36, 2 tri45, 3 sixers72, 4 int135,
5 skew216, 6 pairs351, 7 flags135, 8 sixerline432, 9 dsline432`.
The three relation vectors, in that order, are:

```
r1 = (0, 0, 0, 0, -1, -1,  1, 0, 0, 0)    # pairs351 - int135 - skew216 = 0
r2 = (0, 0, 0, 0, -1,  0,  0, 1, 0, 0)    # flags135 - int135 = 0
r3 = (0, 0, 0, 0,  0,  0,  0, 0, -1, 1)   # dsline432 - sixerline432 = 0
```

| check | result |
|---|---|
| all three vanish against all 25 rows of M (`M R^T = 0`) | yes |
| explicit equalities `pairs351 = int135 + skew216`, `flags135 = int135`, `dsline432 = sixerline432` (all 25 rows) | yes |
| relation matrix rank over Q | **3** (sympy and Fraction) |
| nullspace dimension (`10 - rank`) | **3**; sympy returned exactly 3 basis vectors |
| relation vectors match JSON `relations` (order and signs) | yes |
| span the full Q-nullspace: stacked rank([R; sympy nullspace basis]) | **3** |
| full integer kernel: gcd of all C(10,3)=120 3x3 minors of R | **1** |

Because `rank(R) = 3 = dim nullspace` and every `r_i` lies in the
nullspace, the three relations span the whole nullspace. In addition, the
gcd of all 3x3 minors is 1, so the row lattice of `R` is primitive
(saturated); the three relations are a **Z-basis of the full integer
kernel** `{v in Z^10 : M v = 0}`, not merely a rational spanning set.

### Claim 3 — 7-column basis SNF [1^5, 2^2] — **CONFIRM**

- Basis columns are `lines27, ds36, tri45, sixers72, int135, skew216,
  sixerline432`, i.e. column indices `[0, 1, 2, 3, 4, 5, 8]` in the census
  scheme order; this equals `basis_columns` in the JSON.
- `B = M[:, [0,1,2,3,4,5,8]]` is 25x7, rank **7** (sympy and Fraction,
  and the nonzero 7x7 minor above with det 6718464).
- Independent SNF of `B`: sympy `[1,1,1,1,1,2,2]`; own SNF
  `[1,1,1,1,1,2,2]`; equals `basis_snf` in JSON.
- The three excluded columns are explicit integer combinations of the
  basis (`flags135 = int135`, `pairs351 = int135 + skew216`,
  `dsline432 = sixerline432`), so `B` and `M` generate the same column
  lattice and hence the same SNF - as independently observed.

### Claim 4 — multiplicity matrix rows, rank 7, SNF [1^7] — **CONFIRM**

Rows are 0-based indices into the character table; the union of irreducible
rows appearing in any of the 10 `character_decompositions` is exactly

`[1, 3, 6, 8, 11, 13, 15, 17, 20, 23]`

with degrees `[1, 6, 15, 15, 20, 24, 30, 60, 64, 81]` (sum 316).
All decompositions have distinct rows, positive multiplicities, and
`sum(degree * multiplicity) = scheme size` for every scheme.

The independently rebuilt 10x10 multiplicity matrix (rows in the order
above; columns in the census scheme order) equals the JSON
`multiplicity_matrix` exactly:

```
[1, 1, 1, 1, 1, 1, 2, 1, 1, 1]
[1, 0, 0, 1, 1, 1, 2, 1, 2, 2]
[0, 0, 0, 0, 0, 0, 0, 0, 1, 1]
[0, 1, 0, 1, 0, 1, 1, 0, 1, 1]
[1, 1, 1, 1, 2, 2, 4, 2, 3, 3]
[0, 0, 1, 0, 1, 0, 1, 1, 0, 0]
[0, 0, 0, 1, 0, 1, 1, 0, 2, 2]
[0, 0, 0, 0, 0, 1, 1, 0, 1, 1]
[0, 0, 0, 0, 1, 1, 2, 1, 2, 2]
[0, 0, 0, 0, 0, 0, 0, 0, 1, 1]
```

- rank over Q = **7** (sympy and Fraction); SNF by sympy = `[1,1,1,1,1,1,1]`,
  own SNF = `[1,1,1,1,1,1,1]`; matches JSON.
- Independent character-table derivation (not relying on the census
  `character_decompositions`): using class sizes from [field_spectrum.json]
  and `character_values` from [w_e6_character_table.json], all
  `m_{i,S} = (1/51840) sum_C |C| M[C][S] chi_i(C)` are integral, the
  nonzero-row set is exactly the same ten rows, and the resulting matrix
  equals the rebuilt one. The full 25x10 multiplicity matrix has rank 7,
  SNF `[1^7]`, and the same 3-dimensional relation space as `M`.
- `M = X * Mult` reproduced exactly (`X[C,i] = chi_i(C)`), and `X` has
  rank 25 (the 25 irreducible characters are independent). This ties the
  multiplicity matrix, the fingerprint matrix, and the census
  decompositions together without circularity.

### Claim 5 — all JSON checks are true — **CONFIRM**

`checks` has exactly 8 entries; all are boolean `true`, and all 8 were
independently recomputed to `true` with the same keys:

| check | JSON | independent recomputation |
|---|---|---|
| `rank_7` | true | true (rank_Q = 7) |
| `snf_1_5_2_2` | true | true (SNF = [1^5, 2^2]) |
| `three_relations_hold` | true | true (25 rows x 3 relations all 0) |
| `relation_space_dim_3` | true | true (rank R = 3, 10 - rank M = 3) |
| `basis_submatrix_snf_same` | true | true (basis SNF = [1^5, 2^2]) |
| `multiplicity_matrix_rank_7_snf_all_1` | true | true (rank 7, SNF [1^7]) |
| `union_irreps_10` | true | true (rows = [1,3,6,8,11,13,15,17,20,23]) |
| `rank_mod_p_matches_snf` | true | true (ranks 5,7,7,7,7,7; 7 - 5 = 2 even factors) |

The independently recomputed checks dict is equal to the JSON dict.
Other JSON fields also reproduce exactly: `rank_Q`, `snf_nonzero`,
`relations`, `relation_space_dim`, `basis_columns`, `basis_snf`,
`multiplicity_rows`, `multiplicity_matrix`, `multiplicity_snf`,
`ranks_mod_p`, and `torsion` = `"(Z/2)^2"`.

## 4. Extra cross-checks performed

- Character table [w_e6_character_table.json] is orthonormal with respect
  to the class sizes: `X^T diag(|C|) X = 51840 I_25`; class sizes sum to
  |W(E6)| = 51840; `chi_i(C1) = degrees[i]`; character matrix rank 25.
- Census boolean checks in [we6_set_census.json] are all true.
- [field_spectrum.json]: `cycle_type_27` equals the census `lines27`
  cycle types for all 25 classes; `sixers_fixed` equals the `sixers72`
  column of `M` for all 25 classes.
- All 250 cycle types sum to their scheme size; row C1 of M is the scheme
  size vector.
- The solver log [character_fingerprint_matrix.log] (486 bytes; SHA-256
  `3440709346fed9f6ec5513c7c97d96f15b55966cc0766d39ae1328cf0319ce0b`)
  printed values agree with the JSON and with the recomputation.

## 5. Discrepancies and limitations

- **Discrepancies: none.** Every claim and every numerical field checked
  matches.
- Scope: [we6_set_census.json] (`cycle_types` / `character_decompositions`)
  was the specified input and was treated as given; I did not re-enumerate
  the W(E6) action or re-derive K3069 from the cubic surface. The
  character-table inner-product reconstruction is a strong consistency
  check of that input, not a replacement for K3069's derivation.
- I did not execute [character_fingerprint_matrix.py] (it overwrites a
  tracked output file; the repo is read-only for this task). Its formulas
  were independently reimplemented. [run.py] and the test gates mentioned
  in K3089 were outside the scope of the five claims and were not checked.
- The repo's `invariant_factors` returns only nonzero factors whereas
  sympy's `invariant_factors` also returns the trailing zeros; with
  `[1,1,1,1,1,2,2,0,0,0]`, both agree on the nonzero list `[1,1,1,1,1,2,2]`.
- A logical note on the checker: `relation_space_dim_3` alone only tests
  `rank(R)=3` and `10-rank(M)=3`; combined with `three_relations_hold`
  (which is also true), it does imply spanning. I verified spanning
  explicitly by stacking R with a sympy nullspace basis (rank 3), and also
  verified `R` is primitive via the gcd of its 3x3 minors.

## 6. Reproduction

```powershell
uv run --with sympy python C:\Users\yuubi\zeta_round15\verify_fingerprint.py
```

Last line of output: `VERDICT: CONFIRM`. The full machine-readable result
is [fingerprint_verify_result.json].

## Appendix A — rebuilt 25 x 10 matrix M

Columns: `lines27, ds36, tri45, sixers72, int135, skew216, pairs351,
flags135, sixerline432, dsline432`.

```
C1   27  36  45  72 135 216 351 135 432 432
C2    7   8   5  12  11  20  31  11  24  24
C3    3  12  13   0  15   0  15  15   0   0
C4    3   0   1   0   3   0   3   3   0   0
C5    1   2   1   2   1   2   3   1   0   0
C6    9   6   6  12  18  18  36  18  36  36
C7    3   0   4   0   6   0   6   6   0   0
C8    1   2   2   0   2   2   4   2   0   0
C9    0   3   3   6   0   0   0   0   0   0
C10   0   3   1   0   0   0   0   0   0   0
C11   0   0   9   0   0   0   0   0   0   0
C12   0   0   1   0   0   0   0   0   0   0
C13   0   0   1   0   0   0   0   0   0   0
C14   0   0   0   0   0   0   0   0   0   0
C15   2   1   0   2   0   1   1   0   2   2
C16  15  16  15  30  45  66 111  45 120 120
C17   3   4   7   2   9   6  15   9   0   0
C18   5   2   3   4   7   4  11   7   8   8
C19   1   6   3   0   3   0   3   3   0   0
C20   1   0   1   0   1   0   1   1   0   0
C21   3   4   0   6   0   6   6   0   6   6
C22   0   1   3   0   0   0   0   0   0   0
C23   0   1   1   2   0   0   0   0   0   0
C24   1   0   0   0   0   0   0   0   0   0
C25   0   1   0   0   0   1   1   0   0   0
```

## Appendix B — checks and key numbers at a glance

```
rank_Q(M)                  = 7
SNF nonzero (sympy / own)  = [1,1,1,1,1,2,2] / [1,1,1,1,1,2,2]
SNF full diagonal          = [1,1,1,1,1,2,2,0,0,0]
torsion of coker           = (Z/2)^2, order 4, factors [2,2]
coker free rank            = 18   (M: Z^10 -> Z^25)
saturation index           = 4
ranks mod p (2,3,5,7,11,13) = 5,7,7,7,7,7
nullity                    = 3; rank(relations) = 3; stacked rank = 3
gcd 3x3 minors of R        = 1  (relations are a Z-basis of integer kernel)
basis indices              = [0,1,2,3,4,5,8]
basis rank / SNF           = 7 / [1,1,1,1,1,2,2]
multiplicity rows          = [1,3,6,8,11,13,15,17,20,23]
multiplicity rank / SNF    = 7 / [1,1,1,1,1,1,1]
JSON checks                = 8/8 true; all independently recomputed true
```
