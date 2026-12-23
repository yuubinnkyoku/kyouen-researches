# Independent verification report — K3075 Adams / power-map computation

**Verdict: CONFIRMED.** All seven claimed numerical facts and every stored field of `adams_power_map.json` reproduce with **0 mismatches**. There is one wording caveat: the "worst case" `d=5 tri45 -> sixers72` is the most negative **correlation**, not the most negative covariance.

- Repo (read-only): `C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches`
- Experiment: `research/experiments/w3q-sixer-stabilizer-20261218`
- Audited output: `output/adams_power_map.json`, SHA-256 `23f91f048f9243d2d50b61c7c9fe7da62ffa3d78a221d5585eea854c72465c3d`
- Re-implementation: [verify_adams.py](C:/Users/yuubi/zeta_round9/verify_adams.py) (stdlib only; does not import repo code)
- Full recomputed data: [adams_verify_results.json](C:/Users/yuubi/zeta_round9/adams_verify_results.json)
- Run result: exit 0, `verdict = "CONFIRMED"`, `failures = []`, Python 3.12.13. No repository file was modified.

## Independent method

1. **Input layer.** Checked the 25 labels `C1..C25`, class sizes (sum 51840), orders, row 0 = sign, row 1 = trivial, degrees at the identity, `sum(deg^2)=51840`, and character orthogonality using the raw class sizes and character values. All 625 inner products match `51840 * delta_ij`. Checked that the census cycle types sum to the published set sizes, and that trace-word lengths equal element orders, start at `trace`, and end at 7.
2. **Power map.** Formed the base key `(order, trace, sorted 27-line cycle type)`; all 25 keys are distinct. For each d, raised the three invariants independently: `order/gcd(order,d)`, `trace_word[(d-1) mod order]`, and the cycle type obtained by splitting each L-cycle into `gcd(L,d)` cycles of length `L/gcd(L,d)`. Every target key matched exactly one of the 25 classes (no fallback and no collision).
   - d=2..6 agrees entrywise with the previous full-51840-element group enumeration in `class_power_map.json`.
   - d=7 and d=11 agree entrywise with the full-group enumeration recorded in `verify_f2048_geometry.json` (`map7` and `map11`; both identity).
   - d=8,9,10,12 agree entrywise with compositions of the group-enumerated maps: `P8=P2 o P4`, `P9=P3 o P3`, `P10=P2 o P5`, `P12=P2 o P6`.
   - The independently reconstructed map satisfies `P_{ab}(C)=P_a(P_b(C))` for all `a*b <= 12`, and `trace_word(g^d)=1+chi_reflection(g^d)` for every class and d=1..12.
3. **Character decompositions.** Recomputed `m1(S)` from the first-power permutation character with `<f,chi_j> = (1/51840) sum_C |C| f(C) chi_j(C)`. It matches the stored K3069 `character_decompositions` for all 10 schemes and has the correct dimension sum.
4. **A_d.** Recomputed every entry as `A_d[i][j] = <T_d chi_i, chi_j>` using exact integer arithmetic. Independently, inverted the 25x25 character matrix exactly over Q and formed `X_d X^{-1}`; both methods agree on every entry. All entries are integers, all match the stored matrices, and every row satisfies `sum_j A_d[i][j] deg_j = deg_i`.
5. **n_d(S).** Computed fixed-point counts two ways: directly from the cycles of g (`sum_{L|d} L*c_L`) and through the recovered power map; all 2750 counts agree. Decomposed directly, via `m1(S) @ A_d`, and compared with the stored 110 rows; all agree.
6. **Covariance.** Computed from raw class sizes and cycle types as exact Fractions:
   `Cov_d(S,T) = (1/W) sum_C |C| pi_S(C) pi_T(C^d) - mean(pi_S) mean(pi_T(C^d))`.
   This was done without using `A_d` or `n_d`, then compared with K3074 and with the dot product.
7. **Cases and checks.** Enumerated every nonzero term in the specified dot products and independently evaluated every stored check's meaning.

