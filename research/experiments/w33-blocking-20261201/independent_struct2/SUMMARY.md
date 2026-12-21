# Minimum blocking sets of W(3,3): structural characterisation

Independent experiment `w33-blocking-20261201/independent_struct2`.
No existing file was modified; no git command was run.  All new files are in this
directory.

## Inputs read

| file | content | used for |
|---|---|---|
| `../independent_dual/result.json` | explicit list of 360 minimum sets on a **dual Q(4,3) board** (W-point = Q-line, W-line = pencil) | exact family comparison (different point ordering) |
| `../independent_near/result.json` | **counts only** (`blocking_counts["11"] = 360`, all 360 verified blocking); it contains **no explicit list** of the 360 sets, contrary to the task note | consistency check |
| `../independent_maxset/result.json` | explicit list of the 360 **maximum 29-point line-free sets**, on the **same point/line ordering** as the board built here | exact family comparison via complements |

The explicit 360-set list therefore comes from `independent_dual` (and the
complementary list from `independent_maxset`); `independent_near` supplies an
independent count and blocking verification but no list.

## 1. Board construction and verification

Points: the 40 one-dimensional subspaces of `F_3^4`, canonical representative
(first non-zero coordinate 1), lexicographic.  Lines: the 40 totally isotropic
2-spaces.  Form: `B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 3)`.

Verified (`result.json → board.checks`): 40 points, 40 lines, 4 points per line,
4 lines per point, 160 flags, any point pair on at most one line, the GQ axiom
(for a point `P` off a line `L` exactly one point of `L` is collinear with `P`),
and point graph `srg(40,12,2,4)` (degree 12, λ = 2, μ = 4).

## 2. τ and the 360 sets, recomputed

Uncovered-line bitmask branching, budget 11, prune `uncovered > 4*budget`, branch
on the lowest-index uncovered line, duplicate-free via a set of 40-bit masks:

* budget 10: **0** sets (2125 nodes),
* budget 11: **360** sets (132797 nodes, 0.12 s), all of size 11 and all blocking,
* τ = 11.

Cross-check at size 12: the 360 sets have `360*29 = 10440` distinct one-point
extensions, and a budget-12 run exhibits exactly **40** blocking 12-sets with no
blocking 11-subset, giving `10440 + 40 = 10480`, which equals both
`independent_near`'s `blocking_counts["12"]` and `independent_maxset`'s
`count_at_max_minus_1`.  This is recorded as `counts_by_exact_size` in
`result.json`.

## 3. Family comparison

`family_matches_others = true`.

| source | explicit list | ordering | result |
|---|---|---|---|
| `independent_dual` | yes (360) | different (Q(4,3) dual model) | explicit point-graph isomorphism (anchored 0→0, lines map to lines) gives **exact equality, 360/360** |
| `independent_maxset` | yes (360 max 29-sets) | identical board ordering | complements are **exactly** the 360 sets, 360/360 |
| `independent_near` | no list | — | count 360 and "all 360 blocking" agree; also its 12-count 10480 matches |

## 4. Invariants (identical for every one of the 360 sets)

* **Line-intersection histogram** `(n0,n1,n2,n3,n4) = (0,36,4,0,0)`:
  36 lines meet `C` in 1 point, 4 lines in 2 points, none in 0, 3 or 4.
* **Line-degree multiset** `{0^3, 1^8}`: over the 11 points of `C`, 8 have
  exactly one other point of `C` collinear with them and 3 have none.  (Because
  there are no 3 collinear points, this equals the number of lines through the
  point meeting `C` in ≥ 2 points.)
* **Contains a whole line**: no (0/360).
* **Union of two disjoint 4-cliques** in the collinearity graph: no (0/360);
  indeed there is no 4-clique at all.
* **Mutually collinear** pairs / triples / quadruples: **4 / 0 / 0**.
* Induced collinearity graph on `C`: **4K2 + 3K1** (4 disjoint edges + 3
  isolated vertices).
