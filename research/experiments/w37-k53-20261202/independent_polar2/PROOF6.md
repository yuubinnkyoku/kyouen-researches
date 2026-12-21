# PROOF6 — Second-order identities for `m`-ovoids of `W(3,q)`: three new identities, and why the ghost still passes

Session 2026-12-02. Directory `research/experiments/w37-k53-20261202/independent_polar2/`.
Continuation of K1520 / `independent_segre/PROOF5.md` (first order + arithmetic blindness)
and K1516 (ghost theorem). Task: go one order higher — derive an identity involving
**pairs** of non-isotropic lines, a **line and a point**, or the squared line counts —
and test whether the ghost design still satisfies it.

Labels: **PROVED** = proof written below, symbolic/structural (`symbolic_second_order.py`,
`ghost_order3.py`); **VERIFIED** = machine-checked *exactly* on explicit objects
(`verify_second_order.py`, `local_stats.py`, 12 explicit `m`-ovoids at `q = 3,5,7`);
**NOT PROVED** = true on every available witness, no proof; **FAILED** = attempted, produced
no exclusion; **GHOST-PASS** = the ghost/free-distribution satisfies the identity.

---

## 0. Headline

1. **PROVED (Thm D, new).** A genuine second/third-order identity exists and does **not** follow
   from the perp numbers by linearity: counting *triples* of `S`-points via planes gives
   `Σ_{noniso L} C(|S∩L|,3)` in closed form,

   ```
   Σ_{noniso L} C(|S∩L|,3)  =  m q (m−1)(q²+1)(mq − 3m + q + 3) / 6 .
   ```

   (Derivation: every 3-subset of `PG(3,q)` is collinear or spans a unique plane; every plane is
   `perp(p)` for a unique pole `p`, so `Σ_π C(t_π,3)` is a polynomial in `(q,m)`; then
   `Σ_π C(t_π,3) = C(|S|,3) + q·#(collinear triples)`.) **VERIFIED** exactly on 12 witnesses.

2. **PROVED (Thm E, new — the decisive one).** The third moment is **not independent
   information**: for *any* distribution symmetric under `j ↦ 2m−j` (which `n_j` is, by the
   polar-pair identity `n_j = n_{2m−j}` of K1520 Thm A),

   ```
   Σ_j C(j,3) n_j  =  (m−1) Σ_j C(j,2) n_j  +  (C(m,3) − (m−1)C(m,2)) · q²(q²+1) .
   ```

   Hence the `n_j` distribution of an `m`-ovoid has **exactly two independent moment
   invariants**; every symmetric moment of order ≤ 3 is a function of those two. So the ghost
   passes **provably**, not accidentally, and no moment identity of order ≤ 3 can ever
   discriminate. **GHOST-PASS.**

3. **VERIFIED (Thm F, new).** Order **4** is the first free moment, and it is genuinely
   **set-dependent**: `Σ_{noniso L} C(|S∩L|,4)` takes the values `390` and `402` on two different
   2-ovoids of `W(3,7)`, and `12378 / 12464 / 12686` on three different 4-ovoids of `W(3,7)`,
   while every moment of order ≤ 3 is identical. Therefore **no identity of the form
   "moment₄ = polynomial in (q,m)" can exist** — this closes one more family of levers.

4. **VERIFIED / NOT PROVED (Thm G, new).** A **local** second-order identity, sharper than the
   global moment relations, holds on all 12 witnesses:

   ```
   ∀ p ∈ S :   Σ_{noniso L ∋ p} (|S∩L| − 1)²  =  q(m²q − 3m² + mq + 5m − q − 2) .
   ```

   The right side is a non-negative integer for all `(q,m)` (so it is not an obstruction), but
   constancy at each point is **not** implied by the moment system — it is a new *local*
   structural regularity, and a real necessary condition for a hypothetical 3-ovoid of `W(3,7)`
   (`v_p = 441 = 21²` for all 150 points). Not proved; stated as an open lemma.

5. **FAILED** as an exclusion lever. Everything above is satisfiable at `(7,3)`, at `(3,1)`
   (Thas-forbidden) and at `(3,3)`. The fourth-order window left open by the plane relation is
   vacuous (`K₄ ∈ [0,430500]` at `(7,3)`, ghost value `3092`).

---

## 1. Notation

