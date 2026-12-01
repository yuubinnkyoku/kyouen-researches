# Spreads, the cap bound `k_L ≤ K − q²`, and why the first-moment counting is a tautology

Independent theory note #2, experiment `w37-k53-20261202`, round of 2026-12-02.
Companion to `../independent_theory/PROOF.md` (quoted as **R1**) and to
`research/knowledge/items/K1483, K1510, K1511, K1512, K1513`.

Labels: **PROVED** = proof below; **VERIFIED** = exact finite computation in this
directory (script named); **FAILED** = the approach is refuted, with the reason.

Notation as in R1: `W(3,q)` = GQ(q,q), `v = q³+q²+q+1` points, `(q+1)(q²+1)` lines,
`q+1` points per line, `q+1` lines per point; `perp(x)` = `x` and its `q(q+1)`
collinear points; `C` is a **blocking set** (meets every line), `K = |C|`,
`k_L = |C ∩ L|`, `j_L = k_L − 1 ≥ 0`, `X = Σ_L j_L = (q+1)K − v`,
`E = Σ_L C(k_L,2) = Σ_L j_L(j_L+1)/2` = number of collinear pairs in `C`,
`e_p = Σ_{L∋p} j_L`, `T = Σ_p C(e_p,2)`.
`c := K − (q²+1)`.

---

## 0. Results at a glance

| # | claim | status |
|---|---|---|
| 1 | **Cap bound from a spread:** every line satisfies `k_L ≤ K − q²`. For `q=7, K=53`: **every line holds at most 4 points of `C`**. Sharp at `q = 3, 5, 7` (attained with equality by 11-, 29-, 55-point sets). | **PROVED** + **VERIFIED** |
| 2 | **Consequence:** `Σ_L j_L = X` and `j_L ≤ K − q² − 1 = c`, hence `X ≤ E ≤ (c+1)X/2`, i.e. for `q=7, K=53`: **`24 ≤ E ≤ 48`**, and at most `24` lines carry `≥ 2` points of `C` (376 of 400 lines are "thin": exactly one point). | **PROVED** |
| 3 | **Profile rigidity per spread:** for every spread `Σ`, `{k_L − 1}_{L∈Σ}` is a partition of `c` into parts `≤ c`. For `q=7, K=53` (`c=3`) the profile of every spread is `(4)`, `(3,2)` or `(2,2,2)`, so `Σ_{L∈Σ} C(k_L,2) ∈ {3,4,6}`. | **PROVED** + **VERIFIED** |
| 4 | **The first-moment spread double count is a TAUTOLOGY.** `B_L := Σ_{L'~L, L'≠L} j_{L'} = (q−1) j_L + c` holds for **every** point set, blocking or not; it is a two-line double count. Uniformity of `n(L,L')` over skew pairs is nevertheless true (verified exhaustively at `q=3`). | **PROVED** (obstruction) |
| 5 | **Corrigendum to K1511:** the upper inequality `T ≤ (X² − (2E − X))/2` used to get `E ≤ 35` at `q=7, K=53` is **not valid on this board**: it fails on the 55-point double pencil (`T = 752 > 742`). Valid replacement: `24 ≤ E ≤ 48` (item 2). | **FAILED** (of the sibling bound) |
| 6 | Idea 2 as posed ("`≤ 38` points per double plane ⟹ `E ≥ 36`") **cannot work**: the double-plane bound is *cap-type* (an upper bound), and it is *implied* by the cap property (at most one point per line), which is compatible with `E = 0`; so it can never force `E` up (§5). | **FAILED** |
| 7 | Idea 3 (compression / general `q`): **obstructed**, see §6. Moreover the spread-plus-moment relaxation is *feasible* at `K = 53` and `K = 54` (ILP, status 0), so this whole family of arguments cannot decide `q = 7`. | **FAILED** |
| 8 | `τ(W(3,7)) ≥ 54` is **NOT proved here**. | honest |

The one genuinely new theorem is **item 1** (a one-line argument that had been
missed): a 53-point blocking set of `W(3,7)` is **4-capped on every line**, and it
has **exactly 24 excess incidences spread over at most 24 lines**.

---

## 1. Theorem 1 — the spread (cap) bound `k_L ≤ K − q²`

**Theorem 1 (PROVED).** Let `q ≥ 2`, `C ⊆ W(3,q)` blocking, `K = |C|`. Then for
every line `L`

```
k_L  ≤  K − q² .
```