* **Point-intersection profile**: with `H_P = perp(P)\{P}` (the 12 points
  collinear with `P`), the values of `|C ∩ H_Q|` over the 40 points `Q` are
  `8` (1 point), `5` (4 points), `4` (24 points), `1` (8 points), `0`
  (3 points) — the same multiset for all 360 sets.

## 5. Structure theorem

Notation: `perp(X)` is the polar subspace of `X` (for a point `P` it is the polar
plane, 13 points; for a 2-space `U` it is a 2-space, 4 points).  Call a
2-dimensional subspace a **projective line**; a line of W(3,3) is a *totally
isotropic* 2-space.

> **Theorem.** The minimum blocking sets of W(3,3) are exactly the 11-sets
>
> `C(P,U) = (perp(P) \ (U ∪ {P})) ∪ (perp(U) \ {P})`
>
> where `P` is a point and `U` is a projective line contained in `perp(P)` with
> `P ∉ U`.  For each `P` there are 9 such `U`, and the map `(P,U) ↦ C(P,U)` is a
> bijection onto the 360 sets; each `C` has a unique representation.

Equivalent descriptions:

* `C = (perp(P) symdiff perp(U)) \ U`;
* `C = (polar plane perp(P) minus the projective line U and the point P)
  ∪ (the 3 points of perp(U) other than P)`;
* `C` is obtained from the 12-point blocking set `H_P = perp(P)\{P}` by deleting
  the 4-point projective line `U` (with `P ∉ U`) and adding the 3 points of
  `perp(U)\{P}`.

Note that `U` is a projective line, **not** a line of W(3,3): it is
non-isotropic and contains no two collinear points.  Its polar `perp(U)` is also
a non-isotropic projective line, and `perp(P) ∩ perp(U) = {P}`.

**Why this holds.**

* *Size and disjointness*: `P ∉ U ⊂ perp(P)` gives `P + U = perp(P)` (a
  3-space), so `perp(P) ∩ perp(U) = perp(P+U) = P`; hence
  `(perp(P)\{P})\U` and `perp(U)\{P}` are disjoint, of sizes 8 and 3, total 11.
* *Blocking*: a line through `P` meets `C` in the two chosen points on it.  A
  line `M` not through `P` meets `perp(P)` in exactly one point `q`
  (GQ axiom).  If `q ∉ U` then `q ∈ C`.  If `q ∈ U`, the line `M` is one of the
  3 lines through `q` other than `Pq`; the 3 points of `perp(U)\{P}` are each
  collinear with `q` and pairwise non-collinear, so they determine exactly those
  3 lines.  Hence every line is met.
* *Exhaustion*: the forward construction produces 360 distinct blocking 11-sets
  (verified), and the exhaustive search finds exactly 360 blocking 11-sets, so
  the two families coincide.
* *Combinatorial type*: on each of the 4 lines through `P`, `C` contains exactly
  the 2 points different from `P` and the omitted point `q`; the 4 omitted
  points are exactly `U`.  The 3 remaining points are `perp(U)\{P}` and are
  isolated in `C`.  Hence the 4K2+3K1 shape, the 4 concurrent pair-lines, and
  the line histogram `(0,36,4,0,0)`.

**Example.**  `P = 24 = (1,1,0,2)`, `U = {10,16,22,37}`, `perp(U)\{P} = {1,27,30}`:

```
C = {0,1,11,12,17,18,23,27,30,38,39}
pair lines (through P=24): {0,22,23,24}, {10,18,24,39}, {11,17,24,37}, {12,16,24,38}
omitted point on each:      22, 10, 37, 16   (= U)
extras:                     1, 27, 30       (= perp(U)\{P})
```

**Complement.**  `L = V \ C = (V \ (perp(P) ∪ perp(U))) ∪ U ∪ {P}` (24+4+1 = 29
points) is a maximum line-free set.  It is *not* a cap: the 36 lines meeting `C`
once carry 3 points of `L`, and the 4 lines through `P` carry 2.  Thus the
suggested "complement of a plane-minus-a-point (12 points) plus something" shape
does not occur.

