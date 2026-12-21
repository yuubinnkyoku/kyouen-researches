# PROOF11 — the DUAL BLOCK GRAPH axis for a 3-ovoid of W(3,7) (BLP Q9.1)

**Question attacked.** For a hypothetical 3-ovoid `S` of `W(3,7)` (`|S| = 150`, every one of the
400 lines meets `S` in exactly 3 points) let `C` be the **block graph on the 400 lines**:
`L ~ L'` iff `L ∩ L'` contains a point of `S`. `C` is 21-regular with 4200 edges and
`λ_min(C) = -3` with multiplicity exactly 250 (K1523 Thm I). Do the classification theories of
graphs with least eigenvalue `≥ -3` constrain `C`, and do they conflict with the rest of the data?

**Verdict (summary).** **No.** The classification route is *structurally* unable to exclude `C`,
and I prove why. Two further facts make the axis definitively blind: (i) every dual invariant is a
re-encoding of a primal one (the same matrix `B` seen from the other side), and (ii) `C` *determines*
`S`, so classifying `C` is not a relaxation. The one non-vacuous part of the ledger is exactly the
part already known on the `G` side (Theorem H/I, K1524). Details, with labels:

| label | statement | status |
|---|---|---|
| P0 | correct algebra of `spec(C)`; `mult(-3) = b − rank B = 250` is automatic | PROVED |
| P1 | `C` is the 2-section of a PLS of order (7,2): the 150 `K_8` form a partition of `E(C)`, all maximal | PROVED |
| P2 | every triangle of `C` is a "star"; `T = 8400 = 150·C(8,3)`; all `K_j` forced | PROVED |
| P3 | `P2` agrees with `tr(A_C³)/6` read off the spectrum ⇒ 3rd dual moment is blind | VERIFIED |
| P4 | CGSS (`λ_min ≥ -2`) does not apply; `C` is not a generalized line graph | PROVED |
| P5 | there is no classification for `λ_min ≥ -3`; the Gram matrix has **non-negative** off-diagonals | PROVED |
| P6 | `C` determines `S` ⇒ classifying `C` *is* the 3-ovoid problem (no relaxation) | PROVED |
| P7 | an explicit non-geometric design with the exact parameters: shows which ledger items are vacuous | VERIFIED |
| P8 | new rigorous inequality `Σλ⁴ ≥ 48,267` (K1524 had 45,272) | PROVED |
| P9 | calibration on the real m-ovoids of W(3,7) and W(3,5) | VERIFIED |

Script: `blocks.py` (independent rebuild of `W(3,q)` from the symplectic form on `F_q⁴`; no repo
geometry code imported). Output: `blocks_out.json`, `run.log`.
Run: `uv run --with numpy python blocks.py`.

---

## P0. The algebra (PROVED) — and why 250 is not information

`B` = 150×400 incidence matrix (points of `S` × lines of `W(3,7)`), `B_{pL} = [p ∈ L]`.
Since two distinct lines of a GQ meet in at most one point,

```
(BᵀB)_{LL'} = |S ∩ L ∩ L'| = 3 if L = L', 1 if L ∩ L' ∩ S ≠ ∅, 0 otherwise
            ⇒  BᵀB = A_C + 3 I                     (Gram matrix, PSD)
(BBᵀ)_{pp'} = #lines through p and p' = 8 if p = p', 1 if p ~ p' (collinear), 0 else
            ⇒  BBᵀ = A_G + 8 I ,   G = W[S]  (16-regular on 150 vertices)
```

`BᵀB` and `BBᵀ` share their nonzero spectrum, hence

```
spec(C) = { λ_i + 5 : i = 1..150 }  ∪  { (-3)^250 } ,      λ_i ∈ spec(G),  λ₁ = 16 → 21.
```

*`λ_min(C) = -3` with multiplicity `b − rank B = 400 − 150 = 250`* — this is a **general identity**:
for the 2-section of any partial linear space with constant replication `r` and `b` blocks,
`λ_min ≥ −r` and `mult(−r) = b − rank B`. So the famous "multiplicity 250" is *not* an extra
constraint; it is exactly `rank B = |S|` (equivalently `λ_min(G) > −8`, i.e. `mult(−8) = 0` on the
`G` side, K1524). Consistency of the traces (`tr(A+3I)^k`, exact):

```
tr M = 1200 = 400·3 ✓     tr M² = 12000 = 400·9 + 2·4200 ✓     tr M³ = 136800
```

with `M = A_C + 3I`, using `Σλ = 0, Σλ² = 2400 (=2|E(G)|), Σλ³ = 2400 (= 6·400 triangles of G)`.

## P1. `C` is the 2-section of a partial linear space of order (7,2) (PROVED)