`S` is an `m`-ovoid of `W(3,q)` (`q` odd prime), i.e. `|S∩L| = m` for every totally isotropic
line. `N = |S| = m(q²+1)`, `v = (q+1)(q²+1)` = number of points = number of planes of `PG(3,q)`,
`NL = q²(q²+1)` = number of **non-isotropic** lines. Polarity `⊥` (symplectic): on non-isotropic
lines it is a fixed-point-free involution `L ↔ L^⊥` with `L` skew to `L^⊥`. Planes ↔ points
bijectively (`π = perp(pole)`).

`n_j := #{non-isotropic L : |S∩L| = j}`, and by K1520 Thm A

```
n_j = n_{2m−j} ,  Σ n_j = NL ,  Σ j n_j = m·NL ,
Σ C(j,2) n_j = C(N,2) − (q+1)(q²+1) C(m,2)  =:  P₂ .
```

Plane intersections (`K1520` §1.2): `|S∩perp(p)| = (q+1)m − q` if `p ∈ S`, `= (q+1)m` otherwise.

---

## 2. Theorem C — second-order blindness: point+line flags and pairs of lines — PROVED

### 2.1 Line-and-point flag identity (task idea 1)

For `p ∈ S`, the non-isotropic lines through `p` are the `q+1`-line pencil minus the isotropic
ones: `q²+q+1 − (q+1) = q²` lines. Every `y ∈ S` with `y ∉ perp(p)` determines exactly one
non-isotropic line `py` through `p`, and every point of `S∩L∖{p}` on such an `L` is such a `y`.
Therefore

```
Σ_{L noniso, p∈L} |S∩L|  =  q²  +  |{ y ∈ S : y ∉ perp(p) }|
                          =  q² + N − ((q+1)m − q)
                          =  q·m(q−1) + q² + q        (p ∈ S)          (C-in)
Σ_{L noniso, p∈L} |S∩L|  =  N − (q+1)m = q·m(q−1)     (p ∉ S)          (C-out)
```

Both are integer-valued polynomials in `(q,m)`. **Independent consistency check (PROVED,
machine-checked in `symbolic_second_order.py`):** summing (C-in)/(C-out) over the poles gives
`N·(C-in) + (v−N)·(C-out) = (q+1)·m·NL`, i.e. `Σ_p Σ_{L∋p} |S∩L| = (q+1)Σ_L |S∩L|`; sympy
returns `0` for the difference.

**VERIFIED** per point on all 12 witnesses (`checks.L1_ok = True` for every one; violations
`l1_bad = []`). An independent derivation via the polarity (`L ↦ L^⊥` maps non-isotropic lines
`⊆ perp(x)` to non-isotropic lines through `x`) gives the same value — the identity is
over-determined.

### 2.2 Pairs of non-isotropic lines (task idea 2)

The "sum over pairs" of the task is **already first order in disguise**:

```
Σ_{noniso L} C(|S∩L|,2)  =  C(N,2) − (q+1)(q²+1)C(m,2) = P₂                (pairs of S-points
                                                                           joined by a
                                                                           non-isotropic line)
Σ_{noniso L} |S∩L|²  =  2P₂ + m·NL                                          (second moment)
Σ_{{L,M} noniso, L∩M ≠ ∅, L≠M} |S∩L||S∩M|  =  Σ_p σ_p² − Σ_L |S∩L|² ,  σ_p = (C-in)/(C-out)
Σ_{{L,M} noniso skew} |S∩L||S∩M|  =  (Σ_L|S∩L|)² − Σ_L|S∩L|² − (meeting sum)
Σ_{polar pairs {L,L^⊥}} j_L·j_{L^⊥}  =  m·Σ j n_j − ½ Σ j² n_j
```

with every right-hand side an explicit polynomial in `(q,m)` (all formulas produced and
factored in `symbolic_second_order.json`). So **every second-order line-pair statistic is a
function of `(q,m)` alone** — `|S∩L||S∩M|` weights only ever see `Σ j n_j` and `Σ j² n_j`.
This is the second-order analogue of K1520 Theorem B, and it is why the numbers `n_j` (not the
pair statistics) are the only place freedom can hide.

---

## 3. Theorem D — the third moment is determined (new) — PROVED

**Statement.** For every `m`-ovoid `S` of `W(3,q)`,

```
Σ_{noniso L} C(|S∩L|,3)  =  m q (m−1)(q²+1)(mq − 3m + q + 3) / 6 .          (D)
```

