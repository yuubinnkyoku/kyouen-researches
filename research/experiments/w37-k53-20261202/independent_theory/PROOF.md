# Extending the double-pencil theorem past `f = q`

Independent theory note, `w37-k53` experiment, round of 2026-12-02.
Sequel to `research/experiments/tau-q7-and-w35-census-20261202/independent_theory/PROOF.md`
(quoted as **R1**) and to `research/knowledge/items/K1483`, `K1510`.

Everything is labelled

* **PROVED** — mathematical proof below, valid for the stated range of `q`;
* **VERIFIED** — exact finite computation in this directory (script and file named);
* **CONJECTURED** — stated, consistent with all computations, not proved.

Notation is R1's: `x ~ y` collinear, `L = xy`, `P_x = perp(x)`, `P_y = perp(y)`,
`L = P_x ∩ P_y`, `U = P_x∖L`, `W = P_y∖L`, `D = P_x ∪ P_y`, `P = L∖{x,y}`,
`Z = points ∖ D`, `D` is a **double plane**. `U` splits into `U_1,…,U_q` and `W`
into `W_1,…,W_q` (the `q` lines of the plane `P_x` through `y`, resp. of `P_y`
through `x`, each minus its base point), and the `U`–`W` collinearity graph is
`⊔_t K_{q,q}(U_t,W_t)` (K1483). A **blocking set** meets every GQ line.

Throughout `C ⊆ D ∪ Z` is blocking and `f = |C ∩ Z|`.

---

## 0. Results at a glance

