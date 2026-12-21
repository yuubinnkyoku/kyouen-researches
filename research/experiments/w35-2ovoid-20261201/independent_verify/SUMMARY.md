# Independent verification of the claimed 2-ovoid of W(3,5) = GQ(5,5)

Input: `research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json`
(`{"t":2,"size":52,"histogram":{"2":156},"points":[52 indices]}`).

Everything below was rebuilt from the definition alone — no code, table or
ordering from the producing experiment was reused:

* points = the 156 one-dimensional subspaces of `F_5^4`, canonical representative
  (first non-zero coordinate = 1), sorted lexicographically → index 0..155;
* lines = the 156 totally isotropic 2-spaces for
  `B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 5)`;
* planes = the 156 hyperplanes (kernels of the 156 non-zero functionals up to
  scalar), 31 points each;
* 806 two-spaces in total = 156 isotropic + 650 non-isotropic.

**Verdict: verified, yes.** The stored indices are exactly the natural
lexicographic ordering, and the 52 stored points meet all 156 lines in exactly
2 points each.

## 1. Size and line intersections

| quantity | value |
|---|---|
| \|S\| | 52 (= 2·156/6, forced) |
| line-intersection histogram | `{2: 156}` |

## 2. Plane (hyperplane) intersections — a two-intersection set

| \|S ∩ H\| | number of planes |
|---|---|
| 7 | 52 |
| 12 | 104 |

Yes: exactly **two values, 7 and 12** (a two-intersection set). Incidence check:
52·7 + 104·12 = 1612 = 52·31 ✓ (each point lies in 31 planes).

There is a clean structural explanation. `B` restricted to a hyperplane `H` is an
alternating form on a 3-space, hence has rank 2 and a **1-point radical** `r`.
All lines of the GQ inside `H` pass through `r`. Verified for all 156 planes with
no exception:

* `r ∈ S` ⟺ `|S ∩ H| = 7`;
* `r ∉ S` ⟺ `|S ∩ H| = 12`.

So the 52 "7-planes" are precisely the polar hyperplanes `p^⊥`, `p ∈ S` — the
duality `p ↔ p^⊥` of the symplectic polarity maps `S` onto its own set of
7-planes, and the 104 "12-planes" are `r^⊥` for `r ∉ S`.

## 3. Collinearity (the expected 10 is wrong — it is 6)

For `p ∈ S` the number of points of `S` collinear with `p` is **6**, for all 52
points (`{6: 52}`). Reason: `p` lies on 6 lines, each line meets `S` in exactly
2 points, so each of the 6 lines contributes exactly one other point of `S`.
(The guess `2*5 = 10` would need 2 further points on each of 5 lines; with 6
lines and 2 points per line the correct count is `1*6 = 6`.)

Equivalently `|{q ∈ S : B(p,q) = 0}| = 7` for every `p ∈ S` (6 partners plus `p`
itself) — matching the 7-plane value above.

## 4. Induced collinearity graph on S

| invariant | value |
|---|---|
| vertices / edges | 52 / 156 |
| degrees | `{6: 52}` — 6-regular |
| triangles | 0 |
| girth | 4 |
| 4-cycles | 138 |
| bipartite | no |
| connected | yes |
| strongly regular | no (λ ≡ 0 on all 156 edges; μ ∈ {0,1,2} with 528/504/138 pairs) |
| Aut(graph) | order 8, ≅ D8 |
| 1-WL colour refinement | 1 class (vertices are indistinguishable) |
| spectrum | 38 distinct eigenvalues, λ_max = 6, λ_min = −4.13694 (full list in `result.json`) |

Nice structural fact: because every line meets `S` in exactly 2 points and any two
points span a unique line, the map `line ↦ S ∩ line` is a **bijection between the
156 lines and the 156 edges** of this graph. So the induced graph is a
6-regular, triangle-free graph whose edges are the lines of the GQ.

## 5. Complement

Size **104**; line-intersection histogram **`{4: 156}`** (6 − 2 on every line), as
expected. Consistent with the standard fact that the complement of an m-ovoid is
a (q+1−m)-ovoid (m = 2, q+1 = 6).

## 6. No line inside S; two-space intersections

