# Constant-intersection spectrum (CIS) of four small boards — independent computation

Sub-experiment of `cis-constant-intersection-20261201`, independent small-designs arm.
All arithmetic is exact (`fractions.Fraction`). Inputs are read-only copies of

```
research/experiments/design-kyouen-witt-20261125/output/board_{w11,w12,ag32,ag42}.txt
```

Nothing outside this directory was created, modified, or deleted; no git command was run.

**Headline result: every one of the four boards has a trivial constant-intersection
spectrum — the empty set (t = 0) and the full point set (t = k), and nothing else.
The affine solution dimension is d_t = 0 for every t on every board.**

---

## 1. What the files actually contain (checked, not assumed)

Format: line 1 is `v b`; each following line is `k p1 … pk` (0-based point labels).
All four headers agree with the number of following lines; all blocks are distinct
and are sets (no repeated point inside a block).

| file | declared | actual blocks | block size | what it is |
|---|---|---:|---:|---|
| `board_w11.txt` | `11 66` | 66 | 5 | 2-(11,5,12), in fact **4-(11,5,1)** — the derived Witt design |
| `board_w12.txt` | `12 132` | 132 | 6 | 2-(12,6,30), in fact **5-(12,6,1)** — the small Witt design S(5,6,12) |
| `board_ag32.txt` | `8 14` | 14 | 4 | the 14 affine planes of AG(3,2): 2-(8,4,3), 3-(8,4,1) |
| `board_ag42.txt` | `16 140` | 140 | 4 | the 140 affine planes of AG(4,2): 2-(16,4,7), 3-(16,4,1) |

### Correction to the task premise

The task describes `W_11` as "the biplane 2-(11,5,2): 11 points, 11 blocks of size 5".
That is **not** what the file contains. `board_w11.txt` has **66** blocks of size 5 on
11 points (declared `11 66`, 66 block lines). The parameters are r = 30, λ₂ = 12,
λ₃ = 4, λ₄ = 1 with all 330 = C(11,4) 4-subsets covered exactly once, i.e. a
**4-(11,5,1)** design; 66·5 = 330 confirms the count. The 2-(11,5,2) biplane would
have b = 11 and r = 5, so it is a different object. (The sibling experiment's
`designs_meta.json`/`summary.md` agree: W_11 is listed as v = 11, b = 66, k = 5,
λ₂ = 12, λ₃ = 4, λ₄ = 1.)

`board_w12.txt` was flagged for checking: it really does contain **132** blocks of
size **6** on 12 points, and every one of the 792 = C(12,5) 5-subsets lies in exactly
one block (132·6 = 792), so it is S(5,6,12) as claimed.

Note on λ_s detection: for s = k the "λ constant" test is vacuous (a k-subset is in at
most one block), e.g. W_12 shows λ₆ = 1 over only 132 of the 924 6-subsets, and AG(3,2)
shows λ₄ = 1 over 14 of the 70 4-subsets. Those are not design properties.

## 2. Design parameters and regularity

| board | v | b | k | r | λ₂ | point-regular | block-regular |
|---|---:|---:|---:|---:|---:|:---:|:---:|
| W_11 | 11 | 66 | 5 | 30 | 12 | yes (r = 30) | yes (k = 5) |
| W_12 | 12 | 132 | 6 | 66 | 30 | yes (r = 66) | yes (k = 6) |
| AG(3,2) | 8 | 14 | 4 | 7 | 3 | yes (r = 7) | yes (k = 4) |
| AG(4,2) | 16 | 140 | 4 | 35 | 7 | yes (r = 35) | yes (k = 4) |

## 3. Linear algebra: A x = t·1 over Q

`A` is the b × v incidence matrix. Rank and consistency were computed by exact
Gaussian elimination over Q (augmented system `[A | t·1]`); `d_t = v − rank(A)` when
consistent.

| board | rank_Q(A) | rank_GF(2)(A) | consistent for all t? | d_t |
|---|---:|---:|---:|---:|
| W_11 | 11 (= v) | 11 | yes, all t = 0..5 | 0 for every t |
| W_12 | 12 (= v) | 11 | yes, all t = 0..6 | 0 for every t |
| AG(3,2) | 8 (= v) | 4 | yes, all t = 0..4 | 0 for every t |
| AG(4,2) | 16 (= v) | 11 | yes, all t = 0..4 | 0 for every t |

Since rank(A) = v on every board, every system is uniquely solvable over Q. In every
case the unique rational solution is exactly x = (t/k)·1 (checked symbolically as
`unique_equals_t_over_k = true` for all t), which is the expected solution because the
boards are block-regular. Therefore the unique solution is 0/1 **iff** t = 0 or t = k:

* t = 0 → x = 0 → S = ∅,
* t = k → x = 1 → S = V,
* 0 < t < k → x = (t/k)·1 ∈ (0,1)^v → **no 0/1 solution**.

The rank is not an accident, and it is certified by an exact integer identity: every
board is a 2-design, so `AᵀA = (r − λ)I + λJ`, verified entrywise on all four boards.
Its eigenvalues are r − λ (multiplicity v−1) and r − λ + vλ = r·k, both positive, hence
`AᵀA ≻ 0` and rank(A) = v:

| board | r − λ | r·k | det(AᵀA) = (r−λ)^(v−1)·rk |
|---|---:|---:|---:|
| W_11 | 18 | 150 | 535 570 083 993 600 |
| W_12 | 36 | 396 | 52 122 194 721 537 785 856 |
| AG(3,2) | 4 | 28 | 458 752 |
| AG(4,2) | 28 | 140 | 713 671 749 733 374 733 844 480 |

**General statement (why the whole exercise is vacuous on these boards).** If a board
is a non-trivial 2-(v,k,λ) design with r > λ (equivalently v > k), then AᵀA ≻ 0, so
rank(A) = v; since A·((t/k)·1) = t·1, the unique rational solution of A x = t·1 is
(t/k)·1. Hence the only constant-intersection sets are ∅ (t = 0) and V (t = k). Any
2-design with λ < r admits no non-trivial constant-intersection set.

## 4. Spectrum and counts

Point sets are 0-based; ∅ is written as `[]`.

| board | t | rank | consistent | d_t | |S| forced | unique rational solution | 0/1? | # sets |
|---|---:|---:|---:|---:|---:|---|:---:|---:|
| W_11 | 0 | 11 | yes | 0 | 0 | 0 | yes | 1 (∅) |
| W_11 | 1 | 11 | yes | 0 | 11/5 ∉ ℤ | 1/5 | no | 0 |
| W_11 | 2 | 11 | yes | 0 | 22/5 ∉ ℤ | 2/5 | no | 0 |
| W_11 | 3 | 11 | yes | 0 | 33/5 ∉ ℤ | 3/5 | no | 0 |
| W_11 | 4 | 11 | yes | 0 | 44/5 ∉ ℤ | 4/5 | no | 0 |
| W_11 | 5 | 11 | yes | 0 | 11 | 1 | yes | 1 (V) |
| W_12 | 0..6 | 12 | yes | 0 | 0,2,4,6,8,10,12 | 0, 1/6, 1/3, 1/2, 2/3, 5/6, 1 | only t=0,6 | 1, 0,0,0,0,0, 1 |
| AG(3,2) | 0..4 | 8 | yes | 0 | 0,2,4,6,8 | 0, 1/4, 1/2, 3/4, 1 | only t=0,4 | 1, 0,0,0, 1 |
| AG(4,2) | 0..4 | 16 | yes | 0 | 0,4,8,12,16 | 0, 1/4, 1/2, 3/4, 1 | only t=0,4 | 1, 0,0,0, 1 |

Full spectrum (all solutions written out in `result.json`):

| board | spectrum | counts |
|---|---|---|
| W_11 | t=0: {[]}; t=5: {[0..10]} | {0:1, 1:0, 2:0, 3:0, 4:0, 5:1} |
| W_12 | t=0: {[]}; t=6: {[0..11]} | {0:1, 1:0, 2:0, 3:0, 4:0, 5:0, 6:1} |
| AG(3,2) | t=0: {[]}; t=4: {[0..7]} | {0:1, 1:0, 2:0, 3:0, 4:1} |
| AG(4,2) | t=0: {[]}; t=4: {[0..15]} | {0:1, 1:0, 2:0, 3:0, 4:1} |

Total number of constant-intersection sets: **2 per board**.

## 5. Moment obstruction λ·C(|S|,2) = b·C(t,2) at |S| = t·b/r

Double counting point pairs of S over blocks gives λ·C(|S|,2) = b·C(t,2) whenever a
constant-intersection set S exists (the left side counts (pair, block) incidences).
The table is the exact obstruction test; `n/a` means |S| = t·b/r is not an integer, so
no such S can exist at all.