**Proof.** Let `Col` be the number of collinear triples of `S` and `Σ_π C(t_π,3)` the sum over
all planes `π` of `C(|S∩π|,3)`.

(i) *Plane side is a polynomial.* Every plane is `perp(p)` for a unique pole `p`, so

```
Σ_π C(t_π,3) = N·C((q+1)m − q, 3) + (v − N)·C((q+1)m, 3) .                  (D1)
```

(ii) *Triple side.* Every 3-subset of `PG(3,q)` is either collinear or spans a unique plane
(three projective points span at most a projective plane). A collinear triple lies in exactly
`q+1` planes (the pencil through its line); a non-collinear triple in exactly one. Hence

```
Σ_π C(t_π,3) = (C(N,3) − Col)·1 + Col·(q+1) = C(N,3) + q·Col .              (D2)
```

(iii) Combine (D1),(D2): `Col = (Σ_π C(t_π,3) − C(N,3))/q`, and a collinear triple lies either
on an isotropic line (`(q+1)(q²+1)` lines, `C(m,3)` triples each) or on a non-isotropic one, so

```
Σ_{noniso L} C(|S∩L|,3) = Col − (q+1)(q²+1)C(m,3) .
```

Substituting (D1) and simplifying with sympy gives exactly (D). ∎

`Col` and the right side of (D) are automatically non-negative and, on the grid
`3 ≤ q ≤ 25` odd, `0 ≤ m ≤ q+1`, always integers (`symbolic_second_order.json`:
`integrality_failures_all_qm = []`, `T3_negative_points = []`). So Theorem D is *not* a new
integrality condition — it is a new **identity**. **VERIFIED** exactly on all 12 witnesses
(`checks.T3_ok`, `checks.Col_ok`, `checks.plane3_ok` all `True`).

**Why it is genuinely third order:** `C(j,3)` is not in the span of `{1, j, C(j,2)}`, so (D)
cannot be obtained from the two known moments by linearity. It is a *new* constraint on the
shape of `n_j` — and yet (next section) it turns out to be implied by them after all, because
of the polar symmetry.

---

## 4. Theorem E — the third moment collapses onto the first two — PROVED

**Statement.** Let `n : {0,…,2m} → Z` be *any* function with `n_j = n_{2m−j}`. Then

```
Σ_j C(j,3) n_j  =  (m−1) Σ_j C(j,2) n_j  +  (C(m,3) − (m−1)C(m,2)) · Σ_j n_j .   (E)
```

**Proof.** It suffices to check the identity on each symmetric pair
`{j, 2m−j}`, `j = 0,…,m`, i.e. to prove the polynomial identity

```
C(j,3) + C(2m−j,3)  =  (m−1)( C(j,2) + C(2m−j,2) )  +  2α ,
α = C(m,3) − (m−1)C(m,2) .
```

The left side is a polynomial in `j` whose `j³` terms cancel (leading terms `j³/6` and `−j³/6`)
and whose `j²` coefficient is `m−1`; the right side is quadratic with `j²` coefficient `m−1`;
the constant term matches by construction of `α`. Two quadratics with the same `j²` and the
same constant differ by a multiple of `j`, and `j = 0` (a pair, not the middle point) forces
that multiple to vanish. Sympy returns `0` for the difference
(`ghost_order3.json: F1_pair_polynomial_identity = 0`). ∎

**Corollary E1 (the decisive negative result).** For an `m`-ovoid, combining (E) with K1520
Thm A (`n_j = n_{2m−j}`) and with the two known moments,

```
Σ_j C(j,3) n_j  =  (m−1) P₂  +  α(m)·q²(q²+1) ,
α(m) = C(m,2)(1−2m)/3 .
```

The right side is Theorem D's value — sympy confirms `T3_plane − T3_linear = 0` identically in
`(q,m)` (`ghost_order3.json: F1_difference = "0"`). So (D) is a **consistency theorem**, not new
information, and:

> the non-isotropic line distribution has **exactly two independent determined moments**;
> every symmetric moment of order ≤ 3 is a function of them.

**Corollary E2 (GHOST-PASS, proved not checked).** A ghost is by definition a non-negative
integer solution of the two moment equations plus the polar symmetry. By (E) **every** such
ghost satisfies (D) identically. Hence the ghost cannot fail a second-order identity of order
≤ 3 — there is nothing to test, and the numeric agreement reported in §5 is forced, not lucky.

