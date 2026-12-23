# Independent verification report — K3087 incidence SNF / cokernel torsion

**Verifier:** `snf-verifier` (independent teammate; repo strictly READ-ONLY)
**Date:** 2026-12-24 (JST / UTC timestamp in results JSON)
**Target:** `research/experiments/w3q-sixer-stabilizer-20261218/incidence_snf.py`,
`output/incidence_snf.json`, `output/incidence_snf.log` (K3087)
**Scratch / artifacts:** `C:\Users\yuubi\zeta_round13\`

## 1. Verdict

**PASS — CONFIRMED, no discrepancies.**

All claimed Smith invariant factors, ranks, cokernel free ranks, kernel ranks,
torsion orders and p-primary decompositions were reproduced independently for all
11 maps.  All `206/206` checks in my run are `True`; the one failure encountered
during development was a bug in my own structural-check indexing and was fixed
before this run (not a target discrepancy).

The claimed table in the task message and every corresponding field of
`output/incidence_snf.json` agree with my own computation.  The target pure-Python
`invariant_factors()` routine also reproduces the same invariant factors on my
independently built matrices.

## 2. Inputs and integrity

`incidence_snf.py` and `output/incidence_snf.json` were hashed before and after the
run; hashes were identical (verification did not touch the repo; bytecode writing
was disabled).

| file | SHA-256 |
|---|---|
| `incidence_snf.py` | `7e7e25e6bd38de872abff21b83ee4c7d24ce20ac392748741eea5d30c76fc78e` |
| `output/incidence_snf.json` | `66a1ea32f6713935e5af05de5cabe9e7fe15f07e066f2e08c5a57fec5b69cca5` |
| `output/incidence_snf.log` | `8be2aaa6b079a38c9bdbd4a115525056be154915c9c42de3d5a8a46d861c1168` |
| `e6.py` | `391db4474e1a79f10303b5990b269ab431aaaaefe8d0892fd6e4755b98cfa6c7` |
| `incidence_operators.py` (K3086) | `89736835e1703fe48730f1e687d5fd715335e772c0252f0de26ae297c259d025` |

`incidence_snf.main()` itself writes into the repo, so I did not execute `main()`
directly.  I imported `incidence_snf` without running it, called its pure-Python
`invariant_factors()` on my own matrices (all 11 agree with sympy), and compared
every field of the existing `output/incidence_snf.json` against my computation.

## 3. Independently rebuilt objects

Only `e6.lines()` / `e6.meet_matrix()` / `e6.srg_check()` were used as the common
model.  All set systems were reconstructed from the meeting graph and only then
compared with the experiment helpers:

| object | count | independent construction / checks |
|---|---:|---|
| lines | 27 | distinct; meet graph is srg(27,10,1,5); symmetric, diagonal −1 |
| tritangent planes | 45 | exhaustive 3-subset scan for pairwise meeting; equals helper `tritangent_planes()`; also equals `h − l_i − l_j` closure; each line in 5 planes |
| sixers | 72 | exhaustive scan of all `C(27,6)=296010` 6-subsets of pairwise-skew lines; equals helper `sixers()`; each line in 16 sixers |
| double sixes | 36 | exhaustive scan of all unordered sixer pairs with two-sided 5-meeting condition; each sixer has exactly one partner (all partner counts = 1); 36 pairs, each union 12 lines; equals the `partners[]` construction used by the target script; each line in 16 DS |
| intersecting pairs | 135 | `meet=1` pairs; each in exactly one plane; every plane has 3 pairs; 216 skew pairs |
| line-plane flags | 135 | distinct; 45·3 |
| sixer-line flags | 432 | distinct; 72·6 |

## 4. Matrices and sanity checks

Built afresh from the objects above, rows = domain, columns = target.  Every matrix
has the exact claimed dimensions.  Constant row/column sums match the definitions
(all entries integer, nonnegative):

| map | shape | row sum | col sum | entry values |
|---|---:|---:|---:|---|
| L→P | 27×45 | 5 | 3 | 0/1 |
| L→DS | 27×36 | 16 | 12 | 0/1 |
| S→L | 72×27 | 6 | 16 | 0/1 |
| S→P | 72×45 | 30 | 48 | 0/1 (at most one line per plane) |
| P→DS | 45×36 | 48 | 60 | **0/2 only** (540 zeros, 1080 twos) |
| I135→P | 135×45 | 1 | 3 | 0/1 unit rows (3 per plane) |
| F135→P | 135×45 | 5 | 15 | 0/1; each L→P row repeated 5× |
| F135→L | 135×27 | 1 | 5 | 0/1 unit rows (5 per line) |
| SF432→P | 432×45 | 5 | 48 | 0/1; each L→P row repeated 16× |
| SF432→L | 432×27 | 1 | 16 | 0/1 unit rows (16 per line) |
| SF432→S | 432×72 | 1 | 6 | 0/1 unit rows (6 per sixer) |

The last five maps are structurally rank-1-fold redundant (row repetition of
`L→P` or identity rows).  Their cokernels therefore coincide with the corresponding
smaller map (`L→P`, or `Z^27`/`Z^72`), which independently explains their
torsion-free SNF.  These row-repetition/unit-row facts were checked explicitly.

## 5. Smith normal form — independent computation

For each map sympy 1.14.0
`sympy.polys.matrices.normalforms.invariant_factors` (a different algorithm from
the target pure-Python pivot/remainder routine) gives the following.  All factors
are positive, nondecreasing, and satisfy `d_i | d_{i+1}`, with zeros only as
trailing zero diagonal entries.

| map | rank | coker free | kernel | nonzero invariant factors (exact) | torsion group | torsion order |
|---|---:|---:|---:|---|---|---:|
| L→P | 21 | 24 | 6 | `1^21` | trivial | 1 |
| L→DS | 21 | 15 | 6 | `1^6, 2^14, 4` | `(Z/2)^14 ⊕ Z/4` | 2^16 = 65536 |
| S→L | 27 | 0 | 45 | `1^21, 3^5, 18` | `(Z/3)^5 ⊕ Z/18` | 2·3^7 = 4374 |
| S→P | 21 | 24 | 51 | `1^15, 3^5, 18` | `(Z/3)^5 ⊕ Z/18` (+ free Z^24) | 2·3^7 = 4374 |
| P→DS | 21 | 15 | 24 | `2^15, 6^5, 36` | `(Z/2)^15 ⊕ (Z/6)^5 ⊕ Z/36` | 2^22·3^7 = 9172942848 |
| I135→P | 45 | 0 | 90 | `1^45` | trivial | 1 |
| F135→P | 21 | 24 | 114 | `1^21` | trivial | 1 |
| F135→L | 27 | 0 | 108 | `1^27` | trivial | 1 |
| SF432→P | 21 | 24 | 411 | `1^21` | trivial | 1 |
| SF432→L | 27 | 0 | 405 | `1^27` | trivial | 1 |
| SF432→S | 72 | 0 | 360 | `1^72` | trivial | 1 |

Thus the full cokernel description is:
`Z^{n−r} ⊕ Z/d_1 ⊕ … ⊕ Z/d_r`.  In particular the only torsion-bearing maps are
the four claimed ones, with exactly the claimed torsion groups.

### p-primary decomposition (computed from the invariant factors)

| map | 2-primary | 3-primary |
|---|---|---|
| L→DS | `(Z/2)^14 ⊕ Z/4` | — |
| S→L | `Z/2` | `(Z/3)^5 ⊕ Z/9` |
| S→P | `Z/2` | `(Z/3)^5 ⊕ Z/9` |
| P→DS | `(Z/2)^20 ⊕ Z/4` | `(Z/3)^5 ⊕ Z/9` |
| all other 7 maps | — | — |

Recombining gives exactly `(Z/3)^5 ⊕ Z/18` for S→L / S→P and
`(Z/2)^15 ⊕ (Z/6)^5 ⊕ Z/36` for P→DS.  These p-primary counts and the torsion
orders match `output/incidence_snf.json` exactly.

## 6. Cross-checks performed

* **Full Smith decomposition `S M T = D`** was computed and verified for 8 maps
  (all with ≤135 rows: L→P, L→DS, S→L, S→P, P→DS, I135→P, F135→P, F135→L):
  `D` diagonal, `D` diagonal entries equal the invariant factors above, and
  `|det S| = |det T| = 1` — all `True`.  For the three 432-row maps (`SF432→P/L/S`)
  the full `smith_normal_decomp` is very slow (measured 170–292 s for its 432×432
  unimodular `S`), so those were verified by direct `invariant_factors` plus the
  explicit row-repetition/unit-row structural reduction above.
* **Ranks over Q** via exact `DomainMatrix.rank()` equal the SNF rank for all 11.
* **Ranks mod p** (independent Gaussian elimination) match the prediction
  `# {i : p ∤ d_i}` from the SNF for p = 2, 3, 5, 7, 1000003.  The nontrivial drops
  are: L→DS `21→6 (p=2)`; S→L `27→26 (p=2)`, `27→21 (p=3)`; S→P
  `21→20 (p=2)`, `21→15 (p=3)`; P→DS `21→0 (p=2)`, `21→15 (p=3)`.  For p = 5, 7,
  1000003 all maps have rank equal to the rank over Q.