| board | t | \|S\|=tb/r | λ·C(\|S\|,2) | b·C(t,2) | holds? |
|---|---:|---:|---:|---:|:---:|
| W_11 | 0 | 0 | 0 | 0 | yes |
| W_11 | 1 | 11/5 | — | — | n/a (non-integral) |
| W_11 | 2 | 22/5 | — | — | n/a |
| W_11 | 3 | 33/5 | — | — | n/a |
| W_11 | 4 | 44/5 | — | — | n/a |
| W_11 | 5 | 11 | 660 | 660 | yes |
| W_12 | 0 | 0 | 0 | 0 | yes |
| W_12 | 1 | 2 | 30 | 0 | **no** |
| W_12 | 2 | 4 | 180 | 132 | **no** |
| W_12 | 3 | 6 | 450 | 396 | **no** |
| W_12 | 4 | 8 | 840 | 792 | **no** |
| W_12 | 5 | 10 | 1350 | 1320 | **no** |
| W_12 | 6 | 12 | 1980 | 1980 | yes |
| AG(3,2) | 0 | 0 | 0 | 0 | yes |
| AG(3,2) | 1 | 2 | 3 | 0 | **no** |
| AG(3,2) | 2 | 4 | 18 | 14 | **no** |
| AG(3,2) | 3 | 6 | 45 | 42 | **no** |
| AG(3,2) | 4 | 8 | 84 | 84 | yes |
| AG(4,2) | 0 | 0 | 0 | 0 | yes |
| AG(4,2) | 1 | 4 | 42 | 0 | **no** |
| AG(4,2) | 2 | 8 | 196 | 140 | **no** |
| AG(4,2) | 3 | 12 | 462 | 420 | **no** |
| AG(4,2) | 4 | 16 | 840 | 840 | yes |

The moment obstruction already kills **every** intermediate t on **all four** boards
(for W_11 via the non-integrality of |S| = 11t/5). So the trivial spectrum has two
independent proofs: the elementary double-counting argument, and the linear-algebra
argument rank(A) = v. They agree everywhere.

## 6. How the answer was verified

1. **Exact solve** (`cis_exact.py`): rank, consistency, d_t and the unique rational
   solution over Q with `Fraction`; the 0/1 search for d_t > 0 is a DFS with
   per-row propagation pruning on the layer |S| = t·b/r, cross-checked against a plain
   C(v, |S|) scan. Because d_t = 0 everywhere, that branch is never taken on these
   boards — the spectra come straight from the unique rational solution.
2. **Independent exhaustive scan** (`verify_independent.py`): all 2^v point sets
   (2048 / 4096 / 256 / 65536) were enumerated with bit masks and their full
   intersection profile computed, with no appeal to rank, moment identities, or the
   linear solve. Counts and the exact solution sets match `result.json` for all four
   boards.
3. **Complement symmetry**: |Sᶜ ∩ B| = k − |S ∩ B|, so the spectrum must satisfy
   t ↔ k−t; checked and true on all four boards.
4. **Gram certificate**: `AᵀA = (r−λ)I + λJ` verified entrywise as an integer identity
   on all four boards; eigenvalues r−λ > 0 and r·k > 0 are recorded with det(AᵀA).
5. **Self-tests of the d_t > 0 machinery** on synthetic systems (built in memory, not
   written to the repo), where the counts are known in closed form: two independent
   pairs (d = 2, 4 solutions), two disjoint 4-sets (d = 6, 36 solutions), three
   disjoint pairs (d = 3, 8 solutions), Fano plane 2-(7,3,1) (d = 0, 0 solutions for
   t = 1). DFS and brute force agree in every case, so the enumerator is correct even
   though these four boards do not need it.

Compute cost: under 2 seconds total.

## 7. Surprises

* `W_11` is not the 11-block biplane the task describes; the file holds a 66-block
  4-(11,5,1) design. The two are easily confused (same v and k), and only b, r and
  λ₂ differ (66/30/12 vs 11/5/2).
* Every d_t is 0. There is no free parameter anywhere: rank(A) = v on all four boards,
  because each is a 2-design with r > λ. Enumerating 0/1 solutions therefore never
  happens for real data — the constant-intersection spectrum is a property of the
  unique rational solution (t/k)·1 alone.
* Consequently the constant-intersection notion carries **no information** for these
  boards: only ∅ and V qualify, so any "constant-intersection" strategy on them
  degenerates to the trivial end positions.
* Rational and binary rank differ sharply (AG(3,2): 8 vs 4; AG(4,2): 16 vs 11;
  W_12: 12 vs 11), so a mod-2 or parity-based intuition about these boards does not
  transfer to the rational/0-1 analysis used here.
* The moment obstruction alone suffices on all four boards, which is a cheap
  certificate that can be reused for larger boards before any linear algebra.

## 8. Files

| file | role |
|---|---|
| `cis_exact.py` | exact solver; writes `result.json` (Fraction arithmetic, rank/consistency/d_t, DFS + brute force for d_t > 0, moment check) |
| `verify_independent.py` | independent verification: full 2^v scan, Gram certificate, complement symmetry, `d_t > 0` self-tests |
| `result.json` | machine-readable per-board results |
| `SUMMARY.md` | this document |

Reproduce with:

```powershell
cd research/experiments/cis-constant-intersection-20261201/independent_small_designs
python cis_exact.py
python verify_independent.py
```
