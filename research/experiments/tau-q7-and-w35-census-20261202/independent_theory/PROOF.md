# Extending the double-pencil theorem of W(3,q)

Independent theory note for the `tau-q7-and-w35-census` experiment.
Companion to `research/knowledge/items/K1483-double-pencil-theorem.md` and
`research/experiments/w35-tau28-20261202/independent_pencil/SUMMARY.md`, whose
notation and results are used throughout (they are quoted as **K1483**).

Nothing here is committed; every claim is labelled

* **PROVED** — mathematical proof below, valid for all q (or all q in the stated range),
* **VERIFIED** — finite computation in this directory (scripts named), no proof,
* **CONJECTURED** — stated but neither proved nor verified exhaustively.

---

## 0. Results at a glance

| # | claim | status |
|---|---|---|
| A | **Forced-point criterion.** If `S = ⋃_{x∈X} perp(x)` and `p ∈ S` lies on a GQ line `M` with `M ∩ X = ∅`, then `p ∈ C` for every blocking `C ⊆ S`. | **PROVED** |
| A′ | Counting form: if `p ∈ S∖X` and `|{x∈X : x~p}| ≤ q` then `p` is forced. | **PROVED** |
| B | **Edge-line lemma.** For `z ∉ D(x,y)`, the GQ lines through `z` that meet `U` and `W` in a collinear pair are exactly `q`; they form a **perfect matching** of `⊔_t K_{q,q}(U_t,W_t)`, one edge in each component. | **PROVED** |
| C | **No gain from points outside a double plane (strict form).** `C ⊆ D(x,y) ∪ Z`, `Z ∩ D = ∅`, `f = |C∩Z| ≤ q−1` ⟹ `|C| ≥ q²+q−1+f`. | **PROVED** |
| C′ | Hence for `f ≤ q−1` the minimum is **exactly** `q²+q−1` and is attained only with `f = 0`: the K1483 equality classification is **stable** — no set of size `q²+q−1` can use an outside point. | **PROVED** |
| D | The "structure theorem" ST: *every blocking `C` with `|C| ≤ q²+q−2` lies in some double plane.* ST is **equivalent** to `τ(W(3,q)) = q²+q−1`, is **vacuous** for `q ≤ 5`, and is **FALSE for every even q ≥ 4** (ovoids). | **PROVED** |
| E | Consequence for q=7: a 53- or 54-point blocking set that is in no double plane must have **≥ 7 points outside every one of the 11200 double planes**. | **PROVED** (from C) |
| F | Three / four pencils give **no gain**: exact minima `29,29` at q=5 and `55,55` at q=7 (sibling ILP, read not re-run). "Strictly less than `q²+q−1`" is **false** for q = 2,3,5,7. | **VERIFIED** (sibling data) |
| G | One pencil: minimum is exactly `q²+q` (`= |perp(x)|−1`), because all of `perp(x)∖{x}` is forced. Explains the sibling numbers 30 (q=5) and 56 (q=7). | **PROVED** |
| H | Parity: the total `q²+q−1`, the classification and the matching argument are **q-independent**; only the *balanced* member `|T| = (q−1)/2` needs q odd. For even q the double pencil is beaten **globally** (ovoids, `q²+1`) but never **locally** (no ovoid lies in a double plane). At q=2 the two values coincide and the ovoid *is* a minimum double-pencil member. | **PROVED / VERIFIED** |
| I | Exact minima `q²+q−1+f` for f = 1,2 at q = 2,3,5 (ILP with the outside-count forced); `q²+q−1` inside a double plane at q = 4. | **VERIFIED** |
| J | q=4: a 17-point ovoid (every line met exactly once) exists, blocks, and meets every double plane in ≤ 9 points — a concrete counterexample to ST. | **VERIFIED** |

---

## 1. Conventions

`W(3,q) = GQ(q,q)`: points are the 1-dimensional subspaces of `F_q^4`, **lines** are the
totally isotropic 2-spaces with respect to
`B(x,y) = x₀y₁ − x₁y₀ + x₂y₃ − x₃y₂`. There are `q³+q²+q+1` points and as many lines;
each line has `q+1` points and each point lies on `q+1` lines. `perp(p) = p^⊥` is a
projective plane (`q²+q+1` points). A **blocking set** meets every line.