For `p ∈ S` the 8 lines through `p` pairwise meet at `p`: a clique `K_8`. Two distinct lines meet in
at most one point, so **each edge of `C` lies in exactly one of these cliques**:

```
150 · C(8,2) = 150·28 = 4200 = |E(C)| ✓        each line is on 3 such cliques ⇒ deg = 3·7 = 21 ✓
```

Each `K_8` is **maximal**: if `L'` is adjacent to all 8 lines through `p`, its 3 points of `S` must
cover 8 of those lines, but a point of `S` collinear with `p` lies on exactly one line through `p`,
so 3 points cover at most 3 — impossible unless `L'` is one of the 8. Hence:

> **`C` is precisely the point graph (2-section) of the dual partial linear space**
> `D = (points := the 400 lines of W(3,7); blocks := the 150 points of S, block(p) := the 8 lines
> through p)`, a PLS with `v_D = 400`, `b_D = 150`, block size `k = 8`, replication `r = 3`,
> `λ ≤ 1`; its dual `D*` is the partial triple system `(S, secant traces)` with `v = 150, b = 400,
> r = 8, λ = 1` (K1523 Thm H).

Equivalently: `C` is a "**line graph of a linear 8-uniform hypergraph**" (edge set partitioned by
150 cliques of size 8, each vertex in 3). This is the exact `-3` analogue of `λ_min ≥ -2` line
graphs — but with block size 3, not 2, which is the whole difference (see P5).

## P2. There are no "scalene" triangles (PROVED) — `T = 8400` exactly

A triangle `{L₁,L₂,L₃}` gives `p = L₁∩L₂`, `a = L₁∩L₃`, `b = L₂∩L₃`, all in `S`. If `p = a` then
`L₂, L₃` both pass through `p`, so `b = p`: the triangle is a **star** at `p`. Suppose `p, a, b` are
distinct. Then `p ⊥ a` (both on `L₁`), `p ⊥ b` (both on `L₂`), `a ⊥ b` (both on `L₃`), i.e. `p,a,b`
are pairwise collinear. In a GQ, three pairwise collinear points lie on a common line (a point off a
line is collinear with at most one point of it). That line contains `p` and `a`, hence is `L₁`, so
`b ∈ L₁ ∩ L₂ = {p}` — contradiction. Therefore

```
T(C) = 150 · C(8,3) = 150 · 56 = 8400 .
```

Same argument with cliques: any clique of size `≥ 3` contains an edge, hence lies in that edge's
unique `K_8`, hence is inside a `K_8`. So `ω(C) = 8` and

```
K_j(C) = 150 · C(8, j)   for j = 3..8 :  8400, 10500, 8400, 4200, 1200, 150 .
```

## P3. The 3rd dual moment is blind (VERIFIED)

Reading `T` off the spectrum (`tr M³ = 6T + 9·tr A_C² + 27·400` with `tr A_C² = 8400`):

```
T_spec = (136800 − 75600 − 10800)/6 = 8400 = 150·56   ✓ (same as P2)
```

So the triangle count, the 3-clique count, and in fact all `K_j` counts, carry **no information
beyond the spectrum + the clique partition**. (A new entry for the blindness ledger K1516.)
Calibration P9 confirms `T = |S|·C(q+1,3)` on 8 real m-ovoids (`q=7, m=2`: 5600;
`q=7, m=4`: 11200; `q=5, m=3`: 1560).

## P4. The `-2` classification is inapplicable (PROVED)

CGSS (Cameron–Goethals–Seidel–Shult 1976, *Line graphs, root systems, and elliptic geometry*):
a connected graph with `λ_min ≥ -2` is a generalized line graph or is represented in `E₈` and has at
most 36 vertices. Consequences here:

* generalized line graphs have `λ_min ≥ -2`; `λ_min(C) = -3` ⇒ **`C` is not a generalized line graph**;
* `C` has 400 vertices ⇒ `C` is not one of the `E₈` exceptions either;
* so *no* theorem from the `-2` theory (line graphs, generalized line graphs, root systems
  `A_n, D_n, E₆, E₇, E₈`, the 573 exceptional graphs) says anything about `C`.

## P5. There is no classification for `λ_min ≥ -3` — and none can exist (PROVED)

The mechanism that makes `-2` classifiable is the **sign** of the inner products. For
`λ_min ≥ -2` the Gram matrix `A + 2I` has entries `0, ±1` off the diagonal, so the vectors *are
roots* and generate one of finitely many root lattices. Here

```
A_C + 3I = Gram of 400 vectors u_L ∈ R^150,  ‖u_L‖² = 3,  ⟨u_L,u_L'⟩ ∈ {0, 1}
```