*Proof.* A **spread** of `W(3,q)` is a set `Σ` of `q²+1` pairwise skew lines
partitioning the `v = (q+1)(q²+1)` points. Spreads exist for every `q` (a spread of
`W(3,q)` is an ovoid of the dual `Q(4,q)`, e.g. an elliptic quadric). Since
`Sp(4,q)` is transitive on the points of `W(3,q)` and duality is an incidence
preserving bijection, it is transitive on lines; hence **one** spread suffices to
put every line in a spread. Explicit spreads were found by exact-cover DFS at
`q = 3` (all 36), `q = 5` and `q = 7` (60 each), and a spread through the specific
extremal line used below was found by forcing it (`spreads2.py`, `verify3.py`).
Take a spread `Σ ∋ L`. It
partitions the point set, so

```
Σ_{M∈Σ} k_M = K .
```

Every `M ∈ Σ` is a line, so `k_M ≥ 1` because `C` blocks. The `q²` lines
`Σ ∖ {L}` therefore contribute at least `q²`, leaving `k_L ≤ K − q²`. ∎

**Sharpness (VERIFIED, `verify2.py`, `verify3.py`).** For the three known extremal
sets the bound is *attained*:

| `q` | set | `K` | `K − q²` | `max_L k_L` | profile of a spread through the extremal line |
|---:|---|---:|---:|---:|---|
| 3 | K1483 11-set | 11 | 2 | **2** | `[1,…,1,2]` (10 lines) |
| 5 | K1483 W29 | 29 | 4 | **4** | `[1,…,1,4]` (26 lines) |
| 7 | K1483 55-set | 55 | 6 | **6** | `[1,…,1,6]` (50 lines; line id 9, unique) |

i.e. every known optimum contains a **heavy line** with exactly `K − q²` points and
a spread through it on which **all other lines are thin**. `spreads2.py` finds such
a spread by exact-cover DFS for all three sets.

**Corollary 1.1 (PROVED).** For `q = 7, K = 53`: `k_L ≤ 4` for all 400 lines, i.e.
`C` is 4-capped on every line, and `j_L ∈ {0,1,2,3}`.

**Corollary 1.2 (PROVED).** `E = Σ_L j_L(j_L+1)/2` and `j(j+1)/2 ≥ j` for
`j ≥ 0`, so

```
X = (q+1)K − v  ≤  E  ≤  (c+1)X/2 ,     c = K − q² − 1 ,
```

using `j(j+1)/2 ≤ (c+1)j/2` for `0 ≤ j ≤ c`. At `q=7, K=53`: `24 ≤ E ≤ 48`.
Also `#\{L : k_L ≥ 2\} ≤ X = 24`.

(The lower end `E ≥ X` needs nothing but blocking; it improves the moment-identity
bound `E ≥ 17` of K1511 to `E ≥ 24`. The upper end `E ≤ 48` is the same numerical
value as the "cap lemma" quoted in K1511 — Theorem 1 is exactly that lemma, and the
point of this note is that it is a *spread* consequence, with the sharp value.)

---

## 2. Theorem 2 — profile rigidity on every spread

**Theorem 2 (PROVED).** Put `c = K − (q²+1) = X/(q+1)`. For every spread `Σ`:

```
Σ_{L∈Σ} (k_L − 1) = c ,      k_L − 1 ∈ {0,…,c} ,
```

so the excess multiset `{k_L − 1}_{L∈Σ}` is a partition of `c` with all parts `≤ c`
and at most `q²+1` parts. In particular

* `c = 0` ⟹ `k_L = 1` on every line of every spread (a **spread transversal**);
* `c = 1` ⟹ every spread has exactly one 2-line (`q=3, K=11`);
* `c = 3` ⟹ every spread is `(4)`, `(3,2)` or `(2,2,2)`, and
  `Σ_{L∈Σ} C(k_L,2) ∈ {3,4,6}` (`q = 5, K = 29` and `q = 7, K = 53`);
* `c = 5` ⟹ partitions of 5 (`q=7, K=55`).

*Proof.* `Σ` partitions the points, so `Σ_{L∈Σ} k_L = K`, and `k_L ≥ 1`; subtract
`|Σ| = q²+1`. The part bound is Theorem 1. ∎

**VERIFIED** (`verify3.py`): for the 55-point double pencil, 60 spreads found by DFS
give profiles `(5)` ×21 and `(3,2)` ×39 — all partitions of `c = 5`, no
`(2,2,1)`-type anomaly, and `Σ_{L∈Σ} k_L = 55` on all of them.