## 1–2. Power-map image, rank and composition

| d | image size | fixed classes | rank(A_d) | negative entries in A_d | negative n_d coefficients (all schemes) |
|---:|---:|---:|---:|---:|---:|
| 2 | 11 | 6 | 11 | 123 | 74 |
| 3 | 13 | 12 | 13 | 89 | 43 |
| 4 | 7 | 6 | 7 | 209 | 109 |
| 5 | 23 | 23 | 23 | 88 | 40 |
| 6 | 6 | 2 | 6 | 181 | 93 |
| 7 | 25 | 25 | 25 | 0 | 0 |
| 8 | 6 | 6 | 6 | 215 | 108 |
| 9 | 12 | 12 | 12 | 136 | 67 |
| 10 | 10 | 5 | 10 | 162 | 90 |
| 11 | 25 | 25 | 25 | 0 | 0 |
| 12 | 4 | 2 | 4 | 162 | 71 |

- Every row of the claimed `{image, fixed, rank, negative A, negative n total}` data is reproduced exactly.
- Ranks were computed exactly over Q and independently modulo 1,000,000,007 and 1,000,000,009; all three agree and equal the image size for all 11 d.
- There are **12** ordered pairs `(d,e)` with `d,e >= 2` and `de <= 12`:
  `(2,2),(2,3),(2,4),(2,5),(2,6),(3,2),(3,3),(3,4),(4,2),(4,3),(5,2),(6,2)`.
  For every pair, **both** `A_d A_e = A_{de}` and `A_e A_d = A_{de}` hold exactly.
- For d=7 and d=11, `A_d = I_25` (both stored matrices agree in all 50 rows), `n_d(S)=m1(S)` for all 20 (d,S) pairs, and there are no negative coefficients.
- All 11 stored 25x25 matrices `A_d`, all 110 stored `n_d` vectors, all 10 stored `m1` vectors, and all stored carrier metadata match the recomputation (0 mismatches).

## 3–4. Negative coefficients and carriers

- The per-d totals in the table above are exact. Per-scheme negative counts for d=5 are `{4}` for all ten schemes: `ds36, dsline432, flags135, int135, lines27, pairs351, sixerline432, sixers72, skew216, tri45` each have exactly 4.

For d=5, the only negative-carrier rows are:

| row | degree | min over schemes | max over schemes | schemes with a negative |
|---:|---:|---:|---:|---:|
| 12 | 24 | -31 | -1 | 10/10 |
| 13 | 24 | -55 | -4 | 10/10 |
| 19 | 64 | -55 | -4 | 10/10 |
| 20 | 64 | -29 | -1 | 10/10 |

d=9 carrier rows are exactly `9,10,11,16,17,18,21`, with `(row(degree): min)`:
`9(20):-39, 10(20):-47, 11(20):-31, 16(60):-19, 17(60):-5, 18(60):-15, 21(80):-54`.

d=10 carrier rows are exactly `6,9,10,12,13,15,16,19,21,23,24`, with:
`6(15):-18, 9(20):-6, 10(20):-1, 12(24):-12, 13(24):-64, 15(30):-7, 16(60):-3, 19(64):-88, 21(80):-4, 23(81):-15, 24(90):-12`.

## 5. Exact covariance identity and trivial multiplicity

All counts below are over the full **1100 = 11 x 10 x 10** ordered pairs; every comparison uses exact rationals.

| Check | Result |
|---|---:|
| direct covariance from raw cycle types vs K3074 `haar_covariance` | 0 mismatches |
| `sum_{j != 1} m1(S)[j] * n_d(T)[j]` vs direct covariance | 0 mismatches |
| full `sum_j m1(S)[j] * n_d(T)[j]` vs raw `E[pi_S(C) pi_T(C^d)]` | 0 mismatches |
| `n_d(S)[1]` vs K3073 `haar_mean_d` | 0 mismatches / 110 |
| recomputed correlations vs K3074 stored correlations | 0 mismatches (threshold 1e-12) |