*[This explains an apparent coincidence: `PROOF5.md`'s (7,3) ghost
`{0:1,1:464,2:760,4:760,5:464,6:1}` and `ghost_nj.json`'s (7,3) ghost
`{0:175,2:1050,4:1050,6:175}` both give `Σ C(j,3)n_j = 7700`, and so does every ghost at
(7,3) — e.g. the family in §5 — because 7700 is forced.]*

---

## 5. Theorem F — order 4 is the first free moment, and it is set-dependent — VERIFIED

### 5.1 Ghost families with identical moments 1–3 but different `K₄`

At `(q,m) = (7,3)` the symmetric moment system is 2-dimensional. Writing
`c_i = n_i = n_{6−i}`, the count and second moment give `c₂ = 2625 − 4c₁ − 9c₀`, and then
Theorem D is automatically satisfied. Explicit ghosts (`ghost_order3.py`, exact integers,
`Σn = 2450`, `Σjn = 7350`, `P₂ = 9975`, `T₃ = 7700` for **all** of them):

| `n₀,n₁,n₂,n₃=e` | `T₃` | `K₄ = Σ_j C(j,4)n_j` |
|---|---|---|
| `0, 467, 757, 2` | 7700 | **3092** |
| `0, 468, 753, 8` | 7700 | **3093** |
| `0, 469, 749, 14` | 7700 | **3094** |
| `0, 470, 745, 20` | 7700 | **3095** |
| `0, 471, 741, 26` | 7700 | **3096** |
| `0, 472, 737, 32` | 7700 | **3097** |

Similarly at `(3,2)`: ghosts `{0:c,1:…,2:…,3:…,4:c}` from `c₀ = 5` to `c₀ = 10` all have
`T₃ = 60` and `K₄ = 5,…,10`; at `(7,2)`, `K₄ = 292,…,297`; at `(5,3)`, `K₄ = 672,…`
— while the *real* 3-ovoid of `W(3,5)` has `K₄ = 779` and the real 2-ovoid of `W(3,3)` sits at
`K₄ = 10`, the top of its ghost window. The ghost of `PROOF5.md` is the `K₄ = 3095` member.

### 5.2 `K₄` is set-dependent: two m-ovoids with the same `(q,m)`, different `K₄`

`verify_second_order.py` (12 witnesses, all moments 1–3 matching the closed forms exactly):

| `(q,m)` | witnesses | `K₄` values | verdict |
|---|---|---|---|
| (3,2) | 2 (`m2_q3`, `w35_m2_q3` — non-equal sets) | 10 | equal |
| (5,2) | 1 | 84 | — |
| (5,3) | 1 | 779 | — |
| **(7,2)** | 5 | **390, 402** | **SET-DEPENDENT** |
| **(7,4)** | 3 | **12378, 12464, 12686** | **SET-DEPENDENT** |

**Consequence (PROVED from the verification):** `Σ_{noniso L} C(|S∩L|,4)` is not a function of
`(q,m)`. Hence **no identity of the form `K₄ = polynomial(q,m)` exists**, and every "moment"
lever stops at order 3. This sharpens `PROOF5.md` §6: the discriminating information is *not*
in the shape of `n_j` "beyond two moments" — it starts at the **fourth** moment, and the fourth
moment is itself set-dependent.

### 5.3 The order-4 plane relation and why it is vacuous

The same plane count at order 4: a 4-subset is collinear, spans a unique plane, or spans all of
`PG(3,q)` (this is where `k=4` breaks `k=3`). With
`D := #{4-subsets of S spanning PG(3,q)}` and `K₄` as above,

```
D  =  C(N,4)  +  q·K₄  −  Σ_π C(t_π,4)                                       (F)
```

one equation in two unknowns. **VERIFIED exactly** (`D` computed directly from `4×4`
determinants mod `q`, for the four witnesses with `C(N,4) ≤ 3·10⁶`): `(3,2)` both sets:
`D = 3375`; `(5,2)`: `D = 217845`; `(5,3)`: `D = 1135870` — every one matching (F)
(`D_relation_ok = True`).

At `(7,3)`: `Σ_π C(t_π,4) = 3013500`, `C(150,4) = 20260275`, so
`K₄ = (D − 17246775)/7` and with `D ∈ [0, C(N,4)]` the window is `K₄ ∈ [0, 430500]` — the ghost
values `3092…3097` are `10²` times inside it. A crude geometric bound
(`D ≤ C(N,4) − Col·(N−3)/4`, each 4-set containing at most 4 collinear triples) gives
`K₄ ≤ 387975`, still vacuous. So (F) is a **relation, not a constraint**.