— **all off-diagonal inner products are non-negative** (no `-1` anywhere). There are no roots, no
root system, hence no "root system rank" to compute for `C`: the honest object is the rank-150
integral lattice `L = im(Bᵀ) ⊆ Z^150` generated by the 400 weight-3 `0/1` vectors, with Gram matrix
`A_C + 3I` (the "3-lattice" of the recent theory of graphs with `λ_min ≥ -3`; the known structural
result there is *2-integrability for large minimal degree* — a representability statement, not a
classification).

Three independent reasons why no classification can exist, each of which already contains `C`:

1. **Every 2-section of a linear 3-uniform hypergraph has `λ_min ≥ -3`** (`BᵀB ⪰ 0`, diagonal 3).
   That family is infinite and unclassifiable, and `C` is a member of it.
2. It also contains triangle-free graphs with `λ_min = -3` (e.g. the Clebsch graph, 16 vertices,
   5-regular, spectrum `5, 1^10, (-3)^5`), so even "clique-partitioned" and "triangle-free" strata
   do not collapse to a list.
3. The sharpened recent results (Woo–Neumaier for `λ_min ≥ -1-√2 ≈ -2.414`; the
   Greaves–Koolen–Munemasa–Szőllősi-type theory of graphs with smallest eigenvalue in `[-3,-2)`)
   live strictly inside the interval or at bounded structure. `C` sits at the **endpoint**
   `λ_min = -3` with a 250-dimensional eigenspace — outside the hypotheses of all of them.

## P6. The dual axis is not a relaxation (PROVED)

`C` determines `S` completely: from `C` alone the 150 cliques of P1 are recoverable (they are the
maximal cliques), they are the 150 points of `S`, and incidence is "line `L` is on point `p` iff
`L ∈ K_8(p)`". Hence

```
S  ↦  C      is injective up to Aut(W(3,7)) ,
```

so **any classification theorem strong enough to exclude `C` is a classification of the dual PLS
`D`, i.e. exactly a solution of the 3-ovoid problem** — no relaxation, no extra leverage. This is
the structural reason the whole dual route is blind: `C` and `G = W[S]` are the two sides of the
*same* matrix `B` (`BᵀB` vs `BBᵀ`), so the dual moments are literally the primal moments re-indexed.

## P7. What is vacuous and what actually bites (VERIFIED — with an honest negative)

To test whether the dual ledger is *merely* a re-encoding (P0/P3) or whether some item is a real
constraint, I built a linear 8-uniform, 3-regular hypergraph `D₀` with the exact design parameters
of `D` and computed its 2-section `C₀`:

```
points (x,y) ∈ Z₅₀ × Z₈  (400) ,  blocks B_{t,c} = {(c + t·j mod 50, j) : j = 0..7},
t ∈ {0,1,2}, c ∈ Z₅₀  (150 blocks; every point in exactly 3; two blocks meet in ≤ 1 point).
```

Measured (`blocks.py` PART C): linear ✓, `k = 8` ✓, `r = 3` ✓, `C₀` 21-regular, `|E| = 4200` ✓,
150 8-cliques covering `E(C₀)` ✓, `λ_min = -3` ✓, `A+3I = BBᵀ` verified entrywise. **But:**

```
rank B = 147 (≠ 150)  ⇒  mult(-3) = 253 (≠ 250)     [the 3 parallel classes give Σ_c χ_{B_{t,c}} = 1]
T = 9600  (> 8400): there ARE "scalene" triangles of blocks ⇒ P2 is a genuine restriction
ω(C₀) = 22, K₄ = 15986  (≠ 10500 = 150·C(8,4))
G-side moments: Σμ = -800, Σμ² = 8800, Σμ³ = -41600, Σμ⁴ = 668000
        (vs required Σμ = 0, Σμ² = 2400, Σμ³ = 2400, and 45272 ≤ Σμ⁴ ≤ 75992)
```

So the ledger splits cleanly:

* **vacuous** — the design parameters `(v,b,k,r) = (400,150,8,3)` together with 21-regularity and a
  partition of `E` into 150 8-cliques: realized by a non-geometric object;
* **binding** — `mult(-3) = 250` (⟺ `rank B = 150` ⟺ the 150 point-vectors of `S` are `R`-linearly
  independent ⟺ `mult(-8) = 0` for `G`), the no-scalene-triangle theorem (P2), and the 4th-moment
  window. **All three are `G`-side conditions already in the ledger** (K1523 Thm H/I, K1524 Thm R).

**Honest caveat:** I did *not* produce a non-geometric object meeting the binding part as well.
So the correct claim is not "the full ledger is realized off-geometry" but the weaker, sufficient
one: *the only non-vacuous dual constraints are literally the known primal ones*, hence the dual
axis supplies no new constraint. Constructing a "full fake" (a `v=150, b=400, r=8, λ=1` partial
triple system with no pairwise-intersecting triple of blocks, full rank, and the right 4th moment)
is a concrete open sub-problem — see the verdict.

## P8. A new rigorous inequality (PROVED)