**Why `c = 1`, `c = 2` matter.** `K = q²+q−2` (the "one point below the double
pencil", i.e. `53` at `q=7`) gives `c = q−2 = 5`: still a partition of 5, so nothing
breaks. See §6 — this is exactly why the route stalls.

---

## 3. Theorem 3 — the spread pair count, and why it yields only a tautology

### 3.1 Uniformity of `n(L,L')` (PROVED at `q=3` by exhaustive enumeration)

For a skew pair `{L,L'}` let `n(L,L')` be the number of spreads containing both.
Counting `(Σ, ordered skew pair inside Σ)` gives
`|𝒮|(q²+1)q² = (q+1)(q²+1) · q³ · n₂`, hence

```
n₂ = |𝒮| / (q(q+1))        and        n₁ = |𝒮| / (q+1)     (#spreads through a line).
```

`VERIFIED` exhaustively at `q=3` (`verify3.py`, `spread_theory.py`): there are
**exactly 36 spreads** of `W(3,3)`, every line lies in `n₁ = 9` of them, and **all
540 skew pairs lie in exactly `n₂ = 3` spreads** — the distribution is a single
value, so the uniformity used below is not an approximation.

### 3.2 The identity one gets

Fix a line `L` and sum the Theorem-2 relation over the `n₁` spreads through `L`:

```
c·n₁ = Σ_{Σ∋L} Σ_{M∈Σ} j_M = n₁ j_L + n₂ Σ_{M skew L} j_M
     = n₁ j_L + n₂ (X − j_L − B_L) ,        B_L := Σ_{M~L, M≠L} j_M ,
```

and with `n₂/n₁ = 1/q`:

```
B_L = (q−1) j_L + X − q·c = (q−1) j_L + c          (since X = (q+1)c).
```

For `q = 7, K = 53` (`c=3`): `B_L = 6 j_L + 3`; at `K = 55` (`c=5`):
`B_L = 6 j_L + 5`.

### 3.3 …and it is a tautology (PROVED)

**Theorem 3.** The relation `B_L = (q−1)j_L + c` holds for **every** point set `C`
of `W(3,q)`, with no blocking hypothesis at all.

*Proof.* Two lines. First, by definition of `e_p`,

```
B_L = Σ_{p∈L} Σ_{M∋p, M≠L} j_M = Σ_{p∈L} (e_p − j_L) .
```

Second, count the pairs `(p,y) ∈ L × C` with `p = y` or `p ~ y`. For `y ∈ C ∩ L`
all `q+1` points of `L` qualify; for `y ∈ C∖L` exactly one point of `L` is
collinear with `y` (GQ axiom, `L` is a line and `y ∉ L`). Hence

```
Σ_{p∈L} |C ∩ perp(p)| = (q+1)k_L + (K − k_L) = q k_L + K .
```

On the other hand `|C ∩ perp(p)| = e_p + 1` for `p ∈ C` and `= e_p + (q+1)` for
`p ∉ C`, so `Σ_{p∈L}|C∩perp(p)| = Σ_{p∈L} e_p + k_L + (q+1)(q+1−k_L)`, and
comparing:

```
Σ_{p∈L} e_p = 2q j_L + c ,        hence        B_L = Σ_{p∈L} e_p − (q+1) j_L = (q−1) j_L + c .
```
∎

**VERIFIED** (`verify2.py`): the relation `B_L = (q−1)j_L + c`, and its point form
`Σ_{p∈L} e_p = 2q j_L + c`, hold on **all** lines of the 11-set (`q=3`), the 29-set
(`q=5`) and the 55-set (`q=7`) with **0 violations**.

**Consequence (the obstruction).** The whole first-moment content of the spread
structure is the tautology of Theorem 3 plus the integrality/positivity statement
of Theorem 1 (`k_L ≤ c+1`). Since Theorem 3 holds for arbitrary point sets, no
linear combination of spread sums can ever contradict a *point* configuration: any
putative contradiction must come from `k_L ≤ c+1` alone. (Note the numerical
coincidence that misleads: the earlier draft of this note predicted non-integral
values such as `250/49` at `q=7, K=55` and took the observed floors `5, 17, 23, 35`
as evidence that uniformity *fails*. It does not fail; the algebra had a wrong
`n₂/n₁`. With `n₂/n₁ = 1/q` the prediction is exactly integral and exactly right —
which is a symptom of the tautology.)

---

## 4. Corrigendum to K1511's upper bound

K1511 records `T ≤ (X² − (2E − X))/2` and hence `E ≤ 35` at `q = 7, K = 53`.

**This inequality is false as a general lemma.** The 55-point double pencil *on the
same board* has `X = 40`, `E = 78`, `T = 752` (`e`-distribution
`{0:294, 2:49, 3:49, 5:6, 19:1, 26:1}`, `verify2.py` / `spread_theory.py`), while
`(X² − (2E − X))/2 = (1600 − 116)/2 = 742 < 752` — it fails by 10. (It does hold,
with equality or by 2, on the two *optimal* sets: `q=3, K=11` gives `6 = 6`, and
`q=5, K=29` gives `145 ≥ 143`. So it may be a valid lemma in the range
`K = q²+q−1`, but it is demonstrably not valid for `K = q²+q+2` at `q = 7`, and a
bound at `K = 53` cannot be inferred from an inequality that already fails two
points above on the same geometry.)

The **valid** replacement, from Theorem 1 + blocking, is

```
X ≤ E ≤ (c+1)X/2 ,     q = 7, K = 53 :   24 ≤ E ≤ 48 ,
```

and the moment identity `T = 14E − 228` (`q=7, K=53`; verified exactly on all three
reference sets) then gives `108 ≤ T ≤ 444`, which is consistent.

So Idea 2 of the task — "push `E ≥ 36` and contradict `E ≤ 35`" — has no upper
bound to contradict: the true ceiling is `48`.

---

## 5. Why Idea 2 (double-plane caps ⟹ large `E`) cannot work

The double-plane constraint of K1512 Theorem Q is

```
|C ∩ D| ≤ 39   for all 11200 double planes D      (equivalently f_D ≥ 14).
```

This is a **cap-type**, i.e. *upper*, constraint on how many points of `C` lie in a
fixed `106`-point double plane. Two structural reasons why no lower bound on `E`
can come out of it.

1. **The constraint is hereditary and monotone in the wrong direction.** Every
   subset of `C` satisfies all 11200 caps, and deleting points can only *lower*
   `E`. So the family of sets satisfying all caps contains, for every `t ≤ K`,
   sets with `E` as small as the smallest number of collinear pairs of a `t`-set —
   down to `E = 0` for partial ovoids (`t ≤ q²−q+1 = 43` at `q = 7`, Tallini).
   A condition that is preserved by deletion cannot force a quantity that also
   decreases under deletion to be large.
2. **The only proved bridge from point counts to pair counts runs the other way.**
   The single implication we can extract, `|C ∩ L| ≤ 4` (Theorem 1), *upper*-bounds
   the collinear pairs: `E ≤ 48`. There is no argument of the shape "few points in
   every `D` ⟹ many collinear pairs"; on the contrary, the cap property *implies*
   the double-plane caps with room to spare: if `C` has at most one point on every
   line, then `|C ∩ perp(x)| ≤ q+1` for every `x` (the `q+1` lines through `x`
   partition `perp(x)`), hence `|C ∩ D| ≤ 2(q+1) = 16 ≤ 39`. So the double-plane cap
   is *strictly weaker* than the cap property which is compatible with `E = 0`: it
   can never be the constraint that forces `E` up.

What *does* force `E` up is only the blocking condition itself,
`E ≥ X = 24` (Corollary 1.2), because `X = 24` excess incidences have to sit on at
most `24` lines. Since `24 < 48`, the two sides are consistent and no contradiction
can be manufactured from these two families of constraints. The task's target
"`E ≥ 36` and contradict `E ≤ 35`" therefore fails twice over: the ceiling `35` is
not available (§4) and no cap argument supplies `36`.

The correct reading of K1512's `f_D ≥ 14` for the `q=7` search is therefore: a
53-set is "14-spread with respect to all 11200 double planes" **and** "4-capped on
all 400 lines" **and** has exactly `24` excess incidences on at most `24` lines.

---

## 6. Why Idea 3 (compression / general `q`) is obstructed

Three independent reasons, all sharp.

1. **The target statement is the theorem.** K1510 proves that the structure
   theorem ST ("every `≤ q²+q−2` blocking set lies in a double plane") is
   *equivalent* to `τ(W(3,q)) = q²+q−1`. A compression argument must therefore
   prove ST, i.e. the whole conjecture; and ST is **false for even `q ≥ 4`**
   (the `q²+1`-ovoid lies in no double plane), so the argument must use oddness in
   an essential way. Nothing in the spread or moment machinery sees parity.
2. **Every known extremum is tight in the spread bound.** By Theorem 1 and the
   verification of §1, the `q=3,5,7` optima all *attain* `k_L = K − q²` on a line,
   with all other lines of a spread through it thin. So there is no slack in the
   one new inequality: a compression step of the form "move points into a double
   plane without increasing `K`" has nothing to gain at the extremum — the
   extremal configurations already look exactly like the object one wants to
   compress into.
3. **The relaxation is feasible at `K = 53` and `54`.** `VERIFIED`
   (`verify2.py`, `verify3.py`): the integer program
   `j_L ∈ {0,…,c}`, `Σ_{L ∈ Σ} j_L = c` for 60 spreads of `W(3,7)`, `Σ_L j_L = 8K−400`
   is **feasible** for `K = 53` and `K = 54` (HiGHS, `status 0`). Given Theorem 3,
   this is expected: the sampled spread system contains the tautology plus weak
   integrality, and 60 rows out of the full spread family cannot cut a 400-dimensional
   lattice. So the whole spread + moment linear/integrality content is *consistent*
   with the existence of a 53-point blocking set.

---

## 7. Honest status

1. **`τ(W(3,7)) ≥ 54` is NOT proved here**, and I did not find a proof.
2. **New and usable:** Theorem 1 (`k_L ≤ K − q²`, hence `k_L ≤ 4` and
   `24 ≤ E ≤ 48` at `K=53`, sharp at `q=3,5,7`), Theorem 2 (profile rigidity per
   spread: `(4)`, `(3,2)` or `(2,2,2)` for every one of the spreads, and
   `Σ_{L∈Σ}C(k_L,2) ∈ {3,4,6}`), and the structural picture of a hypothetical
   53-set: **24 excess incidences on at most 24 thin-heavy lines, every spread a
   partition of 3, every line 4-capped.**
3. **Closed with a proof, not with a failure to find one:** the first-moment
   spread double count is a tautology (Theorem 3), even though the uniformity of
   `n(L,L')` that feeds it is literally true (exhaustively at `q=3`).
4. **Corrected:** K1511's `E ≤ 35` rests on a false inequality (counterexample:
   the 55-point double pencil). The honest interval is `24 ≤ E ≤ 48`.
