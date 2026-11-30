# The complete K ladder of W(3,3) = GQ(3,3)

Independent recomputation of

> **K(s) = max { |S| : S ⊆ points, |S ∩ L| ≤ s for every line L }**,  s = 0,1,2,3,4

against the counting ceiling `floor(40·s/4) = 10·s`.

Board: points = the 40 one-dimensional subspaces of F_3^4; form
`B(x,y) = x0·y1 − x1·y0 + x2·y3 − x3·y2 (mod 3)`; lines = the 40 totally isotropic
2-spaces (4 points each, 4 lines through each point).

Everything in this directory is written from scratch (`w33_board.py`,
`w33_search.py`, `w33_ladder.py`); no module of another experiment directory is
imported. Reproduce with `python w33_ladder.py` (≈4 s).

## Ladder

| s | ceiling 10s | K(s) | ceiling attained | # sets attaining K(s) | # sets with exactly s per line | defect |
|---|-------------|------|------------------|-----------------------|--------------------------------|--------|
| 0 | 0 | **0** | yes | 1 (∅) | 1 | 0 |
| 1 | 10 | **7** | **no** | 2880 | 0 | 3 |
| 2 | 20 | **20** | **yes** | 432 | 432 | 0 |
| 3 | 30 | **29** | **no** | 360 | 0 | 1 |
| 4 | 40 | **40** | yes | 1 (all points) | 1 | 0 |

Counting ceiling and its meaning: each point lies on 4 lines, so

```
sum over the 40 lines of |S ∩ L| = 4·|S| ≤ 40·s   ⟹   |S| ≤ 10·s,
```

and equality holds **iff every line meets S in exactly s points**. Hence the ceiling
`10·s` is attained exactly when a set with constant line-intersection s exists — this
is the key structural point, and it is what decides the whole ladder.

## Why s = 1 stops at 7

`|S ∩ L| ≤ 1` for all lines means S is a partial ovoid (no two of its points
collinear). The ceiling 10 would require exactly one point of S on each of the 40
lines, i.e. an **ovoid of size 10**. An independent max-clique computation on the
non-collinearity graph (27-regular on 40 vertices; two points adjacent iff
`B(p,q) ≠ 0`) gives

* ω = **7** (2880 maximum cliques, and 40055 partial ovoids in total:
  sizes 1,40,540,3240,9450,13824,10080,2880),
* and a direct exhaustive search for sets meeting every line exactly once finds **0**
  of them.

So no ovoid of size 10 exists and the ladder drops from the ceiling 10 to **K(1) = 7**
(defect 3). A witness: points `[0,1,2,9,18,27,36]` (28 lines met once, 12 lines
missed, as required by 7·4 = 28 incidences).

## Why s = 3 stops at 29

`|S ∩ L| ≤ 3` for every line is equivalent to: the complement T = P ∖ S meets every
line, i.e. T is a **blocking set**. Complementation is a bijection, so

```
K(3) = 40 − τ,      τ = minimum size of a blocking set.
```

* Lower bound τ ≥ 11: a blocking set has 4|T| incidences covering 40 lines, so
  |T| ≥ 10; |T| = 10 would meet every line in exactly one point, i.e. be an ovoid of
  size 10 — which does not exist (previous section).
* Upper bound τ ≤ 11: the explicit family
  `C(P,U) = (perp(P) ∖ (U ∪ {P})) ∪ (perp(U) ∖ {P})`, P a point and U one of the 9
  projective lines inside the 13-point plane perp(P) with P ∉ U, produces exactly
  **360** distinct 11-sets, all blocking.

Hence τ = 11 and **K(3) = 29**. The ceiling 30 would need exactly 3 points of S on
every line; its complement would then be a 10-point blocking set with exactly one
point per line, i.e. again a nonexistent size-10 ovoid — the same obstruction one
level up (defect 1). All 360 complements are verified to be 29-sets with at most 3
points per line; an exhaustive minimum-blocking-set search (132797 nodes) independently
reproduces exactly the same 360 sets, so the count is complete. A witness:
`[0,1,2,3,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31]`
(36 lines with 3 points, 4 lines with 2; 36·3 + 4·2 = 116 = 4·29).

## s = 2: the ceiling is attained (hemisystems exist)

`|S ∩ L| ≤ 2` means no 3 collinear points. The ceiling 20 demands exactly 2 points on
every line, i.e. a **hemisystem**. Such sets exist: **432** of them, found twice by
independent methods that agree exactly.

1. Exact-cover search with the forced branching "fill a deficient line completely"
   (every line of a solution has exactly 2 points), 0.4 s.
2. Linear algebra: for a hemisystem, `y = 2·1_S − 1 ∈ {±1}^40` satisfies
   `(A + 4·I)·y = 0`, where A is the adjacency matrix of the collinearity graph
   srg(40,12,2,4). `rank(A+4I) = 25`, so the kernel is 15-dimensional; all 2^15 = 32768
   sign patterns on the 15 free coordinates were enumerated and exactly **432**
   produced a ±1 kernel vector — each of them a hemisystem, none missing.

The 432 sets form 216 complementary pairs (S and P ∖ S are both hemisystems). So
**K(2) = 20 has no gap**, unlike s = 1 and s = 3. A witness:
`[1,2,3,5,6,9,10,12,14,15,17,19,20,23,24,26,27,28,31,32]` (all 40 lines exactly 2).

## s = 0 and s = 4

* s = 0: only the empty set (the lines cover all points); ceiling 0, attained.
* s = 4: vacuous — every subset of the 40 points is allowed; K(4) = 40, one set.

## What was verified (all computations are exact and exhaustive)

1. Board model: 40 points / 40 lines, 4 points per line, 4 lines per point, two points
   on at most one line, collinear ⟺ B(p,q) = 0, collinearity graph srg(40,12,2,4)
   (λ = 2, μ = 4), perp(point) a 13-point plane, polarity an involution on the 130
   projective lines with the 40 GQ lines as the self-perpendicular ones.
2. s = 1: max clique of the non-collinearity graph = 7 with 2880 maximum cliques
   (two independent routines: Bron–Kerbosch with pivoting and full clique
   enumeration); exhaustive "exactly 1 per line" search returns 0, so the ceiling 10
   is provably unreachable.
3. s = 2: 432 hemisystems by exact-cover search and 432 by the −4 eigenspace
   enumeration; the two solution sets are identical; complementary closure checked.
4. s = 3: the 360-set family regenerated and checked (size 11, blocking, distinct), all
   complements checked (size 29, ≤3 per line), exhaustive minimum-blocking-set search
   confirms completeness, and the "exactly 3 per line" search returns 0, so 30 is
   impossible.
5. Counting identity `4|S| = Σ_L |S ∩ L|` checked against every witness histogram
   (e.g. 36·3 + 4·2 = 116 = 4·29 for the s = 3 witness).

Cross-check: 7 (max partial ovoid, 2880 of them) and 11 = τ (360 minimum blocking
sets) agree with the earlier `w33-ovoid-20261201` and `w33-blocking-20261201`
experiments, which were used only as a comparison target, not as input.

## Files

| file | content |
|------|---------|
| `w33_board.py` | independent construction and verification of W(3,3) |
| `w33_search.py` | max-clique, exact-line-intersection and minimum-cover searches |
| `w33_ladder.py` | drives everything, writes `result.json` |
| `result.json` | machine-readable ladder: `s_values`, `ceilings`, `K`, `attained`, `count_attaining`, `count_exact_s`, `witness`, `details`, `notes` |