* totally isotropic 2-spaces contained in `S`: **0**;
* isotropic 2-spaces meet `S` in exactly 2 points: `{2: 156}` — no exceptions;
* non-isotropic 2-spaces `U` (650 of them), distribution of `|S ∩ U|`:
  `{0: 88, 1: 168, 2: 138, 3: 168, 4: 88}`.

So no two-space of either type has 5 or 6 points of `S`; 88 non-isotropic
two-spaces contain exactly 4 points of `S`, but never the whole 6-point space.

## 7. Symmetry: orbit and stabiliser

| quantity | value |
|---|---|
| \|Sp(4,5)\| = 5⁴(5²−1)(5⁴−1) | 9 360 000 |
| \|PSp(4,5)\| = \|Sp\|/2 | 4 680 000 |
| \|Aut(induced graph)\| | 8 (exhaustive) |
| **\|Stab_PSp(S)\|** | **4 ≅ Z/2 × Z/2** |
| **orbit size** | **1 170 000** = 4 680 000 / 4 |

(Note: 25920 suggested in the task statement is |Sp(4,3)|; for q = 5 the orders are
the ones above.)

How it was obtained, and why it is exact:

1. `S` spans `F_5^4` (rank 4), so the pointwise stabiliser is trivial and
   `Stab_PSp(S)` embeds injectively into `Aut(induced graph)`; hence
   `|Stab| ≤ 8`, and the exhaustive backtracking search gives exactly 8.
2. Each of the 8 automorphisms was tested for realisation by a *projectively
   symplectic* map. A linear `g` with `gᵀ BM g = c·BM` is projectively symplectic
   **iff `c` is a square mod 5** (then `c^{-1/2} g` is symplectic); if `c` is a
   non-square the projective class is a *conformal* collineation of W(3,5) lying
   outside PSp. Result: **4** automorphisms have square multiplier
   (`c = 1,1,1,1`) and **4** have non-square multiplier (`c = 2,2,2,3`).
   The pair-orientation test and the frame-extension machinery were self-tested
   on 30 random symplectic elements (30/30 recovered exactly).
3. Consequence: `|Stab_PSp(S)| = 4`, `|orbit| = 4 680 000/4 = 1 170 000`.
4. **Confirmation**: a complete BFS orbit closure of `S` under 8 transvections
   terminates at exactly **1 170 000** sets (not capped — the queue emptied).
   An earlier closure with 24 generators had reached 1 169 875 at the time limit,
   i.e. 99.99 % of the predicted value, consistent with the same answer.
5. As a by-product, `|Stab_{Aut(W(3,5))}(S)| = 8`: the two order-4 elements of
   `Aut(graph) ≅ D8` have non-square multipliers 2 and 3 and are not symplectic;
   the symplectic stabiliser is the Klein four-group
   `{1, r², two further involutions}`.

## Caveats / scope

* The verification is a finite computation, not a proof of any general statement;
  the geometry (156 points, 156 lines, 156 planes, 806 two-spaces) and the
  line/plane incidence counts were all recomputed, with assertions, from the
  definition.
* Whether `S` is the unique `PSp(4,5)`-orbit of 2-ovoids was **not** determined
  (that would require counting all 2-ovoids); only the orbit of this `S`
  (1 170 000 elements) is established.
* An earlier version of the stabiliser code contained a matrix-transposition bug
  that produced a spurious `|Stab| = 1`; it was caught by the frame self-test and
  fixed. The reported `|Stab| = 4` rests on the self-tested code plus the
  independent complete orbit closure.
* Compute used: ~9 minutes wall clock in total (main run 186 s, orbit completion
  99 s, plus exploration/audit stages) — above the 7-minute target, mainly
  because the first stabiliser attempt had to be debugged and re-run.

## Files

| file | content |
|---|---|
| `final.py` | the single consolidated verifier that produced `result.json` |
| `complete_orbit.py` | exact orbit closure (1 170 000) |
| `verify.py`, `stage2.py`, `stage3.py`, `stage4.py`, `stage5.py` | staged/exploratory computations (superseded, kept as audit trail) |
| `diag_orbit.py`, `diag2.py` | diagnostics for the transvection/orbit and stabiliser audit |
| `result.json` | machine-readable results |