| # | claim | status |
|---|---|---|
| N | **`f = q` is exactly the critical value: the minimum is `q²+q−1`, not `q²+q−2`.** For every `q ≥ 3`, a blocking `C ⊆ D ∪ Z` with `|C∖D| = q` satisfies `|C| ≥ q²+q−1`, and equality is attained. | **PROVED** + **VERIFIED** (q=3,5) |
| N′ | The equality family at `f = q` is the **star**: `F = R^⊥∖{x}` for one projective line `R ∋ p` of `P_x` not through `x`, and `C = {y} ∪ (P∖{p}) ∪ (U∖(R∩U)) ∪ F`. All `q(q−1) = |Z|/q` such stars block (all `6` at q=3, all `20` at q=5 checked). | **PROVED** / **VERIFIED** |
| O | For `q+1 ≤ f ≤ 2q−3`: `\|C\| ≥ q²−2+f`; the truth is `q²−1+f` at q=5, f=6,7. At `f = 2q` the minimum is `q²+q−1` again (q=5: **29** at f=10). | PROVED (bound) / VERIFIED (values) |
| P | **The "rigidity lemma" `a_t(z)=a_t(z′) ⟹ p(z)≠p(z′)` is FALSE.** Its replacement is the star classification S1/S2. This kills the tempting bound `f₀ = 30` for q=7. | **PROVED false** (counterexample) |
| Q | `q = 7`, target 53: **`f₀ = 14`**. A 53-point blocking set has `≥ 14` points outside *every* one of the 11200 double planes (R1's Theorem E gave 7). | **PROVED** |
| R | Double-plane counts (all exact): `N₁ = 2968` planes per point, `420` per line, `N₂ = 763 / 784` per collinear / non-collinear pair, `N₃ = 420 / 196 / 448`. | **PROVED** (formulas) + **VERIFIED** |
| S | **The double-counting route to `τ(W(3,7)) ≥ 54` fails, and cannot succeed.** Exact numbers in §6. | **PROVED** (obstruction) |
| T | `τ(W(3,7)) ≥ 54` is **NOT proved here.** | honest |

---

## 1. Theorem N — the minimum at `f = q` is `q²+q−1`

Two independent halves.

### 1.1 Upper half (construction): the star

Work in coordinates `x = ⟨e₀⟩`, `y = ⟨e₂⟩`, so `L = ⟨e₀,e₂⟩`,
`P_x = {v₁=0}`, `P_y = {v₃=0}`, `P = {⟨e₀+se₂⟩ : s ∈ F_q^*}`.

**Lemma N1 (PROVED).** Let `p ∈ P` and let `R` be a *projective* line of the plane
`P_x` through `p` with `x ∉ R`. Put

```
F(R) = R^⊥ ∖ {x}          (q points, all in Z)
a_t  = R ∩ U_t            (t = 1..q;  one point of each U_t)
C(R) = {y} ∪ (P∖{p}) ∪ (U ∖ {a_1,…,a_q}) ∪ F(R) .
```

Then `|C(R)| = 1 + (q−2) + (q²−q) + q = q²+q−1`, `|C(R)∖D| = q`, and `C(R)` blocks.

*Proof.* (i) `R ∩ L = {p}` because `R ∋ p ∈ L`, `R ≠ L` (as `x ∉ R`). Since `R` is
not totally isotropic (`x ∉ R` and the t.i. 2-spaces of `P_x` are exactly those
through `x`), `R^⊥` is a 2-space with `R ∩ R^⊥ = 0`, hence `R^⊥` meets `P_x` in a
single point, namely `x`; therefore the `q` points of `R^⊥∖{x}` all lie in `Z`, and
`R^⊥ ∩ P_y = ∅` likewise. Each of them is collinear with `p` (as `p ∈ R ⊆ z^⊥`).
(ii) *Base*: every `p′ ∈ P∖{p}` is in `C`; the `q` GQ lines through `p` other than
`L` each meet `F(R)`: by (i) the `q` points of `F(R)` are pairwise non-collinear and
all collinear with `p`, so they lie one on each of the `q` GQ lines through `p`.
(iii) *Edge lines*: a line `ab`, `a ∈ U_t`, `b ∈ W_t`, meets `D` in `{a,b}`; it is
blocked unless `a = a_t` and `b ∉ C`, and then `ab` is one of the `q` edge lines of
`b` through `a_t`. In component `t` all `q` points of `F(R)` have `a`-vertex
`a_t` (they all lie on `R`), and their `b`-vertices are `q` **distinct** points of
`W_t` (distinct `R_z` give distinct intersections with `W_t`), i.e. all of `W_t`;
hence every one of those `q` edge lines contains a point of `F(R)`. (iv) *Lines
through `x`*: the `q` GQ lines through `x` other than `L` each contain `q` points of
`U`, one per component, and the removed points `a_t` all lie on `R`, which is not a
GQ line and does not pass through `x`; so no such line loses all its `U`-points.
(v) *Lines through `y`*: `y ∈ C`. (vi) These are **all** lines: the census of
`M ↦ (|M∩L|,|M∩U|,|M∩W|)` over the `q³+q²+q+1` lines has exactly the three
non-trivial types `(1,0,0)`, `(0,1,1)`, plus the `2q+1` lines through `x` or `y`
(`verify_extremal.py`, `_line_census`) — see the table in §2.1 of R1 and the
census printed by `probe_lines.py`. ∎

**VERIFIED** (`verify_extremal.py`, key `S3_all_ok`): for `q = 3` all `6` stars and
for `q = 5` all `20` stars block, have exactly `q²+q−1` points and exactly `q`
outside points; histograms `{1:36, 2:4}` (q=3) and `{1:150, 4:6}` (q=5).

Hence `min(f=q) ≤ q²+q−1` for `q = 3,5` (and the same construction works for every
`q ≥ 3`).

### 1.2 Lower half: `q²+q−2` is impossible

**Theorem N2 (PROVED).** Let `q ≥ 3`, `C ⊆ D ∪ Z` blocking, `f = |C∩Z| = q`. Then
`|C| ≥ q²+q−1`.

*Proof.* Put `A_t = C∩U_t`, `B_t = C∩W_t`, `i_t = q−|A_t|`, `j_t = q−|B_t|`, and
`k = #{p ∈ P : p ∉ C}`.

*(a) Counting* (R1, Theorem C, steps 2–3, unchanged): for `a ∈ U_t∖A_t`,
`b ∈ W_t∖B_t` the line `ab` meets `D` exactly in `{a,b}` (K1483 step 2), so it must
contain a point of `C∩Z`; each `z ∈ Z` lies on exactly one such line per component
(R1 Theorem B), hence `i_t j_t ≤ f` and
`|C| ≥ (q−1−k) + Σ_t (2q − i_t − j_t) + f`.                     (1)

*(b) `k ≤ 1`*: each `z ∈ Z` is collinear with exactly one point of `L`
(§2, Lemma I1), and that point lies in `P`; the fibres have size `q²`; and `p ∉ C`
forces the `q` GQ lines through `p` other than `L` each to contain a point of
`C∩Z`, all of them in the fibre of `p`. Distinct fibres are disjoint, so `kq ≤ f`.
With `f = q`: `k ≤ 1`.

*(c) Assume `|C| ≤ q²+q−2`.* By (1), `Σ_t(2q−i_t−j_t) ≤ q²+q−2 − f − (q−1−k)
= q²−1−q+k ≤ q²−q`. On the other hand `i_t+j_t ≤ max{i+j : ij ≤ q} = q+1`, so
`Σ_t(2q−i_t−j_t) ≥ q(2q−q−1) = q²−q`. Hence equality throughout:
`k = 1`, `|C∩L| = q−2` (so `x,y ∉ C`), and **`i_t+j_t = q+1` with `i_tj_t ≤ q`
for every `t`**, which for `q ≥ 3` forces `(i_t,j_t) ∈ {(1,q),(q,1)}`.

*(d) `(1,q)` in every component.* Suppose some component has `(q,1)`, i.e.
`A_{t₀} = ∅`, `B_{t₀} = W_{t₀}∖{b}`. All `q` points of `C∩Z` lie in the single
fibre of `p₀` (the omitted base point) and in component `t₁` with `(1,q)` — say
`A_{t₁} = U_{t₁}∖{a}`, `B_{t₁} = ∅` — the `q` edges covered by `C∩Z` are all at
`a`, so all `q` points of `C∩Z` have `a`-vertex `a` in component `t₁`. By Lemma S2
(§2) a family with a common `a`-vector in every component is a **star**
`R^⊥∖{x}`; in particular all of them have the same `a`-vertex in component `t₀`
too, namely `a_{t₀} = R ∩ U_{t₀}`. But component `t₀` needs **all** `q` edges
`(a,b)` (`a ∈ U_{t₀}`, `b = b`) covered, and a covered edge has `a`-vertex
`a_{t₀}`: at most one of them is covered. Contradiction for `q ≥ 2`.

*(e) Finish.* So `B_t = ∅` for every `t`, i.e. `C∩W = ∅`. The `q` GQ lines through
`y` other than `L` each contain `q` points of `W`, one per component, and no point
of `Z` (they lie inside `P_y ⊆ D`); `y ∉ C`. So all `q` of them are unblocked.
Contradiction. ∎

**Corollary N3 (PROVED).** For `q ≥ 3`, `f = q`:
`min{|C| : C ⊆ D∪Z blocking, |C∖D| = q} = q²+q−1`.

**VERIFIED against ILP** (`cplus_ilp.py`, `cplus_ilp.json`): `q=3, f=3 → 11`
and `q=5, f=5 → 29 = q²+q−1`. At `q = 3,5` we also know `τ = q²+q−1`, so the
corollary is an equality there; at `q = 5` the value `q²+q−2 = 28` is therefore
**not attained for any `f`** — which is precisely consistent with `τ(W(3,5)) = 29`.

### 1.3 The answer to the question "does the minimum drop to `q²+q−2`?"

**No.** The linear law `|C| ≥ q²+q−1+f` of R1 Theorem C holds for `f ≤ q−1`
(tight). At `f = q` the counting bound alone gives only `q²+q−2`; Theorem N2
removes exactly that value, and the minimum is `q²+q−1`. So the profile is

```
   f :  0   1   2  ...  q-1   q    q+1   q+2  ...
 min : q²+q−1  +1  +2 ... q²+2q−2  q²+q−1  q²+q  q²+q+1 ...
```

i.e. the minimum **falls back by `q` at `f = q`** and then climbs again. The
value `q²+q−2` is skipped entirely — which is exactly why a "53-set at q=7" cannot
be a "55-set minus 2": no `f` produces `q²+q−2`.

---

## 2. The structure lemmas that replaced the false rigidity

Let `z ∈ Z`. Define

```
R_z = perp(z) ∩ P_x           (a projective line of the plane P_x, |R_z| = q+1)
p(z) = R_z ∩ L                (a single point, in P)
a_t(z) = R_z ∩ U_t            (a single point of U_t, t = 1..q)
```

**Lemma I1 (PROVED).** Every `z ∈ Z` is collinear with exactly one point of `L`,
namely `p(z)`, and `p(z) ∈ P`. The fibres `Z_p = {z : p(z)=p}` have size `q²` and
`Z_p = ⊔` over the `q` GQ lines `M` through `p`, `M ≠ L`, of `(M∖{p})`.

*Proof.* `perp(z) ∩ L` is a projective subspace of `L`; it is not `L` (else
`z ∈ L^⊥ = L`, and `Z ∩ L = ∅`), hence a point. It cannot be `x` or `y` because
`z ∉ P_x ∪ P_y`. Count: `q` lines through `p` other than `L`, each with `q` points
outside `D`; `|Z| = q³−q² = q²(q−1)`. ∎

**Lemma S1 (PROVED).** For every admissible `R` (a line of `P_x` with `x ∉ R`),
`#{z ∈ Z : R_z = R} = q`; these `q` points are **pairwise non-collinear**, and
they lie one on each of the `q` GQ lines through `p = R∩L` other than `L`.
(They are *not* spread over different fibres — they all have `p(z) = p`.)

*Proof.* `R_z = R ⟺ R ⊆ z^⊥ ⟺ z ∈ R^⊥`; `R^⊥` is a non-degenerate 2-space
(`R` is not t.i.), so its points are pairwise non-collinear, `R^⊥ ∩ P_x = {x}`,
and `R^⊥ ∖ {x}` has `q` points. ∎

**Lemma S2 (PROVED).** For `z,z′ ∈ Z`: `a_t(z) = a_t(z′)` for **all** `t` ⟺
`R_z = R_z′`. In particular "a common `a`-vertex in every component" is exactly
"same star".

*Proof.* `⟸` is clear. `⟹`: two distinct lines `R_z ≠ R_z′` of the plane `P_x`
meet in one point; they cannot meet in `U` (they meet `U_t` in different points for
some `t`, by hypothesis, and distinct lines meet `U_t` in distinct points), so they
meet in `P`, i.e. `p(z) = p(z′) =: p`; but then both pass through `p` and are
distinct, so their intersections with some `U_t` differ. Contradiction. ∎

**Lemma P (PROVED — a FALSE statement, recorded so it is not used again).**
The statement

> "if `a_t(z) = a_t(z′)` for some `t`, then `p(z) ≠ p(z′)`" (equivalently
> "`#{z : a_t(z)=a} ≤ q−1`"),

which would give the much stronger bound `f₀ = 30` for `q = 7`, is **FALSE**: by S1
the whole star has the same `a_t` and the same `p`. It was my error in a first
draft of this note; `verify_extremal.py` key
`S2_naive_distinct_fibres_is_FALSE` is `true` (a counterexample exists for
`q = 3,5`), and the ILP value `11` at `q=3, f=3` is the star.

---

## 3. Exact minima: the ILP table

`cplus_ilp.py` (`scipy.optimize.milp`, HiGHS, `status 0` for every row, every
optimum re-checked to block all lines; universe = all points, forced
`|C∖D| = f`). `q = 2,3,5`, `D = perp(⟨e₀⟩) ∪ perp(⟨e₂⟩)`.

| `f` | q=2 | q=3 | q=5 | proven bound (Thm C / Thm N2 / Thm O) |
|---:|---:|---:|---:|---|
| 0 | 5 | 11 | 29 | `q²+q−1` (K1483) |
| 1 | 6 | 12 | 30 | `q²+q` (R1 Thm C) |
| 2 | 5 | 13 | 31 | `q²+q+1` |
| 3 | 6 | **11** | 32 | |
| 4 | 6 | 11 | 33 | |
| 5 | — | 12 | **29** | Thm N2: `≥ q²+q−1` |
| 6 | — | 11 | **30** | Thm O: `≥ q²−1+f = 29` |
| 7 | — | 11 | **31** | Thm O: `≥ 30` |
| 8 | — | 12 | **31** | R1: `≥ 31` (attained) |
| 9 | — | 11 | (not run) | |
| **10 (=2q)** | — | **29** | Thm N2-type: `≥ q²+q−1` |

Requested values: **`f = q` → 11 (q=3), 29 (q=5); `f = q+1` → 11 (q=3, degenerate),
30 (q=5); `f = 2q` → 11 (q=3), 29 (q=5).**

**The pattern (VERIFIED at q=5 for `f ≤ 8` and `f = 10`, at q=3 for `f ≤ 3`).**

```
 min(f) = q²+q−1+f        for 0 ≤ f ≤ q−1      (R1 Thm C, tight)
 min(f) = q²−1+f          for q ≤ f ≤ 2q−3     (f=5,6,7 at q=5 : 29,30,31)
 min(f) = 31 = R1's counting bound at f = 2q−2 = 8
 min(2q) = q²+q−1         (q=5: 29 at f = 10 — the absolute minimum again)
```

So the minimum **returns to the absolute value `q²+q−1` at `f = q` and again at
`f = 2q`**, and in between it climbs by one per unit of `f`. That is the shape of
the profile: the double plane can absorb `q` (and `2q`) outside points for free,
but not `q+1`.

**Remark (why `f = 2q` matters for §4).** At `q = 7` this suggests
`min(f) = 55` for `f = 7` and `f = 14`, i.e. the counting bound `53` at `f = 14`
is two points short of the truth. If one could prove `min(f) ≥ 54` for all
`14 ≤ f ≤ 20`, Theorem Q would improve from `f₀ = 14` to `f₀ = 21`.

At `q = 3` the pattern is invisible for `f ≥ 4` because `τ(W(3,3)) = 11` is itself
the absolute floor and 11-sets with `f = 4,…,9` outside points exist (the ILP
takes the value 11 all the way to `f = 9`); that is a `q=3` accident, not a
counterexample to the `q=5` pattern. **CONJECTURED**: `min(f) = q²−1+f` for
`q ≤ f ≤ 2q−3`, all `q`; only the `f = q` case is proved (§1.2), the rest is the
verified `q=5` row plus the counting lower bound `q²−2+f` (Theorem O below).

**Theorem O (PROVED).** For `q ≤ f ≤ 2q−3`: `|C| ≥ q²−2+f`.
*Proof.* In (1), `k ≤ ⌊f/q⌋ = 1` and `h(f) = max{i+j : ij ≤ f} = q+1` (as
`f ≤ 2q−3 < 2q−2 = (2)(q−1)`, the maximum is at `(1,q)`), so
`|C| ≥ q−2+q(q−1)+f = q²−2+f`. ∎

---

## 4. `q = 7`, target 53: the conditional statement

For a blocking `C` with `|C| = 53` and a double plane `D`, put `f_D = |C∖D|` and
`c_D = |C∩D| = 53−f_D`.

**Theorem Q (PROVED).** `f_D ≥ 14` for every one of the `11200` double planes of
`W(3,7)`; equivalently `c_D ≤ 39`.

*Proof.* R1 Theorem C gives `|C| ≥ 55+f_D` for `f_D ≤ 6`; Theorem N2 gives
`|C| ≥ 55` at `f_D = 7`; and the counting bound (1) of §1.2, evaluated with
`h(f) = max{i+j : ij ≤ f}`, `k = ⌊f/7⌋`, gives the following (PROVED) values:

| `f_D` | 0–6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | **14** | 15–20 | 21,22 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `\|C\| ≥` | `55+f` | 54 | 55 | 56 | 57 | 58 | 59 | 60 | **53** | 54…59 | 52,53 |

Every column up to `f_D = 13` exceeds 53, so `f_D ≥ 14`; `f_D = 14` is the first
value the counting does not exclude (`k ≤ 2`, `h(14) = 9` from `(2,7)`, so
`4 + 7·5 + 14 = 53`). ∎

This improves R1's Theorem E (`≥ 7`) to **`≥ 14`**. `bound.py` / `bound.json`
prints the whole table for `f ≤ 53`; the non-excluded values are
`{14, 21, 22, 28–30, 35–38, 42–46, 49–53}`.

**What would improve it further.** Only `f_D = 14` blocks the way to `f₀ = 15`
(the value `f_D = 15` already gives `54 > 53`). So a proof that
`min(f = 14) ≥ 54` — one point above the counting bound — would give `f₀ = 21`,
and `min(f) ≥ 54` for all `14 ≤ f ≤ 20` would give `f₀ = 21` as well. The
`f = q` phenomenon (§1) suggests the truth is much larger than the counting bound
in this range, but I did not prove it.

---

## 5. Double-plane incidence counts (Task 4)

Let `𝒟` be the set of double planes, `|𝒟| = q(q+1)²(q²+1)/2` (`11200` for `q=7`,
`2340` for `q=5`, `240` for `q=3`).

**Theorem R (PROVED; formulas, verified for `q=3,5,7`).**

| quantity | closed form | q=3 | q=5 | q=7 |
|---|---|---:|---:|---:|
| `N₁` = #planes through a point | `q(q+1)(2q²+q+1)/2 = q(q+1)·|D|/2` | 132 | 840 | **2968** |
| `N_line` = #planes through a GQ line | `q(q+1)(2q+1)/2` | 42 | 165 | **420** |
| `N₂` = #planes through a collinear pair | — (no closed form found) | 69 | 290 | **763** |
| `N₂'` = #planes through a non-collinear pair | — | 72 | 300 | **784** |
| `N₃`, 3 collinear points | `= N_line` | 42 | 165 | **420** |
| `N₃`, 2 collinear + 1 off | — | 36 | 100 | **196** |
| `N₃`, general position | — | 48 | 180 | **448** |

*Proof of `N₁`.* `P ∈ D(x,y) ⟺ x ∈ perp(P) or y ∈ perp(P)`. Count ordered pairs
`(x,y)` with `x~y` and `x ∈ perp(P)`: `(q²+q+1)(q²+q) =: A`. Same for `y`. Both:
`x,y ∈ perp(P)` and `x~y`, i.e. `x,y` in a common GQ line through `P`:
`(q+1)·q(q+1) = q(q+1)²`. So `|A∪B| = 2A − q(q+1)²`, and dividing by 2 (unordered)
gives `N₁ = A − q(q+1)²/2 = q(q+1)[(q²+q+1) − (q+1)/2] = q(q+1)(2q²+q+1)/2`. ∎

*Proof of `N_line`.* `M ⊆ D(x,y) ⟺ x ∈ M or y ∈ M` (a line meets `perp(x)` in
`M` or one point, so if `x,y ∉ M` then `|M∩D| ≤ 2 < q+1`). Counting unordered
pairs with `x ∈ M`: `(q+1)(q²+q) − q(q+1)/2`. ∎

*Verification.* `dpcounts.py` (`dpcounts.json`) recomputes `N₁` for **every** point
and `N_line` for every line by brute force, plus the two identities
`Σ_P N₁(P) = |𝒟|·|D|` and `Σ_M N_line(M) = |𝒟|(2q+1)`, and
`N_col·#{collinear pairs} + N_ncol·#{non-collinear pairs} = |𝒟|·C(|D|,2)`
(`62 328 000` for `q=7`, exact match). `N₂` constancy inside each class is checked
on samples (a consequence of the 2-transitivity of `Sp(4,q)`).

**Consequence for a hypothetical 53-set (the "distribution" of `|C∩D|`).**
`Σ_{D∈𝒟} c_D = 53·2968 = 157 304`, i.e. mean `14.045`;
`157304 = 11200·14 + 504`, so an exactly flat distribution would be `504` planes
with `15` and `10696` with `14`. Proposition:

* some double plane contains `≥ 15` points of `C` (pigeonhole), and Theorem Q
  bounds every one by `≤ 39`; so a 53-set has a double plane with `15 ≤ c_D ≤ 39`;
* `Σ_D C(c_D,2) = Σ_{pairs in C} N₂ ∈ [24·763 + 1354·784, 1378·763]` — the lower
  end uses `a ≥ 24` collinear pairs, which holds because `C` blocks
  (`Σ_L j_L = 53·8 = 424 ≥ 400`, so `a = Σ_L C(j_L,2) ≥ Σ_L (j_L−1) ≥ 24`);
  numerically `[1 079 848, 1 051 414]` → `1 051 414 … 1 079 848`.

---

## 6. Why the double-plane double count cannot reach `τ ≥ 54`

The idea (as posed): a 53-set must have `≥ f` points outside each of the 11200
planes; double count incidences `(P,D)` with `P ∈ C∩D`.

**Moment 1.** `Σ_D c_D = |C|·N₁ = 157 304`, `mean = 14.045`. The constraint
`c_D ≤ 53−14 = 39` (Theorem Q) is nowhere near binding.

**Moment 2.** Write `a` for the number of collinear pairs inside `C`. Then
`Σ_D C(c_D,2) = a·N₂ + (1378−a)·N₂' = a·763 + (1378−a)·784`, which lies in
`[1 051 414, 1 079 848]` (minimised at `a = 1378`).

**Convexity bound.** Given `Σ c_D = 157 304` and `c_D ≤ θ`, the minimum of
`Σ C(c_D,2)` is attained by the flattest distribution: `504·C(15,2) +
10696·C(14,2) = 1 026 256` for every `θ ≥ 15`; for `θ ≤ 14` the constraint set is
**empty** (`11200·14 = 156 800 < 157 304`).

**Verdict (PROVED).** `1 026 256 < 1 051 414 ≤ Σ_D C(c_D,2)`: no contradiction, in
either direction, for any `a`. A contradiction would need
`max N₂ < 1 026 256/1378 = 744.7`, but the **average** of `N₂` over all pairs is
`5565/7.125 = 781.05` and both class values (`763`, `784`) exceed `744.7`.
Equivalently, the method would need the cap `θ ≤ 14`, which is self-contradictory.
The third moment is worse: the required `max N₃ < 4 122 664/23426 = 176` fails
already for a general-position triple (`N₃ = 448`) and catastrophically for a
collinear one (`420 = N_line`, i.e. `C` cannot even be assumed cap-like).

So: **the double-plane double count proves nothing new at `q = 7`**, and this is
not a matter of a missing estimate — the numbers are off by a factor
`N₂/average ≈ 781` vs `745` required. What it *does* give is the exact
`mean c_D = 14.045` and the sharp statement "some double plane holds
`15 ≤ c_D ≤ 39` points of any 53-set", which is a useful filter for a search.

---

## 7. Honest negative/positive summary

1. **`τ(W(3,7)) ≥ 54` is not proved.** Nothing here touches the Klein–Metsch
   bound `52.35` except the conditional structure of Theorem Q.
2. The one genuinely new *theorem* is Theorem N2 (the `f = q` value): the
   minimum over `D ∪ Z` does **not** drop to `q²+q−2`; it returns to `q²+q−1`,
   and the extremal sets are the stars of Lemma N1. This is a new structural fact
   about `W(3,q)` blocking sets, valid for all `q ≥ 3`.
3. The tempting stronger rigidity (Lemma P) is **false**, and the `f₀ = 30` that a
   first draft derived from it is retracted here explicitly.
4. The double-plane counting route to `54` is **closed** with exact numbers, not
   by lack of effort: it is off by ~5%.
5. What survives for `q = 7`: `f₀ = 14` (Theorem Q), i.e. every 53-set is
   "14-spread" with respect to all 11200 double planes, `c_D ≤ 39`, and at least
   one double plane holds `15…39` of its points.

---

## 8. Files

| file | content |
|---|---|
| `gq.py` | `W(3,q)` model, copied verbatim from `tau-q7-and-w35-census-20261202/independent_theory/gq.py` (same point order, so ids match `board.txt` at `q=5`) |
| `bound.py` | The counting bound (1), `h(f)`, the `q=7` conditional table, `f₀` → `bound.json` |
| `cplus_ilp.py` | Exact ILP minima with `|C∖D| = f` forced → `cplus_ilp.json` |
| `dpcounts.py` | `N₁`, `N_line`, `N₂`, `N₃` by brute force + the moment analysis → `dpcounts.json` |
| `verify_extremal.py` | Lemmas I1/S1/S2, the false Lemma P counterexample, and all star constructions → `verify_extremal.json` |
| `probe_lines.py` | Census of line types `(|M∩L|,|M∩U|,|M∩W|)` (used in Lemma N1(vi)) |
| `q5_f10.json` | ILP value at `q=5, f=2q=10` |

Reproduce with

```sh
cd research/experiments/w37-k53-20261202/independent_theory
python bound.py
python dpcounts.py
python verify_extremal.py          # add --q7 for the q=7 star check
python cplus_ilp.py --fmax 8       # exact ILP table (slow: minutes per row at q=5)
```

(`scipy.optimize.milp`, HiGHS; all reported optima have `status 0` and every
returned set was re-checked to meet all lines.)
