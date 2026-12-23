# Independent verification report — K3086 incidence operators

**Verifier:** `incidence-verifier` (independent teammate; repo read-only)
**Date:** 2026-12-24 (JST)
**Target:** `research/experiments/w3q-sixer-stabilizer-20261218/incidence_operators.py`
and its `output/incidence_operators.json` (K3086)
**Scratch/artifacts:** `C:\Users\yuubi\zeta_round12\`

## 1. Verdict

**PASS — no discrepancies.**

All 11 claimed ranks, nonzero spectra of `M^T M`, constant row sums, kernel/cokernel
dimensions, W(E6)-equivariance, and all claimed image/kernel/cokernel character
interpretations were reproduced independently. Every one of the 33 `checks` in
`output/incidence_operators.json` is True and each is reproduced by our own
computation. The claimed table in the task statement matches both the JSON and our
computed values.

No exception, mismatch, missing case, or sign/convention error was found.
The only intentional convention difference is that the JSON's `spectrum_MtM` lists
only **nonzero** eigenvalues; the zero multiplicities (`target_dim - rank`) are
recorded separately in `kernel_dim_target` (and in our `nullities`).

## 2. Inputs, integrity, and independence

All findings below are read-only w.r.t. the repo. I imported only `e6.py`
(with bytecode writing disabled) and read the experiment JSON files. I did **not**
import `sixer_fixed_counts.sixers`, `tritangent_fixed_counts.tritangent_planes`,
`we6_set_census`, `incidence_operators`, or any of the experiment's helper code to
construct objects or matrices.

The verified inputs were hashed at run time and re-checked after the run:

| file | SHA-256 |
|---|---|
| `incidence_operators.py` | `89736835e1703fe48730f1e687d5fd715335e772c0252f0de26ae297c259d025` |
| `output/incidence_operators.json` | `c9221406cf5d1b6497473c0cd6dd21c870d8dcb3fe5cd1455e52050758775367` |
| `output/incidence_operators.log` | `c1c4c35b886901b0019b7361d89b451ac1751be90500cbefe2e3b6431015428b` |
| `output/we6_set_census.json` | `e0e4f04de1173ed296ae6c3bb2902c43df87be72bc0f41d7a0a8d6c8403bffed` |
| `output/w_e6_character_table.json` | `bfcaaff2dbb9a5b6ddd71de6a301851edc0dd1c9b99e33ed2742ec2bddc52ee1` |
| `output/field_spectrum.json` | `e9c923c6625d56b6c2169e9aac232743fc024e077ac02059a3fe3b739f7e6bb0` |
| `experiments/w3q-e6-trace-set-20261217/e6.py` | `391db4474e1a79f10303b5990b269ab431aaaaefe8d0892fd6e4755b98cfa6c7` |
| `sixer_fixed_counts.py` (hashed only) | `2db36be1fecf285c1cc54910ab564ddd7907fd80e99f8aceb54628b67298b3b8` |
| `tritangent_fixed_counts.py` (hashed only) | `8f4d61c9a5356fe485ab4fa2eb108443554bc5ae353ba027f7a743670df64890` |

The full per-map evidence, nullity tables, trace checks, character decompositions,
and all individual boolean checks are in `incidence_verify_results.json` and the
re-runnable script `verify_incidence_operators.py` (run output in `verify_run.log`).
The main verification run took ~10 s.

## 3. Objects rebuilt independently

The 27 line classes and intersection form were written out again from the standard
cubic-surface model (`E_i`, `L_ij`, `C_i`; form `l^2=1, e_i^2=-1`), checked equal to
`e6.lines()` / `e6.meet_matrix()`, and all combinatorial objects were then obtained
by exhaustive enumeration or direct computation from that matrix:

| object | count | independent construction / checks |
|---|---:|---|
| lines | 27 | explicit formula == `e6.lines()`; distinct; meet graph is srg(27,10,1,5) |
| tritangent planes | 45 | exhaustive 3-subset scan of pairwise-meeting lines = 45; also equals `h - l_i - l_j` closure; each line in 5 planes; every intersecting pair in exactly one plane |
| sixers | 72 | exhaustive scan of all `C(27,6)=296010` 6-subsets of pairwise-skew lines; each line in 16 sixers |
| double sixes | 36 | unique partner sixer `T` for each of the 72 sixers (all 6 lines of S meet exactly 5 of T); partner is an involution; 36 unordered pairs; each D has 12 lines; each line in 16 D; each sixer in exactly one D |
| intersecting pairs | 135 | pairs with `meet=1` (27·10/2); skew pairs 216 |
| line-in-plane flags | 135 | 45·3; all distinct |
| sixer-line incidences | 432 | 72·6; all distinct |

**17/17** object checks passed. This independently reproduces the object counts
`27, 45, 72, 36, 135, 135, 432` claimed by the experiment and by the task statement.

## 4. Linear algebra: exact ranks and spectra of `M^T M`

For each of the 11 maps I built the dense integer matrix `M` (rows = domain, cols =
target) directly from the objects above, then formed `A = M^T M` with exact Python
integers.

Method (exact, no floating point):

* `rank(M)` and `rank(A)` computed by a fraction-free **Bareiss** integer elimination
  written for this verification; it was cross-checked against exact `Fraction`
  Gaussian elimination on 30 random small matrices. `rank(A) == rank(M)` held in
  all 30 random tests and for all 11 maps (as it must for `A = M^T M`).
* For every distinct eigenvalue `λ` claimed for `A`, computed
  `nullity(A − λI) = n − rank(A − λI)` exactly, plus `nullity(A) = n − rank(A)`.
  For every non-scalar map the geometric multiplicities over all distinct claimed
  `λ` (including `0`) **sum to `n = target_dim`**, which forces the characteristic
  polynomial to be exactly the claimed product: algebraic multiplicity `a_λ ≥
  geometric multiplicity d_λ`, `Σ a_λ = n`, hence `a_λ = d_λ` for all claimed `λ`
  and there are no other eigenvalues. (`A` is symmetric PSD by construction anyway,
  so it is diagonalisable and `a_λ = d_λ` directly.)
* In addition, all traces `tr(A^k)`, `k = 1..n`, were computed directly by exact
  integer matrix powers `A^k` and compared with `Σ_λ m_λ λ^k`; and the
  characteristic polynomial was reconstructed from those traces via Newton
  identities and compared coefficient-by-coefficient with the claimed product.
  Both agreed for every non-scalar map.
* The four scalar maps were checked even more directly: all `n²` entries of
  `A = M^T M` satisfy `A = c I_n` exactly.

### 4.1 Main table (all values independently computed)

`zero mult` is `n − rank`; `tr A` is `tr(M^T M)`; `tr A^k` means the direct exact
trace check for all `k = 1..n`; `cp` is the Newton charpoly check.

| map | domain→target | rank | computed nonzero spectrum of `M^T M` | zero mult | row sum | tr A | nullities at claimed λ (incl. 0) | tr A^k | cp | equiv. |
|---|---|---:|---|---:|---:|---:|---|---|---|---|
| L→P | 27→45 | 21 | 15^1, 6^20 | 24 | 5 | 135 | 15:1, 6:20, 0:24 | OK | OK | OK |
| L→DS | 27→36 | 21 | 192^1, 12^20 | 15 | 16 | 432 | 192:1, 12:20, 0:15 | OK | OK | OK |
| S→L | 72→27 | 27 | 96^1, 36^6, 6^20 | 0 | 6 | 432 | 96:1, 36:6, 6:20, 0:0 | OK | OK | OK |
| S→P | 72→45 | 21 | 1440^1, 36^20 | 24 | 30 | 2160 | 1440:1, 36:20, 0:24 | OK | OK | OK |
| P→DS | 45→36 | 21 | 2880^1, 72^20 | 15 | 48 | 4320 | 2880:1, 72:20, 0:15 | OK | OK | OK |
| I135→P | 135→45 | 45 | 3^45 | 0 | 1 | 135 | (`A=3I_45`) | OK | OK | OK |
| F135→P | 135→45 | 21 | 75^1, 30^20 | 24 | 5 | 675 | 75:1, 30:20, 0:24 | OK | OK | OK |
| F135→L | 135→27 | 27 | 5^27 | 0 | 1 | 135 | (`A=5I_27`) | OK | OK | OK |
| SF432→P | 432→45 | 21 | 240^1, 96^20 | 24 | 5 | 2160 | 240:1, 96:20, 0:24 | OK | OK | OK |
| SF432→L | 432→27 | 27 | 16^27 | 0 | 1 | 432 | (`A=16I_27`) | OK | OK | OK |
| SF432→S | 432→72 | 72 | 6^72 | 0 | 1 | 432 | (`A=6I_72`) | OK | OK | OK |

For the scalar cases the nullity at the nonzero eigenvalue is `n` because
`A − cI = 0`, and the nullity at 0 is 0; the table shows `A=cI` instead. Every
entry of `nullities`, the direct trace list, trace of `A^n`, and Newton charpoly
coefficient vector is saved in `incidence_verify_results.json` → `map_extra`.

All 11 `rank`, `spectrum_MtM`, `row_sum`, `row_sums_constant`,
`kernel_dim_domain = domain − rank`, `cokernel_dim_target = target − rank`,
`spectrum_verified = true`, and the two `verification` description strings in
`output/incidence_operators.json` match our computed values exactly. Every one of
the 11 claimed row sums is reproduced.

## 5. W(E6)-equivariance

For each of the 6 generators returned by `e6.generators()` (which generate the full
order-51840 group, checked below), the induced permutations on lines, sixers,
tritangent planes, double sixes, intersecting pairs, line-plane flags, and
sixer-line incidences were computed. For every map and every generator,
`M[g·row, g·col] = M[row, col]` held for all entries. Thus all 11 matrices are
exactly W(E6)-equivariant (and by generation, equivariant for the whole group).

## 6. Character interpretation verification

This part was also recomputed from scratch rather than trusted from
`we6_set_census.json`.

* Enumerated the full group generated by `e6.generators()`: **51840** elements.
  Bucketed them by `(order, trace, 27-line cycle type)` and matched against
  `field_spectrum.json`: all 25 class keys agree, all 25 class sizes agree exactly,
  and the sizes sum to 51840.
* Checked the character table: `Σ degrees² = 51840`, identity-column value equals
  degree for every row, and rows are orthonormal w.r.t. the actual class sizes.
  **Row-index convention:** in `w_e6_character_table.json`, row 0 is the other
  one-dimensional character (sign character), **row 1 is the trivial character**
  (unique all-ones row), and row 11 has degree 20. The JSON's
  "row1 trivial, row11 chi20" is consistent with the data.
* For actual class representatives, recomputed fixed-point counts for
  `lines27, ds36, tri45, sixers72, int135, flags135, sixerline432`. They match the
  cycle-type data in `we6_set_census.json`, and their decompositions into
  irreducible characters (inner products with the character table, exact division
  by 51840) reproduce the census decompositions:
  * `lines27 = 1₁ + 6₃ + 20₁₁`
  * `ds36 = 1₁ + 15₈ + 20₁₁`
  * `tri45 = 1₁ + 20₁₁ + 24₁₃`
  * `sixers72 = 1₁ + 6₃ + 15₈ + 20₁₁ + 30₁₅`
  * `int135 = flags135 = 1₁ + 6₃ + 2·20₁₁ + 24₁₃ + 64₂₀`
  * `sixerline432 = 1₁ + 2·6₃ + 15₆ + 15₈ + 3·20₁₁ + 2·30₁₅ + 60₁₇ + 2·64₂₀ + 81₂₃`
  (subscript = character-table row index, 0-based; `m·d_r` means multiplicity `m`.)
  Each decomposition is integral, nonnegative, reconstructs every fixed-point count,
  and has total dimension equal to the set size.

### 6.1 Image = 1 + chi20 for the rank-21 maps into planes/DS

This is confirmed via two independent facts:

1. `M` is W-equivariant (Section 5), so `im(M)` is a W-submodule of `C[target]`.
2. The targets `tri45 = 1₁ + 20₁₁ + 24₁₃` and `ds36 = 1₁ + 15₈ + 20₁₁` are
   multiplicity-free, all multiplicities 1. Enumerating all W-submodule
   decompositions of dimension 21 gives exactly **one**: `{1₁, 20₁₁}`. Thus any
   21-dimensional W-invariant subspace of the target space is `1 ⊕ χ20(row 11)`.
3. Additionally, constant row sums give `M·1_target = r·1_domain` with `r > 0`, so
   the trivial vector `1_domain` lies in `im(M)`; the image indeed contains the
   trivial summand.

This was checked for all six rank-21 maps with target planes/DS: **L→P, L→DS, S→P,
P→DS, F135→P, SF432→P**. For the full-target maps `S→L, F135→L, SF432→L` (target
lines27), `I135→P` (target tri45), `SF432→S` (target sixers72), rank equals target
dimension, so `im(M) = C[target]` and the image character is the target
decomposition.

For every map, kernel and cokernel characters are `source − image` and
`target − image` respectively (finite-group representations are semisimple), and
their dimensions equal `domain − rank` and `target − rank`. All 11 interpretations
match `output/incidence_operators.json` → `character_interprets` **exactly**, with
`dims_ok = true` for all:

| map | image | kernel_source | kernel_target |
|---|---|---|---|
| L→P | 1₁ + 20₁₁ | 6₃ | 24₁₃ |
| L→DS | 1₁ + 20₁₁ | 6₃ | 15₈ |
| S→L | 1₁ + 6₃ + 20₁₁ | 15₈ + 30₁₅ | — |
| S→P | 1₁ + 20₁₁ | 6₃ + 15₈ + 30₁₅ | 24₁₃ |
| P→DS | 1₁ + 20₁₁ | 24₁₃ | 15₈ |
| I135→P | 1₁ + 20₁₁ + 24₁₃ | 6₃ + 20₁₁ + 64₂₀ | — |
| F135→P | 1₁ + 20₁₁ | 6₃ + 20₁₁ + 24₁₃ + 64₂₀ | 24₁₃ |
| F135→L | 1₁ + 6₃ + 20₁₁ | 20₁₁ + 24₁₃ + 64₂₀ | — |
| SF432→P | 1₁ + 20₁₁ | 2·6₃ + 15₆ + 15₈ + 2·20₁₁ + 2·30₁₅ + 60₁₇ + 2·64₂₀ + 81₂₃ | 24₁₃ |
| SF432→L | 1₁ + 6₃ + 20₁₁ | 6₃ + 15₆ + 15₈ + 2·20₁₁ + 2·30₁₅ + 60₁₇ + 2·64₂₀ + 81₂₃ | — |
| SF432→S | 1₁ + 6₃ + 15₈ + 20₁₁ + 30₁₅ | 6₃ + 15₆ + 2·20₁₁ + 30₁₅ + 60₁₇ + 2·64₂₀ + 81₂₃ | — |

**27/27** character-related boolean checks passed (class census, orthonormality,
fixed-point/decomposition consistency, image/kernel dimensions, JSON match).

## 7. Structural cross-checks and negative controls

Extra relations that the matrices must satisfy (independent of the claimed
spectral numbers) all held (**14/14**):

* Rows of `F135→P` are the `L→P` rows of the flag's line; `A_{F135→P} = 5·A_{L→P}`.
* Rows of `SF432→P` are the `L→P` rows of the line in the sixer-line incidence;
  `A_{SF432→P} = 16·A_{L→P}`.
* `A_{S→L} = 16 I₂₇ + 5·(skew-line adjacency)` (diagonal 16, off-diagonal 5 for
  skew lines, 0 for meeting lines).
* `A_{I135→P} = 3 I₄₅`; `A_{F135→L} = 5 I₂₇`; `A_{SF432→L} = 16 I₂₇`;
  `A_{SF432→S} = 6 I₇₂`.
* `S→P` has entries only in `{0,1}` (sixer lines are pairwise skew, a plane has
  three pairwise-meeting lines, so `|S∩P| ≤ 1`); `A_{L→P}` has diagonal 3 and
  off-diagonal entries in `{0,1}`.
* `F135→L`, `SF432→L`, `SF432→S` rows are exactly the corresponding unit vectors.

Algorithm self-tests and negative controls:

* Bareiss rank agreed with exact Fraction rank on 30 random small matrices;
  `rank(M^T M) = rank(M)` there too. Trace→Newton charpoly pipeline verified on
  `[[2,1],[1,2]]` (eigenvalues 3, 1).
* Feeding the deliberately wrong L→P claim `{16:1, 6:20}` gives nullity sum 44 ≠ 45
  and trace mismatch at `k=1`; the checker rejects it.
* Flipping one entry of `M` makes row sums nonconstant; the row-sum check rejects it.
* The correct claims are accepted. All negative controls behaved as intended.

## 8. Discrepancies and notes

* **Discrepancies: none.** `discrepancies: []` in `incidence_verify_results.json`.
* `checks`: the JSON has exactly the expected 33 keys (11 × `spectrum`,
  `row_sums_constant`, `image_kernel_dims`); all are True and our independently
  computed values for all 33 are True. (`checks` in our results JSON are compared on
  that key set; additional character checks are under `character_checks`.)
* The JSON's `spectrum_MtM` omits zero eigenvalues by design. Our independently
  computed zero multiplicities are `n − rank` (table above) and equal the
  `cokernel_dim_target` field where relevant. If one includes them, the total
  multiplicity is the target dimension for every map.
* Row indexing in `w_e6_character_table.json` is 0-based: row 0 is the sign
  character, row 1 is trivial, row 11 has degree 20; the JSON's `image_1_20 =
  {1:1, 11:1}` is correct on that convention.
* Scope/caveat: the verification uses the repo's `e6.py` 27-line model as the
  geometric starting point (its srg structure and line/meet identities were
  re-checked), and uses the repo's `w_e6_character_table.json` as the list of
  irreducible characters (whose class sizes, degree square sum, and row
  orthonormality were independently checked). It does not re-derive the E6
  character table from first principles or re-prove the cubic-surface model; the
  finite linear-algebra and permutation-character computations themselves are
  independent exact integer computations.
* Artifact note: during my run, untracked snapshots named
  `research/experiments/w3q-sixer-stabilizer-20261218/verify_incidence_operators.py`
  and `.../output/subagent_incidence_verify_results.json` appeared in the repo
  (timestamps 04:13–04:14 JST) from another process. They are not my writes; they
  correspond to an earlier snapshot of my script/results. The final authoritative
  outputs are the ones under `C:\Users\yuubi\zeta_round12\` (with self-tests,
  structural cross-checks, and negative controls added).

## 9. Artifacts

All under `C:\Users\yuubi\zeta_round12\`:

* `verify_incidence_operators.py` — self-contained exact verification script
  (uses only stdlib + repo `e6.py`; writes only to this directory).
* `incidence_verify_results.json` — machine-readable full evidence: object checks,
  per-map nullities/traces/charpoly data, equivariance, character checks and
  recomputed decompositions, structural cross-checks, negative controls, hashes,
  and discrepancy list.
* `incidence_verify_report.md` — this report.
* `verify_run.log` — run output/timing (verdict: PASS, 0 discrepancies).
* `obj_probe.py`, `group_probe.py`, `alg_probe.py` — scratch probes used while
  building the independent checks.