Put `c_{LL'} = |N(L) ∩ N(L')|`. For adjacent lines `c = 6` (P2: a common neighbour must pass through
the common point of `S`). Counting length-2 paths,

```
Σ_{pairs} c = 400·C(21,2) = 84000,   adjacent pairs: 4200·6 = 25200
⇒ Σ_{non-adjacent} c = 58800  over  75600 pairs,  and  c ≤ 9 (one line per pair of S-points)
Cauchy–Schwarz:  Σ_{non-adj} c² ≥ 58800²/75600 = 137200/3
tr A_C⁴ = 478800 + 2 Σ_{non-adj} c²    and    tr A_C⁴ = Σ_{i} λ_i⁴ + 522000
⇒  Σ λ_i⁴ ≥ 48,267     ( K1524: 45,272 ;  ⇒ K₄ ≥ 3217, D ≥ 17,269,294 )
```

The K1524 integer certificate (`Σλ⁴ = 70,544`) is inside the sharpened window, so this still does
not exclude. Marginal, but it is free and exact.

## P9. Calibration (VERIFIED)

Real m-ovoids: `q=7, m=2` (100 points, `independent_ladder37/witnesses.json`), the six `q=7, m=4`
4-ovoids (200 points, `independent_m4_construct/four_ovoids.json`), `q=5, m=3` (78 points,
`independent_theory4/m3_q5.json`). For all eight, with `C` built from scratch:

```
m=2: deg 14, E 2800, T 5600 = 100·C(8,3), λ_min = -2, mult 300 = 400 − rank B, spec error 1e-14
m=4: deg 28, E 5600, T 11200 = 200·56,    λ_min = -4, mult 201..206 = 400 − rank B, err ≤ 6e-14
m=3 (q=5): deg 15, E 1170, T 1560 = 78·C(6,3), λ_min = -3, mult 78 = 156 − 78
```

All of P0, P1, P2 hold with the predicted numbers ⇒ the formulas, not just the `q=7,m=3` instance.

---

## Honest verdict

1. **The classification theory cannot exclude `C`.** `λ_min = -3` is exactly one step outside the
   only complete classification (`-2`, CGSS), and there is provably no classification at `-3`
   (P5: the family of 2-sections of linear triple systems is infinite and contains `C`; the Gram
   matrix has non-negative off-diagonals, so the root-system mechanism is unavailable).
2. **No dual invariant of `C` is independent of the primal ledger** (P0, P3, P7, P8): the spectrum of
   `C` *is* `{λ_i + 5} ∪ {(-3)^250}` with `λ` the spectrum of `W[S]`; `mult(-3) = 250` is
   `rank B = |S|` (⟺ `mult(-8) = 0` for `G`); the triangle and clique counts are forced by the
   `K_8` partition (P2/P3); the first non-trivial one, `Σ_{i}λ_i⁴`, *is* the `D` invariant
   (K1524 Thm R). The remaining free dual data (`c_{LL'}` beyond two moments, i.e. `tr A_C⁵` and the
   number of 5-cycles) is the same wall as the primal 5th moment. The design parameters alone are
   vacuous (P7), and the binding items are exactly the known primal conditions.
3. **What property of `C` would have to be controlled.** Not the spectrum, not the moments, but the
   **local intersection pattern of the 150 maximal cliques** — equivalently: the 150 blocks of `D`
   must be realisable as the 150 pencils of a point set `S ⊂ W(3,7)` such that `G = W[S]` is
   16-regular with `N(p) = 8K₂` (Theorem H) and each GQ line carries exactly 3 points of `S`. By P6
   this is *equivalent* to the original question, so the honest statement is: the dual block graph
   is a reformulation, not a constraint. A concrete sub-problem isolated by P7: exhibit a
   non-geometric partial triple system with `v=150, b=400, r=8, λ=1`, no triple of pairwise
   intersecting blocks, `rank B = 150` and `Σλ⁴ ∈ [45272, 75992]`; if none exists, *that* would be a
   proof of non-existence — but it is not a spectral/classification statement, it is the 3-ovoid
   problem in disguise.

**Bottom line: the last structural axis is closed in the negative direction — it does not decide
BLP Q9.1.** `λ_min = -3` sits exactly one unit outside the only complete classification (`-2`,
CGSS), no classification exists at `-3` (provably: infinite wild family containing `C`), and every
dual number is a re-encoding of a primal one. What remains is the 5th-and-higher moment wall on
either side of the same incidence matrix, or an embedding theorem for the dual PLS `D` — which is
equivalent to the original problem.

## Files

* `blocks.py` — geometry rebuild, `C` construction, P1/P2/P3/P7/P8 checks (numpy only for spectra).
* `blocks_out.json` — all measured numbers (calibration, forced data, the fake `C₀`).
* `run.log` — run transcript.