For collinear `x ≠ y`: `L = xy`, `P_x = perp(x)`, `P_y = perp(y)`,
`P_x ∩ P_y = L`, `U = P_x∖L`, `W = P_y∖L`, `D(x,y) = P_x ∪ P_y`, `|D| = 2q²+q+1`.
`U` (resp. `W`) splits into the `q` lines of the plane `P_x` through `y` (resp. `P_y`
through `x`), minus `y` (resp. `x`):

```
U = ⊔_{t∈F_q} U_t ,  W = ⊔_{t∈F_q} W_t ,  |U_t| = |W_t| = q ,
a ~ b (a∈U_t, b∈W_t')  ⟺  t = t'   (K1483 step 3),
```

so the `U`–`W` collinearity graph `G` is `q` disjoint copies of `K_{q,q}`.

**Key incidence fact (K).** *If `M` is a GQ line and `z ∉ M`, then `M ⊄ z^⊥`.*
Proof: `M` totally isotropic forces `M ⊆ M^⊥`, and `dim M = 2 = dim M^⊥`, hence
`M = M^⊥`. If `M ⊆ z^⊥` then `z ∈ M^⊥ = M`, contradiction. ∎

Consequently, for a GQ line `M` and a plane `P_x`: `M ∩ P_x` is a projective subspace of
the line `M`, so it is `M` or a single point; and it is `M` iff `M ⊆ P_x` iff `x ∈ M`.

---

## 2. Theorem A — the forced-point criterion

**Theorem A (PROVED).** Let `X` be a set of points, `S = ⋃_{x∈X} perp(x)`, and let
`C ⊆ S` be blocking. If `p ∈ S` and there is a GQ line `M` through `p` with
`M ∩ X = ∅`, then `p ∈ C`.

*Proof.* Fix `x ∈ X`. Then `x ∉ M`, so by (K) `M ⊄ perp(x)`; by the remark above
`M ∩ perp(x)` is a single point, and it contains `p`, so `M ∩ perp(x) = {p}`. This holds
for every `x ∈ X`, hence `M ∩ S ⊆ {p}`; since `p ∈ M ∩ S`, `M ∩ S = {p}`. `C` blocks `M`
and `C ⊆ S`, so `∅ ≠ C ∩ M ⊆ S ∩ M = {p}`, i.e. `p ∈ C`. ∎

**Corollary A′ (PROVED, counting form).** If `p ∈ S∖X` and
`|{x ∈ X : x ~ p}| ≤ q`, then `p` is forced.

*Proof.* The `q+1` GQ lines through `p` are in bijection with... more simply, a GQ line
through `p` meets `X` only if it is the line `px` for some `x ∈ X` with `x ~ p`
(if `x` lies on a GQ line through `p`, then `x ~ p`). Hence at most
`|{x ∈ X : x ~ p}| ≤ q` of the `q+1` lines through `p` meet `X`, so some `M` has
`M ∩ X = ∅`; apply Theorem A. ∎

### 2.1 The instances that matter (all PROVED, all verified by `verify_theory.py`)

| centre set `X` | `S` | forced points | proof |
|---|---|---|---|
| `{x}` | `perp(x)` | all of `perp(x)∖{x}` (`q²+q` points) | A′: every `p ≠ x` has `x ~ p`, one centre ≤ q |
| `{x,y}`, `x~y` | `D(x,y)` | `L∖{x,y}` (`q−1` points) | A: the `q` lines through `p ≠ L` avoid `x,y` |
| `{x,y}`, `x≁y` | `perp(x) ∪ perp(y)` | `perp(x) ∩ perp(y)` (a projective line, `q+1` points) | A′: `p` collinear with `x` and `y`, 2 ≤ q centres |
| `{x,y,z}`, `x~y`, `z ∉ D(x,y)` | three planes | `L ∩ perp(z)` (**1** point) | A′: only `p ∈ L∩perp(z)` has all 3 centres collinear with it |
| `{x,y,z}` collinear on `L` | three planes through `L` | `L∖{x,y,z}` (`q−2` points) | A: the `q` lines through `p ≠ L` avoid all three |