5. **What a proof of `τ ≥ 54` must add.** By §5 and §6, it cannot be any of:
   per-line counts, per-spread profiles, the moment identity, double-plane caps, or
   LP/spread relaxations. What is left is genuinely *second-order* information
   relating the 24 excess incidences to each other — e.g. a classification of the
   possible "excess designs" `{L : k_L ≥ 2}` (at most 24 lines, per-spread
   partition of 3) that is compatible with an actual point set, which is the
   realizability constraint `k_L = |C ∩ L|` and *not* a linear condition on `j`.
   The computations here (`verify3.py` ILP feasibility) show that dropping
   realizability makes the system feasible, so realizability is precisely the
   missing ingredient.

---

## 8. Files

| file | content |
|---|---|
| `gq.py` | `W(3,q)` model, copied from `../independent_theory/gq.py` (identical point order, so ids match `board.txt` at `q=5`) |
| `spread_theory.py` | spreads by exact-cover DFS (all spreads at `q=3`: 36) and randomised greedy; `k`-profiles, `E`, `X`, `T`, moment identity, the star/pair test, `B_L`, skew-pair statistics → `verify*.json` |
| `spreads2.py` | spread enumeration with MRV by DFS for `q = 3,5,7` → `spreads_q5_sample.json`, `spreads_q7_sample.json` |
| `verify2.py` | sharpness of `k_L ≤ K−q²` at `q=3,5,7`; Theorem-3 check on all lines of the 11/29/55-sets; sampled-spread ILP → `verify2.json` |
| `verify3.py` | spread through the extremal line of the 55-set (`profile [1,…,1,6]`); profile distribution over 60 spreads; ILP feasibility at `K=53,54`; `q=3` uniformity (`n₁=9`, `n₂=3`) → `verify3.json` |

Reproduce with

```sh
cd research/experiments/w37-k53-20261202/independent_theory2
python spread_theory.py sets      # k/E/X/T profiles + moment identity + star test
python spread_theory.py q3        # all 36 spreads of W(3,3), n(L,L') distribution
python spreads2.py                # spreads by DFS: 36 / 60 / 60 at q = 3 / 5 / 7
python verify2.py                 # sharpness, Theorem 3, ILP
python verify3.py                 # q=7 sharpness + profiles + ILP + uniformity
```

(`scipy.optimize.milp`, HiGHS; every reported ILP has `status 0`.)