Additional sign census: negative covariance occurs only for `d=5: 38`, `d=9: 45`, `d=10: 10` (total 93), matching K3074. All d=2 covariances and correlations are positive.

## 6. Specified contribution cases

| d | S -> T | nonzero terms `(row, degree): m1 x n = product` | non-trivial sum | covariance |
|---:|---|---|---:|---:|
| 5 | tri45 -> sixers72 | `(1,1): 1x11=+11`; `(11,20): 1x1=+1`; `(13,24): 1x(-10)=-10` | **-9** | **-9** |
| 5 | tri45 -> skew216 | `(1,1): 1x29=+29`; `(11,20): 1x2=+2`; `(13,24): 1x(-28)=-28` | **-26** | **-26** |
| 5 | int135 -> sixers72 | `(1,1): 1x11=+11`; `(3,6): 1x5=+5`; `(11,20): 2x1=+2`; `(13,24): 1x(-10)=-10`; `(20,64): 1x(-4)=-4` | **-7** | **-7** |

In the first case the trivial-row product is +11 and is excluded from covariance; the non-trivial sum is `+1-10=-9`, hence covariance -9. The same cancellation pattern holds in the other two cases. All three match the stored `top_case_contributions` exactly.

**"Worst case" caveat.** The d=5 `tri45 -> sixers72` cell is indeed the minimum **correlation** in K3074: `corr = -0.28690952087850224`, `cov = -9`, and it is `top_negative_cases[0]`. It is not the minimum covariance: d=5 `tri45 -> dsline432` and `tri45 -> sixerline432` both have covariance **-52** (correlation `-0.282075973791785`). Thus claim 6 is correct as a correlation-worst case, but "worst" should not be read as covariance-extremal.

## 7. Stored checks and d=2 sign claim

All seven stored `checks` are **True**, and each is independently supported:

| stored check | stored | independently confirmed |
|---|---:|---:|
| `image_sizes` | True | True |
| `rank_A_equals_image_size` | True | True |
| `composition_Ae_Ad_eq_A_de` | True | True |
| `cov_dot_formula_all_1100` | True | True |
| `trivial_mult_equals_K3073_mean` | True | True |
| `d7_d11_A_identity_neg0` | True | True |
| `worst_case_contrib_tri_sixers_d5` | True | True |

For d=2: there are exactly **74** negative `n_d` coefficients across the schemes, yet all **100/100** ordered cross-scheme correlations are positive. Recomputed range: correlation `[0.3287979746107146, 0.7071067811865475]`; minimum covariance `+4`. This confirms that negative irreducible coefficients alone do not force negative covariance; the sign comes from the dot product with `m1(S)`.

## Discrepancies and non-blocking notes

- **No numerical discrepancy** was found in any of claims 1–7 or any stored scalar/array/check field of `adams_power_map.json`.
- **Wording only:** "worst case" is worst correlation, not minimum covariance (details above).
- **Test-label nuance:** the gate name `ADAMS/image_size_rank_fixed_composition_24pairs` in `run.py:8330` says 24 pairs, while the actual `d,e >= 2, de <= 12` loop in `adams_power_map.py:150-155` covers 12 ordered pairs (all 12 pass in both multiplication orders). This does not affect the result.
- **Check-strength nuance:** the stored `worst_case_contrib_tri_sixers_d5` assertion checks the -9 covariance and rows 11/13, but does not itself assert the trivial row1 product +11. The +11 term is nonetheless present and independently verified above.

## Limitations

The verification treats the existing character table, class sizes/orders/cycle types, census cycle types and trace words as source inputs; it did not re-enumerate W(E6) or rebuild the character table. Those inputs passed the internal consistency checks listed above, and the resulting power maps were cross-checked on all 25 classes against the existing full-group enumerations (d=2..7,11) and against compositions thereof (d=8,9,10,12).

## Final verdict

**CONFIRMED.** All claimed values and all seven checks are correct; the independently recomputed matrices, decompositions, carriers, 1100 covariance identities and detailed contribution cases match with zero numerical disagreements.