The fourth row is the important one for the "three pencils" question: **as soon as a
third plane is added, the forcing on the base line collapses from `q−1` points to 1**
(only the point where `L` meets the third plane survives). Verified for q = 2,3,5
(`K5` in `verify_theory.json`, key `forced_equals_predicted: true` for every q).

The first row gives Theorem G: `perp(x)∖{x}` blocks (every GQ line meets `perp(x)`, and
if it met it only in `x` it would be `⊆ perp(x)`, hence would meet it in `q+1` points),
and every blocking `C ⊆ perp(x)` contains `perp(x)∖{x}` — so the minimum inside a single
pencil is **exactly** `q²+q`. This reproduces the sibling's ILP values 30 (q=5) and
56 (q=7) for "1 pencil" and 6, 12 for q = 2,3.

---

## 3. Theorem B — how many graph edges a point outside the double plane can cover

**Theorem B (PROVED).** Let `x ~ y`, `z ∉ D(x,y)`. Then exactly `q` of the `q+1` GQ lines
through `z` meet `U` and `W` in a collinear pair `(a,b)`, and these `q` edges are a
**perfect matching** of `G`, one edge in each component `K_{q,q}(U_t,W_t)`.
Consequently, for `f` points `z₁,…,z_f ∉ D`, the set of edges whose line is covered by
`{z₁,…,z_f}` has at most `f` elements *in each component*.

*Proof.* As `z ∉ P_x`, every GQ line `M ∋ z` satisfies `M ⊄ P_x`, so `M ∩ P_x = {a(M)}`
is a single point, and `a(M)` is the image of `M` under the bijection
`{M ∋ z} → z^⊥ ∩ P_x =: R_z` onto a projective line `R_z` of the plane `P_x`.
`y ∉ R_z` because `z ∉ perp(y)`, so `R_z` meets each line of the pencil of `P_x` through
`y` (`L` and the `U_t`) in exactly one point. Thus exactly one `M` has `a(M) ∈ L`, and
for it `M ∩ U = M ∩ W = ∅`; the other `q` lines have `a ∈ U`. Symmetrically they meet
`P_y` in `b ∈ W`. Because `M` is totally isotropic, `B(a,b) = 0`, so `a ~ b`; and
`a ~ b` forces `a` and `b` to be in the same component. One `a` per component, `q`
components, and the `a`'s (hence the `b`'s) are pairwise distinct. ∎

This is the crux of everything below: **one outside point buys exactly one edge in each
of the `q` components — no more.** (The naive guess "`q` edges in one component" is
wrong, and so is "`q²` edges"; `verify_theory.py` checks the statement literally:
`every_z_has_q_edge_lines_one_per_component: true` for q = 2,3,5, all outside points for
q = 2,3 and a sample of 13 for q = 5.)

---

## 4. Theorem C — no gain from points outside the double plane

**Theorem C (PROVED).** Let `x ~ y`, `Z ∩ D(x,y) = ∅`, and let `C ⊆ D(x,y) ∪ Z` be
blocking. Put `f = |C ∩ Z|`. If `f ≤ q−1` then

```
|C| ≥ (q−1) + q·q + f = q² + q − 1 + f .
```

*Proof.*

