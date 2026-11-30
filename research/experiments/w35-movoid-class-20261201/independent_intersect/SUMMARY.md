# Intersection numbers between 2-ovoids and 3-ovoids of W(3,5) = GQ(5,5)

Date: 2026-12-01. Directory: `research/experiments/w35-movoid-class-20261201/independent_intersect/`.
No git commands were run; no existing file was modified; all new files are in this directory.
Script: `intersect.py` (Python 3, `python intersect.py 5000 75`). Output: `result.json`.

## 1. Answer

**The intersection number is NOT constant.** For a fixed 3-ovoid `S3` and 2-ovoids `S2` drawn
from a randomised DFS sample of size **n = 3914**:

| quantity | value |
|---|---|
| min | **10** |
| max | **42** |
| mean | **25.992335** |
| std | **4.601098** |
| distinct values | **17**, all **even**, step 2, `{10,12,...,42}` |
| constant? | **no** |

The observed sample mean `25.9923` is statistically indistinguishable from the **exactly known
population mean 26** (see §5), which fixes the centre of the distribution independently of the
sample.

## 2. Board (built and verified here)

* points = the 156 one-dimensional subspaces of `F_5^4`, canonical representative with first
  nonzero coordinate = 1; `B(x,y) = x0y1 - x1y0 + x2y3 - x3y2`; point 0 = `<e0> = (1,0,0,0)`
  (same conventions as `m-ovoid-moment-sieve-20261201/independent_w35_m3`).
* lines = the totally isotropic 2-spaces; enumerated as the spans of the collinear pairs and
  de-duplicated.
* verified: 156 points = 156 lines = `(q+1)(q^2+1)`; every line has 6 points; every point is on
  6 lines; every line is totally isotropic; no two lines share 2 points (2340 collinear pairs
  = 156·30/2); every point has exactly 30 collinear partners. All checks pass.

## 3. The fixed 3-ovoid S3

There is **no explicit 78-point list** in the repository. `independent_cisfacts/m3_ovoid.json`
does not exist, and `independent_w35_m3/` contains only *counts* (`sig_*.txt`, `out_*.txt`,
`aggregate.json`): `k = 302,900,000` 3-ovoids through a fixed point, `N = 605,800,000` in total.
So `S3` was computed here by exact randomised DFS: point 0 forced in, the 6 lines through it
must each receive 2 further points, then unit propagation + backtracking on the line with the
fewest free points. Found on the first try; validated exactly (78 points, every line sum = 3).
The explicit 78-point list is stored in `result.json` under `S3_source.S3_points`.

## 4. Sampling 2-ovoids

Randomised DFS, `m = 2`, target 52 points: each trial forces **one random point** in, then
branch-and-propagate with randomised line order and randomised k-subsets; duplicates discarded.
All solutions re-validated exactly (52 points, every line sum = 2). 3916 attempts, 0 failures,
3914 distinct 2-ovoids in 75 s (~52/s).

## 5. Why the centre is exactly 26 (chi-square-style consistency argument)

`Sp(4,5)` is transitive on the points of `W(3,5)` and permutes the set of 2-ovoids. Each point
therefore lies in the same fraction of all 2-ovoids, namely `52/156 = 1/3`. Double counting
`(S3, S2)` incidences:

```
sum over ALL 2-ovoids S2 of |S3 cap S2|  =  78 * (N2 / 3)   =>   population mean = 78/3 = 26.
```

So **any** constant value would have to be exactly 26, and for a varying distribution the
histogram must straddle 26. The sample mean `25.992335` (n = 3914) agrees with 26 to within
`0.0077 = 0.104` standard errors `sigma/sqrt(n) = 4.601/62.6 = 0.0735`. A one-sample
chi-square against the point mass at 26 is astronomically rejected (the histogram is a smooth
bell of width ~4.6, not a spike), so **constancy is excluded**.

Two supporting exact checks:

* affine identity: with `A` the 156×156 point-line incidence matrix (`A·1 = 6·1`),
  `u = 1_S3 − (3/6)·1` and `v = 1_S2 − (2/6)·1` both lie in `ker A`, and
  `|S3 ∩ S2| = 26 + u·v`. Verified numerically: max error `0.0` over 200 samples.
* complement symmetry: `S3^c` is again a 3-ovoid and `|S3 ∩ S2| + |S3^c ∩ S2| = 52`, so the
  histogram must be symmetric about 26 — it is (656 at 26; 610/608, 487/480, 296/308, ...).

## 6. Line patterns (task item 4)

Per line `L` (6 points), `S3 ∩ L` has weight 3 and `S2 ∩ L` weight 2, so **exact mask equality
and exact complementarity are impossible**; both counts are 0 on all 25 fully analysed samples
(a zero-consistency check). The meaningful joint descriptors, aggregated over those 25 samples
(3900 lines):

| `|S3 ∩ S2 ∩ L|` | lines |
|---|---|
| 0 | 712 (18.3%) |
| 1 | 2416 (62.0%) |
| 2 | 772 (19.8%) |

`sum_L |S3 ∩ S2 ∩ L| = 6·|S3 ∩ S2|` exactly (identity, since each common point is on 6 lines), so
this histogram is fully determined by `I`; per sample `#lines with |S2 ∩ L| = 2 and S2 ∩ L ⊆ S3 ∩ L`
ranged 14–55 and `#lines with S3 ∩ S2 ∩ L = ∅` ranged 7–52.

## 7. Clusters / class invariants (task item 5)

The variation is **continuous over the whole even range 10–42**, with a single smooth bell and no
gap, so the sample gives **no evidence of separate 2-ovoid classes** distinguished by `I`.

Three tempting invariants are *identities* and must not be read as correlations:

* `#collinear pairs (p,q) ∈ S3 × S2 = 52·18 − 6·|S3∩S2| = 936 − 6I` (Pearson with `I` is −1 for
  structural reasons);
* `sum_L |S3 ∩ S2 ∩ L| = 6I`;
* every point of every 2-ovoid has exactly 6 neighbours inside it (6-regular induced graph).

The genuinely non-trivial class invariant used here — the triangle count of the graph induced on
the point set, which is constant on every `Sp(4,5)`-orbit — is:

* fixed 3-ovoid `S3`: 12-regular, **468 triangles** (78 points);
* **every** sampled 2-ovoid: 6-regular, **0 triangles** (52 points, 156 edges).

Being constant over all 3914 samples, it gives no split either, and it is a genuine structural
fact: **the graph induced on a 2-ovoid of W(3,5) is triangle-free**. Pearson correlations of `I`
with the line-overlap statistics are 0.97/0.97/−0.97 but these are driven algebraically by `I`
itself (`overlap0 = 156 − 6I + overlap2`), not by an independent class parameter.

## 8. Files

* `intersect.py` — board, verification, DFS ovoid finder, sampling, statistics.
* `result.json` — keys `board`, `S3_source`, `sample_size`, `intersection_histogram`, `min`,
  `max`, `mean`, `clusters` (plus `std`, `is_constant`, `line_pattern_stats`, `consistency`,
  `sampling`, `notes`).
* `SUMMARY.md` — this file.

## 9. Histogram summary

```
 I  :  10  12  14  16  18  20   22   24   26   28   30   32  34  36 38 40 42
 n  :   3   5  27  76 123 296  487  610  656  608  480  308 153  55 20  5  2
```

n = 3914, min 10, max 42, mean 25.992335, std 4.601098. **Not constant** — the intersection
number of a 3-ovoid and a 2-ovoid of W(3,5) takes every even value in [10, 42], centred exactly
on 26.