---

## 6. Theorem G — a local second-order identity — VERIFIED (12/12), NOT PROVED

The global identities above all reduce to the two moments. The **local** squared version does
not. For `p ∈ S` put

```
v_p  :=  Σ_{L non-isotropic, p∈L} (|S∩L| − 1)²
      =  #{(y,z) : y,z ∈ S∖{p}, p,y,z collinear, py non-isotropic}
      =  Σ_{y ∈ S, y∉perp(p)} ( |S ∩ py| − 1 ) .
```

**Aggregate (PROVED).** `Σ_{p∈S} v_p = Σ_L j_L (j_L−1)² = 6·T₃ + 2·P₂`, a polynomial; and
`(6T₃+2P₂)/N = q(m²q − 3m² + mq + 5m − q − 2)`, also a polynomial. **VERIFIED** on all 12
witnesses (`local_stats.py: identity_ok = True`).

**Local form (VERIFIED, NOT PROVED).** On every one of the 12 witnesses the value is the *same
for every* `p ∈ S`, and equals the mean:

| `(q,m)` | witness(es) | `v_p` for all `p` | distinct values |
|---|---|---|---|
| (3,2) | `m2_q3`, `w35_m2_q3` | 33 | **1** |
| (5,2) | `calib_q5_m2` | 105 | **1** |
| (5,3) | `m3_q5` | 205 | **1** |
| (7,2) | 5 witnesses (`partition_2ovoids` 1–4, `m2_32`) | 217 | **1** |
| (7,4) | 3 witnesses (`m4_41`, `m4_42`, `m4_from_2ovoids`) | 721 | **1** |

```
   v_p  =  q ( m²q − 3m² + mq + 5m − q − 2 )      for every p ∈ S .           (G)
```

Calibration values `v(q,m)`: `(3,1)=9`, `(3,2)=33`, `(5,1)=25`, `(5,2)=105`, `(5,3)=205`,
`(3,3)=57`, `(7,2)=217`, **(7,3)=441=21²**, `(7,4)=721`, `(9,5)=1881`, `(11,6)=4081`,
`(13,7)=7813`. All are non-negative integers, so (G) **cannot exclude any `(q,m)`** — it is a
regularity, not an obstruction. But note:

* (G) is **not** implied by the moment system (the moments fix only the *sum* over `p`; the
  12-witness constancy is an extra fact, and it is the first second-order statement in this
  whole study that is not a consequence of `(q,m)` alone — it constrains the *distribution of
  `S` among the non-isotropic lines through each of its own points*).
* It is a **usable necessary condition**: a 3-ovoid of `W(3,7)`, if it existed, would need
  `v_p = 441` at all 150 points, and `n_j` with `K₄ = (D−17246775)/7`, `D ∈ [0,20260275]`,
  `D ≡ 0 (mod 7)`.
* **Open lemma (the honest gap):** prove `v_p` is constant in `p`. The polarity converts
  `v_p` into `Σ_{M noniso ⊆ perp(p)} (2m−1−|S∩M|)²`, but no argument found here forces
  constancy; the natural candidates (double counting flags, (D2)-style triple counts) all
  collapse back to the aggregate identity.

---

## 7. Answer to the ghost question (task idea 3)

> *Does the ghost design of K1516 (`j_L = m` on the `q+1` lines through a fixed point, `0`
> elsewhere) extend to a "ghost m-ovoid" satisfying the second-order identity?*

* The K1516 ghost is a weighting of the **isotropic** (GQ) lines; the identities of this note
  live on the **non-isotropic** lines. The correct ghost to test is therefore the `n_j` ghost of
  `PROOF5.md` §2.5 (`independent_segre/ghost_nj.py`), which is what the moment identities see.
* **Theorem E answers this affirmatively and for all ghosts at once**: any symmetric `n_j`
  satisfying the two moment equations satisfies Theorem D identically. So the ghost passes
  **provably**, and so does every other ghost — the identity has zero discriminating power at
  the distribution level. **GHOST-PASS**, but not as new information: it is a proof that the
  order-≤3 hierarchy is **degenerate**.
* Conversely, that degeneracy is itself the interesting finding: the ghost world is *not* merely
  "a solution exists" (K1516/K1520); it is "the third moment cannot even be posed as an
  independent test".

