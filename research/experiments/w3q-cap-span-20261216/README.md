# Round 121 — caps as Gram matrices

A cap of a generalized quadrangle is a set of points no two of which are collinear.
In the rank-2 polar spaces of this corpus, collinearity *is* orthogonality for an
explicit sesquilinear form on a 4-dimensional vector space over `F_q` or `F_{q^2}`:

| board | points | `(s,t)` | model |
|:--|--:|:--|:--|
| doily | 15 | `(2,2)` | `W(3,2)`, symplectic |
| `W(3,3)` | 40 | `(3,3)` | `W(3,3)`, symplectic |
| `H(3,4)` | 45 | `(4,2)` | Hermitian, isotropic points |
| `GQ(2,4)` | 27 | `(2,4)` | the dual of `H(3,4)`: points are its lines |

So a cap is exactly a point set whose Gram matrix `G_S = (<s_i,s_j>)` has all
off-diagonal entries non-zero, and its shape is the shape of the form restricted to
its span `U`.

## Rank Lemma

`S` spans `U`, so `G_S` and the Gram matrix of any basis of `U` represent the same
form on `U`, and both have rank `dim U` minus the dimension of the radical of that
form.  Hence

    rank G_S = dim U - dim rad(U) = dim(U / rad U).

Moreover the reduction `S -> PG(U / rad U)` is injective: if two vectors of `S` have
the same image they differ by an element of the radical, hence are orthogonal to each
other, contradicting the cap condition.

Consequences:

* `rank G_S` is necessarily even for a symplectic form, and can be odd for a Hermitian
  one.  `H(3,4)` realises rank 3; no symplectic board can.
* `|S|` is at most the number of points of `PG(U/rad U)`, which is `q+1` when
  `U/rad U` is 2-dimensional.  Hence a cap with `|S| >= q+2` spans the whole space and
  has `rank G_S = 4` exactly.

The last sentence is already `K1865`'s; it is a **gate** here, not a result.  What is
claimed as new is the lemma itself, the injectivity, and the census below.

## The span census

Every cap on every board, classified by `(dim span, rank of the Gram matrix)`.  The
`dim = 1` rows are the points.  The `2 x 2` rows are caps lying in a non-degenerate
2-space (in which all pairs of points are automatically non-orthogonal, so *every*
subset of size >= 2 is a cap).  The `3 x 2` rows are the degenerate 3-spaces: the
tangent hyperplanes `p^perp`, whose radical is `⟨p⟩` (`K1643` 定理 A(1)).


## Boards, rebuilt from the forms

| board | points | lines | f-vector | total faces |
|:--|--:|--:|:--|--:|
| doily | 15 | 15 | (15, 60, 80, 30, 6) | 191 |
| GQ(2,4) | 27 | 45 | (27, 216, 720, 1080, 648, 72) | 2763 |
| W(3,3) | 40 | 40 | (40, 540, 3240, 9450, 13824, 10080, 2880) | 40054 |
| H(3,4) | 45 | 27 | (45, 720, 5280, 19080, 34200, 29280, 11520, 1800, 200) | 102125 |

## Census

| board | dim span x rank | caps | by size |
|:--|:--|--:|:--|
| doily | 1 x 0 | 15 | 1:15 |
| doily | 2 x 2 | 80 | 2:60, 3:20 |
| doily | 3 x 2 | 60 | 3:60 |
| doily | 4 x 4 | 36 | 4:30, 5:6 |
| W(3,3) | 1 x 0 | 40 | 1:40 |
| W(3,3) | 2 x 2 | 990 | 2:540, 3:360, 4:90 |
| W(3,3) | 3 x 2 | 5760 | 3:2880, 4:2880 |
| W(3,3) | 4 x 4 | 33264 | 4:6480, 5:13824, 6:10080, 7:2880 |
| H(3,4) | 1 x 0 | 45 | 1:45 |
| H(3,4) | 2 x 2 | 960 | 2:720, 3:240 |
| H(3,4) | 3 x 2 | 2160 | 3:2160 |
| H(3,4) | 3 x 3 | 18160 | 3:2880, 4:5040, 5:5040, 6:3360, 7:1440, 8:360, 9:40 |
| H(3,4) | 4 x 4 | 80800 | 4:14040, 5:29160, 6:25920, 7:10080, 8:1440, 9:160 |

## The fibre trap