* **Pure-Python target routine** `incidence_snf.invariant_factors()` run on my
  independently built matrices returns exactly the sympy invariant factors for
  all 11 maps.
* **W(E6)-equivariance** was spot-checked on all 6 generators from
  `e6.generators()` and all 11 maps: `M[g·row, g·col] = M[row, col]` holds
  everywhere (all 11 maps `True`).
* **JSON field-by-field comparison:** all `domain`, `target`, `rank`,
  `invariant_factors`, `torsion_factors`, `torsion_primary`, `torsion_order`,
  `cokernel_free_rank`, `kernel_rank`, `invariants_match_expected` and all 22
  `checks` fields match; all JSON `checks` are `True`.

## 7. Discrepancies

**None.**  No mismatch in invariant factors, ranks, cokernel free ranks, kernel
ranks, torsion order, primary decomposition, dimensions, or JSON consistency.
No exception or missing case was found.

## 8. Limitations

* Full `S M T = D` decomposition (with explicit unimodular matrices) was performed
  for 8/11 maps; for the three 432-row maps only `invariant_factors` + structural
  reduction were done (sympy's full decomposition was too slow there).  Direct SNF
  computation itself was fast for all 11 (<0.12 s per map).
* This verifies the 11 specific maps only, not all W-equivariant maps or any
  geometric/representation-theoretic interpretation.
* The `output/incidence_snf.json` content was verified, not regenerated in place (repo read-only).

## 9. Artifacts

* `C:\Users\yuubi\zeta_round13\verify_incidence_snf.py` — re-runnable verification script
* `C:\Users\yuubi\zeta_round13\verify_incidence_snf_results.json` — full machine-readable results (206 checks, per-map data)
* `C:\Users\yuubi\zeta_round13\verify_run.log` — run log (exit 0, ~18.5 s)
* `C:\Users\yuubi\zeta_round13\explore_build.py` — earlier scratch object/SNF benchmark (superseded)
* `C:\Users\yuubi\zeta_round13\matrices.pkl` — pickled independently built matrices (scratch)

Reproduce: `python -B C:\Users\yuubi\zeta_round13\verify_incidence_snf.py`
(uses Python 3.12.13, sympy 1.14.0).