## 6. Hypotheses (a)–(e)

| # | hypothesis | verdict | evidence |
|---|---|---|---|
| (a) | every minimum set is a union of a line and something (e.g. 2 lines + 3 points) | **False** | 0/360 contain a whole line (max intersection with a line is 2), so no "line + points" decomposition exists; 0/360 contain 2 disjoint lines. True decomposition: `(polar plane minus projective line U minus P) ∪ (3 points of perp(U))`. |
| (b) | `C` is a dual-sense cap, complement of a recognisable 29-set (e.g. plane-minus-a-point plus something) | **False** | `C` itself is a cap (no 3 collinear, 0/360), but `C` is contained in no `H_P` (0/360), so the "plane-minus-a-point" shape fails. The complement is exactly `L = (V\(perp(P)∪perp(U))) ∪ U ∪ {P}`; it has 36 three-point lines, so it is not a cap. |
| (c) | some 11-set is `H_P` minus one point (`H_P = P^⊥\{P}`, 12 points) | **False** | 0/360 satisfy `C ⊂ H_P`. Deleting one point `q` from `H_P` leaves every line through `q` not through `P` uncovered, so no 11-subset of `H_P` blocks. What is true: each `C` meets exactly one `H_P` in 8 points, misses a projective line `U` there, and adds `perp(U)\{P}` (3 points). |
| (d) | every 11-set is contained in exactly one, or several, of the 40 `H_P` | **False** | the containment count is 0 for all 360 (neither one nor several). The correct uniqueness: each `C` has a **unique** `P` with `|C∩H_P| = 8` (360/360), and then `H_P\C = U`, `C\H_P = perp(U)\{P}`. |
| (e) | all 360 form one orbit under Sp(4,3) | **True** | explicit enumeration of all 51840 matrices of Sp(4,3), all preserving `B`; the orbit of one `C` has 360 elements (= the whole family), stabiliser 144 in Sp(4,3) (72 in PGSp(4,3) = Sp/{±I}); 360·144 = 51840. |

Additional verified facts: all 360 have the same combinatorial type
(`uniform_combinatorial_type`); all 360 are caps; the structure formula is a
bijection; no set contains a line or is a union of two disjoint 4-cliques.

## 7. Orbit and stabiliser

| quantity | value |
|---|---|
| group order `|Sp(4,3)|` | 51840 |
| effective group `PGSp(4,3) = Sp(4,3)/{±I}` | 25920 |
| orbit of one minimum blocking set | **360** (= all of them) |
| stabiliser in `Sp(4,3)` | **144** |
| stabiliser in `PGSp(4,3)` | **72** |

Check: `orbit × stabiliser = 360 × 144 = 51840 = |Sp(4,3)|`.

## 8. Files and reproduction

* `compute_struct2.py` — self-contained computation (board, search, family
  comparison, invariants, structure, orbit); runtime ≈ 4.2 s.
* `result.json` — machine-readable output with the requested keys
  (`board`, `tau`, `count_minimum`, `family_matches_others`,
  `line_intersection_histogram`, `line_degree_histogram`, `hypotheses`,
  `orbit_size`, `stabiliser_size`) plus the structure and family-match details.
* `explore1.py`, `explore2.py`, `explore3.py` — exploratory scripts kept for
  provenance (same results).

Reproduce with:

```sh
python research/experiments/w33-blocking-20261201/independent_struct2/compute_struct2.py
```

## 9. Caveats

* `independent_near/result.json` has no explicit 360-set list, only counts; the
  exact family comparison is against `independent_dual` (explicit) and
  `independent_maxset` (explicit complements).  The near counts agree.
* We did not finish an independent enumeration of *all* 11-caps (the exhaustive
  cap search was aborted as unnecessary).  We verified that all 360 minimum
  blocking sets are caps; we do **not** claim that every 11-cap blocks.
* `U` and `perp(U)` are projective lines (2-dimensional subspaces); they are not
  lines of W(3,3).