1. **Base line.** Let `p ∈ L∖{x,y}`. The `q` GQ lines `M ≠ L` through `p` satisfy
   `M ∩ D = {p}` (Theorem A's instance; K1483 step 1). A point of `Z` lies on at most
   one of them, so at most `f ≤ q−1` of the `q` lines contain a point of `C ∩ Z`. For a
   remaining line, `M ∩ (D ∪ Z) = {p}`, and `C ⊆ D ∪ Z` blocks `M`, so `p ∈ C`. Hence
   `|C ∩ (L∖{x,y})| = q−1`.
2. **Components.** Fix `t` and put `A_t = C ∩ U_t`, `B_t = C ∩ W_t`,
   `i = |U_t∖A_t|`, `j = |W_t∖B_t|`. Let `a ∈ U_t∖A_t`, `b ∈ W_t∖B_t`. The line `ab` is a
   GQ line (as `a ~ b`) and meets `D` exactly in `{a,b}` (K1483 step 2), so `ab` must
   contain a point of `C ∩ Z`. By Theorem B each point of `C ∩ Z` lies on exactly one
   edge line, and that line lies in exactly one component; hence
   `(U_t∖A_t) × (W_t∖B_t)` is contained in a set of at most `f` edges, i.e.
   `i·j ≤ f ≤ q−1`.
   If `i = 0` or `j = 0` then `|A_t| + |B_t| = q`. Otherwise `i, j ≥ 1` and
   `i + j ≤ i·j + 1 ≤ q`, so `|A_t| + |B_t| = 2q − i − j ≥ q`.
3. **Sum.** The three parts `L∖{x,y}`, `U∪W`, `Z` are disjoint, so
   `|C| ≥ (q−1) + Σ_t(|A_t|+|B_t|) + f ≥ (q−1) + q² + f`. ∎

**Corollary C′ (PROVED) — the K1483 classification is stable.** Taking `f = 0` recovers
K1483. For `1 ≤ f ≤ q−1` the bound is *strictly larger* than `q²+q−1`, so a blocking set
of size exactly `q²+q−1` that happens to contain points outside `D(x,y)` cannot exist
unless it contains at least `q` of them:

> if `C` is blocking, `|C| = q²+q−1` and `x ~ y`, then `|C ∖ D(x,y)| ≥ q` **or**
> `C ⊆ D(x,y)`.

So every minimum blocking set with fewer than `q` points outside a given double plane
lies entirely in it, and in particular is one of the `2^q − 2` classified members.

**Remark (weaker bound for large f).** Step 2's estimate degrades: `i+j ≤ f+1` gives
`|A_t|+|B_t| ≥ 2q−f−1`, and step 1 gives `|C∩L| ≥ (q−1) − ⌊f/q⌋`, hence
`|C| ≥ (q−1) − ⌊f/q⌋ + q·max(1, min(q, 2q−f−1)) + f`, which for `f ≥ q` can fall below
`q²+q−1`. This is not a defect of the method but of the question: a set with `f ≥ q`
outside points is no longer a "double-plane" object. The `f ≤ q−1` range is exactly the
one in which the double pencil can pretend to be the whole story, and there it loses.

**Verification of C (VERIFIED).** `verify_constrained.py` re-solves the exact ILP with
the number of outside points *forced* (unconstrained minima are of course still
`q²+q−1`, attained inside `D`):

| q | `q²+q−1` | f = 1 | f = 2 | predicted `q²+q−1+f` |
|---:|---:|---:|---:|---|
| 2 | 5 | **6** | **7** | 6, 7 |
| 3 | 11 | **12** | **13** | 12, 13 |
| 5 | 29 | **30** | **31** | 30, 31 |

All optima are attained and block (HiGHS via `scipy.optimize.milp`, `status 0`).

---

## 5. Theorem D — the structure theorem is the conjecture, and it is false for even q

Define **ST**: *every blocking `C` with `|C| ≤ q²+q−2` is contained in some `D(x,y)`, `x ~ y`.*

**Theorem D (PROVED).**

1. **ST is vacuous for q ≤ 5.** `τ(W(3,q)) = q²+q−1` for q = 2,3,5
   (q=2: ovoid `q²+1 = 5`; q=3: K1483 + Klein–Metsch; q=5: computationally settled,
   see K1483 §"二重鉛筆内の最小値"), so no blocking set with `|C| ≤ q²+q−2` exists.
   A "proof of ST at q = 3 or q = 5" therefore proves nothing; ST has content only from
   the first `q` where `τ < q²+q−1`.
2. **ST ⟺ `τ(W(3,q)) = q²+q−1`.** ST plus K1483 (no double plane holds a blocking set
   of size `< q²+q−1`) gives `τ ≥ q²+q−1`; K1483 gives `≤`. Conversely if
   `τ = q²+q−1` the hypothesis of ST is empty. So ST is not a lemma on the way to the
   lower bound — it *is* the lower bound, in contrapositive form.
3. **ST is FALSE for every even q ≥ 4.** For even `q`, `W(3,q)` has ovoids: sets of
   `q²+1` points meeting every line exactly once (classical; Suzuki–Tits for
   `q = 2^{2e+1}`, and ovoids exist for all even q). An ovoid is blocking and
   `q²+1 ≤ q²+q−2 ⟺ q ≥ 3`. But no double plane contains a blocking set of size
   `< q²+q−1` (K1483), so **no ovoid lies in a double plane**. Hence ST fails, and any
   proof of ST must use that q is odd — a uniform argument cannot exist.

**Concrete counterexample at q = 4 (VERIFIED, `gq4.py` + `verify_constrained.py`
`run_q4`).** Over `GF(4) = GF(2)[α]/(α²+α+1)`, `W(3,4)` has 85 points and 85 lines. A
depth-first exact cover finds a 17-point ovoid `O` with histogram `{1: 85}` (every line
met **exactly once**). Over all `850` collinear pairs: `O` is contained in **no** double
plane, and `max |O ∩ D(x,y)| = 9`, i.e. `min |O ∖ D| = 8`. Meanwhile the exact minimum
of a blocking set inside a double plane at q = 4 is **19** `= q²+q−1` (ILP, `status 0`),
as K1483 requires. Theorem C moreover *predicts* `min |O∖D| ≥ 2` (since
`|O| = 17 < 19 ≤ q²+q−1+f` for `f ≤ 3`) — a genuine, non-trivial test that the
computation passes.

**Theorem E (PROVED) — the constraint this puts on a q = 7 search.** Combine C′ with
`q²+q−1 = 55`: a blocking set of size 53 or 54 that is contained in no double plane must
satisfy

```
|C ∖ D(x,y)| ≥ 7      for EVERY one of the 11200 double planes of W(3,7).
```

(11200 = `400·8·7/2` collinear pairs.) Likewise, a 55-point blocking set is *either*
inside a given double plane or has ≥ 7 points outside it. So a 53/54-set is forced to be
"7-spread" with respect to every double plane; a search that enumerates the
`2^7−2 = 126` double-pencil members per plane and their small perturbations will never
see it, and conversely any candidate found can be filtered by this test.

---

## 6. Three pencils, four pencils: the exact values

The sibling experiment already contains the exact ILP minima for unions of pencils
(`pencil_union_q5.json`, `pencil_union_q7.json`; **read, not re-run**):

| pencils | q = 5 | q = 7 |
|---|---:|---:|
| 1 | 30 | 56 |
| 2 (collinear centres) | 29 | 55 |
| 2 (non-collinear centres) | 30 | 56 |
| 3 (collinear centres, "star") | **29** | **55** |
| 4 (collinear centres, "star") | **29** | **55** |

So:

* **Target 1's conjecture "strictly less for three pencils" is FALSE** for q = 2,3,5,7:
  three (and four) pencils give exactly `q²+q−1`, no gain. At q = 2,3,5 this is forced
  by `τ = q²+q−1` together with `D(x,y) ⊆` the union; at q = 7 it is the computed value
  and is consistent with `τ ∈ [53,55]`.
* The reason it is *not* automatic is Theorem A's fourth row: with three collinear
  centres the forcing on `L` drops from `q−1` to `q−2` points, and with a third plane
  not through `L` it drops to **1** point. The local counting argument really does
  weaken; what saves the bound is that the extra plane brings `q²+q−1` new points that
  must be covered. Theorem C makes this quantitative only for points *outside* a double
  plane (f ≤ q−1); the three-pencil ambient set is genuinely larger, and its exact
  minimum is an ILP fact, not a corollary.
* Theorem G explains the "1 pencil" column: `q²+q = |perp(x)| − 1`.

---

## 7. Target 4 — what depends on the parity of q

| ingredient | q-dependence |
|---|---|
| total `q²+q−1` | **none** (K1483 bound and construction work for every `q ≥ 2`) |
| `q` disjoint `K_{q,q}`, perfect matching, König | **none** (Hall's theorem needs only regular bipartite, `q ≥ 1`) |
| Theorem C's count `i·j ≤ f`, `i+j ≤ i·j+1` | **none** |
| equality classification `S(T)`, `1 ≤ |T| ≤ q−1` | **none** |
| *balanced* member `|T| = (q−1)/2`, `(q−1)/2` points on each x-line | **q odd only** — for even q no `T` gives an equal split, but the total is still `q²+q−1` (K1483 §3) |
| optimality of the double pencil | **q odd only, conjecturally**: for even q an ovoid has `q²+1 < q²+q−1` points (`q ≥ 4`) |
| ST | **fails for every even q ≥ 4** (Theorem D.3) |
| q = 2 | degenerate: `q²+1 = q²+q−1 = 5`; the ovoid **is** a minimum double-pencil member |

The last row is worth spelling out, since it is the one place where the two extremal
families touch: at `q = 2` the unique (up to symmetry) ovoid has 5 points, `= q²+q−1`,
and `verify_theory.py` finds it *inside* a double plane (with `T = {1}`, one of the
`2²−2 = 2` members). For `q ≥ 4` even this can no longer happen, and the reason is
exactly K1483: a double plane cannot hold any blocking set below `q²+q−1`. So the
double-pencil theorem is *not* an even-q phenomenon being misapplied — it is a statement
about a thin family of ambient sets that ovoids necessarily avoid.

---

## 8. Honest negative conclusions

1. **The `k = q²+q−2` case cannot be reached by double-plane-local arguments.** Theorem C
   shows the local minimum *rises* with outside points (`q²+q−1+f`), and the sibling ILP
   shows the union of up to four pencils never drops below `q²+q−1`. So "few pencils"
   is a dead end for improving the lower bound; the only surviving route through double
   planes is the structure theorem, which by Theorem D.2 is the conjecture itself.
2. **The structure theorem cannot be proved uniformly in q** (false for even q), and is
   vacuous for `q ≤ 5`. Its first live instance is `q = 7`, and there it is equivalent
   to `τ(W(3,7)) = 55`.
3. What *is* new and reusable: Theorem A (a clean forced-point criterion that reproduces
   every forcing count in one line), Theorem B (one outside point = one edge per
   component), Theorem C/C′ (strict no-gain + stability of the equality classification),
   Theorem E (the ≥ 7-points-outside-every-double-plane constraint for q = 7), and the
   even-q refutation.

---

## 9. Files

| file | content |
|---|---|
| `gq.py` | `W(3,q)` over `F_q`, q prime (same point ordering as `independent_pencil/gq.py`, so ids match `board.txt` for q=5) |
| `gq4.py` | `W(3,4)` over `GF(4)` (XOR addition, explicit multiplication table) |
| `verify_theory.py` | K1–K7: components, Theorem B (edge lines), exact minima in `D`, forced-point criterion for five centre sets, one-pencil minimum, ovoids (even q) |
| `verify_constrained.py` | Theorem C's exact minima with the outside count forced (f = 1,2 at q = 2,3,5) and the q = 4 ovoid/double-plane run |
| `verify_theory.json`, `verify_constrained.json` | machine-readable output of the two scripts |

Reproduce with

```sh
cd research/experiments/tau-q7-and-w35-census-20261202/independent_theory
python verify_theory.py
python verify_constrained.py
```

(`scipy.optimize.milp`, HiGHS backend; all reported optima have `status 0` and the
returned sets were checked to block all lines.)

### Checks that are *not* in this directory

* the exact minima for unions of 1–4 pencils at q = 5,7: sibling files
  `../pencil_union_q5.json`, `../pencil_union_q7.json` (read, not re-run);
* `τ(W(3,5)) = 29` and the q = 7 search: sibling directories, out of scope here.