---

## 8. Calibration protocol (K1516 §5b / K1520 §4)

A candidate necessary condition must allow `(3,2),(5,2),(5,3),(7,2),(7,4),(9,5),(13,7)` and
forbid `(q,1)` for odd `q` and `(3,3)`. Scorecard of everything in this note:

| candidate | allows the 7 good points | forbids `(q,1)` odd | forbids `(3,3)` | verdict |
|---|---|---|---|---|
| Thm C (C-in)/(C-out) — integer-valued polynomials | yes | no | no | **FAILED** (blind) |
| Thm C′ second-order line-pair sums (§2.2) | yes | no | no | **FAILED** (functions of the moments) |
| Thm D third moment (new) | yes | no | no | **FAILED** as a condition — but **PROVED** as an identity, and implied by Thm E |
| Thm E collapse of the third moment | — | — | — | **PROVED** (explains the failures) |
| Thm F `K₄` | not a function of `(q,m)` at all | — | — | **FAILED** as an identity; **new lead** (order ≥ 4) |
| Thm G local constancy `v_p` | yes (value is a non-negative-int polynomial) | no | no | **VERIFIED/NOT PROVED** — a regularity and a search-pruning condition, not an obstruction |

So the discrimination target `P(5,3)=P(7,2)=P(7,4)=P(9,5)=P(13,7)=true`, `P(7,3)=false`,
`P(q,1)=false` is **still not achieved**. What changed is the *location* of the blind spot: it is
no longer "the moments of `n_j`" (they are exhausted at order 3) but the **fourth-order and
local** data, and §5.2/§6 identify precisely which invariants those are.

---

## 9. What a future lever must use (updated)

1. **Not** moments of `n_j` of order ≤ 3 — Theorem E proves they are two-dimensional and
   functions of `(q,m)`. Not order 4 as an identity — Theorem F proves `K₄` is set-dependent.
2. **`D`, the number of general-position 4-subsets** (`4×4` determinant `≠ 0`), equivalently the
   number of "quadrangles spanning `PG(3,q)`" inside `S`. It is the unique unknown in the
   order-4 plane relation (F). Any theorem bounding `D` for `m`-ovoids would immediately bound
   `K₄` — this is the sharpest concrete target produced by this session, and it is *not* a
   moment statement.
3. **The local invariant `v_p`** (§6) and its proof. It is the only second-order quantity found
   here that is not a function of `(q,m)`, yet is empirically constant on all 12 witnesses; a
   proof would give a genuine new structural theorem, and a counterexample-finder for `(7,3)`
   could use constancy as a pruning rule.
4. Still needed as always (K1516 §6, K1520 §3): something that reproduces Thas (`(q,1)`
   impossible) before it is allowed to speak about `(7,3)`.

---

## 10. Files

| file | role | output |
|---|---|---|
| `board.py` | self-contained `W(3,q)`: points, isotropic/non-isotropic lines, polarity, planes, `n_j`, `4×4` determinant count `D`, witness loader | — |
| `symbolic_second_order.py` | Thm C (C-in/C-out, pair-of-line sums), Thm D, Thm F window: sympy derivation + integrality grid `3≤q≤25` | `symbolic_second_order.json` |
| `verify_second_order.py` | Thm C/D per point and per line on 12 explicit `m`-ovoids; `K₄` set-dependence; `D` by direct determinant count | `verify_second_order.json`, `verify_stdout.txt` |
| `ghost_order3.py` | Thm E (proof + pair polynomial), ghost families (`K₄ = 3092…3097` at (7,3)), order-4 window | `ghost_order3.json`, `ghost_stdout.txt` |
| `local_stats.py` | Thm G: per-point `v_p`, aggregate identity, constancy test | `local_stats.json`, `local_stdout.txt` |

Witness sources (read-only, unmodified): `independent_theory4/m2_q3.json`,
`independent_theory4/m3_q5.json`, `independent_segre/w35_m2_q3.json`,
`independent_ladder37/calib_q5_m2.json`, `independent_m3_partitions/partition_2ovoids.json`,
`independent_m3/m2_32.json`, `independent_m3/m4_41.json`, `independent_m3/m4_42.json`,
`m4_from_2ovoids.json`.

No git commit/push, no PDF/HTML, no files written outside this directory, no `__pycache__`
left behind.