Cutting a tangent hyperplane into `q+1` fibres of `q` affine points each suggests
`C(q+1,k) q^k` caps per hyperplane.  It is wrong, and the measurement says by how
much: a fibre pick need not contain the radical, so its span can be a
2-dimensional complement of `⟨p⟩` inside the hyperplane instead.  At `k = 2` the
formula is not even qualitatively right, since a 2-cap spans a 2-space by
definition.

| board | 3-spaces | size k | naive `C(q+1,k) q^k` per 3-space | actual caps spanning it | total naive | total actual |
|:--|--:|--:|--:|--:|--:|--:|
| doily | 15 | 2 | 12 | 0 | 180 | 0 |
| doily | 15 | 3 | 8 | 4 | 120 | 60 |
| W(3,3) | 40 | 2 | 54 | 0 | 2160 | 0 |
| W(3,3) | 40 | 3 | 108 | 72 | 4320 | 2880 |
| W(3,3) | 40 | 4 | 81 | 72 | 3240 | 2880 |

## Facet intersections (external gates against `K2502`)

| board | maximal caps | maximum caps | max common points | pairs sharing >= 2 | pairs | lines: max common |
|:--|--:|--:|--:|--:|--:|--:|
| doily | 26 | 6 | 2 | 60 | 325 | 1 |
| GQ(2,4) | 288 | 72 | 4 | 11520 | 41328 | 1 |
| W(3,3) | 2970 | 2880 | 6 | 1438560 | 4408965 | 1 |
| H(3,4) | 4736 | 200 | 6 | 3247440 | 11212480 | 1 |


## What this round does not claim

* **The facet-intersection defect is not new.**  Round 119 (`K2502`) already measured
  it: the collinearity complex is linear on every board, the cap complex is not.  The
  numbers below are reproduced by an independent rebuild from the forms, which makes
  them external gates rather than results.
* **The corollary is not new.**  `K1865` states that caps of size `>= q+2` span the
  whole space; `K2175` already uses span signatures (on the rank-3 board `W(5,q)`).
* **The cap complex does not carry torsion.**  `K2111` computes `H_4 = Z^387`,
  `H_5 = Z^24`, `H_6 = Z` for `Delta(H(3,4))`: torsion-free.  The torsion in `Z/30`,
  `Z/9`, `Z/6` lives in the **group-fixed** complex `C^G` (`K2115`, `K2468`, `K2126`).
  A note carried into this round said "explain the torsion of the cap complex"; that
  premise was wrong and the question is re-posed on `C^G`, which is where the
  arithmetic mechanism of `K2501` actually acts.  This round does not attempt it.


## Verification

* `run.py`: 44 gates, 0 failed, 30.5 s.
* `test_capspan.py`: 18 tests.
* `mutate.py`: 5 mutants, 4 killed, 1 behaviourally **equivalent** (`len(row) == 2` -> `>= 1` cannot change behaviour, because `find_lines` iterates `i < j` so the two points are always distinct and the rref always has rank exactly 2).  An unmutated control passes every test class.
* artifact `output/capspan.json`, digest `d0a8dab5ce131a08a1d864d71f1f5f0312439015018deed6cbbd7bad421a66a1` over the artifact minus its runtime field; reproduced on two consecutive runs.
* Independent rebuild: all four published cap spectra, all four line counts, and
  all of round 119's facet-defect numbers (`26/288/2970/4736`, `2/4/6/6`,
  `60/11520/1438560/3247440`) are reproduced from the forms alone.
* **The generated-files gate is vacuous, and not because of this round.**
  `tools/knowledge/build.py` exits 1 on pre-existing broken local links in
  `research/log/` and aborts before writing, so `research/knowledge/generated/` has
  not been regenerated since 2026-11-20 for *any* item.  `git diff --exit-code --
  README.md research/knowledge/generated` therefore passes by having nothing to
  compare.  The broken links belong to other lanes and are not touched here.  The
  two items were instead checked structurally (required keys, relation vocabulary,
  relation targets exist, artifact roles in vocabulary, artifact paths exist): zero
  problems, 2,273 items scanned.

## Audit

* A corpus-ownership subagent scanned `research/knowledge/items/` and found that the
  planned headline (facet defect) was already `K2502`, the corollary already
  `K1865`, and the span-signature method already `K2175`.  The round was re-scoped
  because of that report rather than after publication.
* **No opencode audit this round.**  Both `opencode/deepseek-v4.1-flash-free` and
  `opencode/muse-ember-1.1-free` returned `Free usage limit reached` and exited 1,
  so `brief.md` is an unaudited statement of intent.  Nothing in it should be read
  as externally reviewed.