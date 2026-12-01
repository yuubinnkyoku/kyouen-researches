# Double pencils in W(3,q): the blocked double plane, and why q²+q−1 points are forced

Scope: `W(3,q) = GQ(q,q)` (points = 1-dim subspaces of `F_q^4`, lines = totally isotropic
2-spaces, `B(x,y)=x0y1−x1y0+x2y3−x3y2`), q = 3, 5, 7 built from coordinates in `gq.py`.
Everything below was produced by code in this directory only; `board.py` was read but not
imported or modified (only its *point ordering convention* is reproduced, so ids match
`board.txt`).

## Headline

* The decoded "double pencil" of the 29-witness is exactly the **minimum vertex cover of a
  bipartite graph** that happens to be `q` disjoint copies of `K_{q,q}`.
* **Theorem (proved).** If `x,y` are collinear and `S ⊆ perp(x) ∪ perp(y)` meets every line,
  then `|S| ≥ q²+q−1`. Equality sets are classified: they are `(L\{x,y})` plus one whole
  side of each `K_{q,q}` component, with `1 ≤ |T| ≤ q−1`.
* Hence `tau(W(3,q)) ≤ q²+q−1` for every q, and the construction is **optimal at q = 3**
  (`tau(W(3,3)) = 11`, re-proved here by an exact MIP).
* The stated recipe `(q−1) + q(q−1)/2 + q(q+1)/2` is *one* member of the family
  (`|T| = (q−1)/2`); the **total** `q²+q−1` is forced, the **per-line split is not**
  (any `|T| ∈ [1, q−1]` works, and `W29` is the `|T| = 2` member).

---

## 1. The decoded structure of W29 — verified

`board.txt` (156 points / 156 lines) is reproduced line-for-line by the independent
rebuild (`task1_verify.py`, assertion `board.txt == independent rebuild`).

| claim | verdict |
|---|---|
| `x = 77`, `y = 146` are collinear, `B(x,y)=0` | ✔ |
| line `xy` = line **122** = `[24,39,77,95,108,146]` | ✔ |
| `x, y ∉ W29` | ✔ |
| `|W29 ∩ line 122| = 4` = `q−1` | ✔ |
| each of the other 5 lines through `x` carries exactly **2** | ✔ |
| each of the other 5 lines through `y` carries exactly **3** | ✔ |
| `4 + 5·2 + 5·3 = 29` | ✔ |
| `W29 ⊆ perp(x) ∪ perp(y)` | ✔ (in fact `W29` misses nothing else) |
| `perp(x) ∩ perp(y) = line xy` (as point sets) | ✔ |
| histogram `{1:145, 2:5, 3:5, 4:1}`, blocks all 156 lines | ✔ |

### The 4 / 10 / 15 split, grouped by line (`task1_verify.json`, `pencil_x`, `pencil_y`)

`xy` (line 122), 4 points:

```
[24, 39, 95, 108]   coords (0,1,3,3) (1,0,1,3) (1,2,2,4) (1,3,0,2)
```

lines through `x = 77` other than `xy`, 2 points each (10 points):

```
line  32  [69, 73]     (1,1,2,3) (1,1,3,2)
line  36  [7, 103]     (0,1,0,1) (1,2,4,2)
line  59  [47, 112]    (1,0,3,1) (1,3,1,1)
line 103  [20, 125]    (0,1,2,4) (1,3,3,4)
line 141  [35, 99]     (1,0,0,4) (1,2,3,3)
```

lines through `y = 146` other than `xy`, 3 points each (15 points):

```
line  11  [1, 131, 141]     (0,0,1,0) (1,4,0,0) (1,4,2,0)
line  49  [49, 72, 123]     (1,0,3,3) (1,1,3,1) (1,3,3,2)
line  75  [14, 57, 90]      (0,1,1,3) (1,1,0,1) (1,2,1,4)
line  96  [19, 67, 113]     (0,1,2,3) (1,1,2,1) (1,3,1,2)
line 148  [44, 62, 85]      (1,0,2,3) (1,1,1,1) (1,2,0,4)
```

### The refined structure (new)

Put `P_x = perp(x)`, `P_y = perp(y)` (projective planes), `L = xy`, `U = P_x\L`,
`W = P_y\L`. Then `|U| = |W| = q²` and the **bipartite collinearity graph**
(`a ~ b ⟺ B(a,b)=0`) is **`q` disjoint copies of `K_{q,q}`**, the parts being

```
U_t = (projective line of P_x through y, ≠ L) \ {y}      (q points, q such lines)
W_t = (projective line of P_y through x)          \ {x}  (q points, matched to U_t)
```

and `W29` takes **one whole side of every component** — components 1 and 3 take `U_t`,
components 0, 2, 4 take `W_t`:

```
L\{x,y}          = [24, 39, 95, 108]
U_1 = [7,47,73,99,125]    W_0 = [19,44,90,123,131]
U_3 = [20,35,69,103,112]  W_2 = [1,57,62,67,72]
                          W_4 = [14,49,85,113,141]
```

`4 + 2·5 + 3·5 = 29`, and `reconstruction == W29` exactly (`task1_verify.py`).

### Coordinate form of the two families (model `x = <e0>`, `y = <e2>`, verified for q=2,3,5,7)

```
U_t = { x0 = t·x3 , x1 = 0, x3 ≠ 0 }      (q points of the plane P_x on the line through y)
W_t = { x2 = t·x1 , x3 = 0, x1 ≠ 0 }      (q points of the plane P_y on the line through x)
a ∈ U_t  ⟺  N(a) = W_t          (same t);  the q components are indexed by t ∈ F_q.
```

---

## 2. General construction

**Rule.** Pick collinear `x,y`; let `L = xy` and let `(U_t, W_t)`, `t ∈ F_q`, be the
components above. For any `T ⊆ F_q` with `1 ≤ |T| ≤ q−1` put

```
S(T) = (L \ {x,y})  ∪  ⋃_{t∈T} U_t  ∪  ⋃_{t∉T} W_t .
```

Then `|S(T)| = (q−1) + q|T| + q(q−|T|) = q²+q−1` and `S(T)` **blocks every line**
(`task2_general.py`: all admissible `T` enumerated — 2, 6, 30, 126 of them for q = 2,3,5,7 —
all block, all have size exactly `q²+q−1`).

The task's recipe is the case `|T| = (q−1)/2`: then every x-line carries `|T| = (q−1)/2`
and every y-line `q−|T| = (q+1)/2`, giving `(q−1) + q(q−1)/2 + q(q+1)/2`.

### Explicit sets (ids as in `gq.py`, i.e. sorted canonical reps; coordinates appended)

**q = 3, |S| = 11 = tau(W(3,3))** — `x = <e0> = 13`, `y = <e2> = 1`, `T = {0}`:

```
ids   [0, 2, 3, 7, 10, 16, 19, 25, 28, 34, 37]
coords 0001 0011 0012 0110 0120 1010 1020 1110 1120 1210 1220
histogram {1:36, 2:4}   (130 lines)
```

**q = 5, |S| = 29** — `x = 31`, `y = 1`, `T = {0,1}` (independent of W29's pencil):

```
ids   [0, 2, 3, 4, 5, 16, 21, 26, 32, 36, 37, 41, 42, 46, 47, 51, 52, 66, 71, 76,
       86, 96, 101, 111, 116, 126, 136, 141, 146]
coords 0001 0011 0012 0013 0014 0120 0130 0140 1001 1010 1011 1020 1021 1030 1031
       1040 1041 1120 1130 1140 1210 1230 1240 1310 1320 1340 1410 1420 1430
histogram {1:145, 2:5, 3:5, 4:1}   (156 lines)
```

**W29 recovered**: at `x=77, y=146` the recipe gives `W29` **exactly** for `T = {1,3}`
(component indices) — `task2_general.py`, key `q5_w29_reproduced_from_recipe = [[1,3]]`.

**q = 7, |S| = 55 = q²+q−1** — `x = <e0> = 57`, `y = <e2> = 1`, `T = {0,1,4}` in the `t`
labeling (code order `[0,1,2]`):

```
ids   [0, 2, 3, 4, 5, 6, 7, 22, 29, 43, 50, 58, 59, 64, 65, 66, 71, 72, 73, 78, 79,
       80, 85, 86, 87, 92, 93, 94, 99, 100, 101, 120, 127, 141, 148, 176, 183, 190,
       197, 211, 218, 232, 246, 260, 274, 288, 295, 309, 316, 323, 330, 358, 365, 379, 386]
coords 0001 0011 0012 0013 0014 0015 0016 0120 0130 0150 0160 1001 1002 1010 1011
       1012 1020 1021 1022 1030 1031 1032 1040 1041 1042 1050 1051 1052 1060 1061
       1062 1120 1130 1150 1160 1230 1240 1250 1260 1310 1320 1340 1360 1410 1430
       1450 1460 1510 1520 1530 1540 1610 1620 1640 1650
histogram {1:385, 3:7, 4:7, 6:1}   (400 lines)
```

So: **`tau(W(3,7)) ≤ 55`, `tau(W(3,5)) ≤ 29` (W29), `tau(W(3,2)) ≤ 5`, and
`tau(W(3,3)) = 11` exactly.** For even q the construction is not useful
(`tau(W(3,4)) = 17 < 19 = q²+q−1`, ovoid).

---

## 3. Counting / structure: why `q²+q−1` is forced

### Theorem

Let `q ≥ 2`, let `x ≠ y` be collinear points of `W(3,q)`, `P_x = x^⊥`, `P_y = y^⊥`
(planes), `L = xy = P_x ∩ P_y`. If `S ⊆ P_x ∪ P_y` meets every line of `W(3,q)`, then

```
|S| ≥ (q−1) + q² = q² + q − 1 .
```

The bound is attained (Section 2), so it is sharp for every q.

**Proof.** Four elementary incidence facts, each verified literally by code for
q = 2,3,5,7 (`task5_geometry_checks.py`).

1. *The `q−1` points of `L\{x,y}` are forced.* For `z ∈ L\{x,y}` and any line `M ∋ z`,
   `M ≠ L`: `M = M^⊥`, so `M ⊆ P_x` would give `x ∈ M^⊥ = M`, hence `M = L` — contradiction.
   So `M ∩ P_x = {z}` and likewise `M ∩ P_y = {z}`, i.e. `M ∩ (P_x ∪ P_y) = {z}`; as
   `S ⊆ P_x ∪ P_y`, blocking `M` forces `z ∈ S`. (The `q` such lines through each of the
   `q−1` points are all distinct lines, so this is `q−1` distinct points.)

2. *Edge condition.* For `a ∈ U := P_x\L`, `b ∈ W := P_y\L` with `B(a,b) = 0`, the line
   `ab` meets `P_x` only in `a` (else `b ∈ P_x ∩ P_y = L`) and `P_y` only in `b`. Hence
   `ab ∩ (P_x ∪ P_y) = {a,b}` and blocking `ab` gives `a ∈ S` or `b ∈ S`.

3. *The bipartite graph is `q`-regular.* For `a ∈ U`, `a^⊥ ∩ P_y` is a projective line of
   `P_y`, distinct from `L` (else `y ∈ a^⊥`, i.e. `a ∈ P_y`, i.e. `a ∈ L`), so it meets
   `L` in exactly one point and `N(a) = (a^⊥ ∩ P_y)\L` has exactly `q` points. Same on the
   other side. There are `|U| = |W| = q²` vertices per side.

4. So `A ∪ B` (`A = S ∩ U`, `B = S ∩ W`, disjoint) is a **vertex cover** of a `q`-regular
   bipartite graph on `q² + q²` vertices. A regular bipartite graph has a perfect matching
   (Hall), and a vertex cover must contain an endpoint of each of its `q²` edges, so
   `|A| + |B| ≥ q²`. With (1): `|S| ≥ (q−1) + q²`. ∎

### Equality classification (the "half" structure, proved)

The components are `K_{q,q}`: if `a' ∈ U` lies on the same line of `P_x` through `y` as
`a`, say `a' = a + λy`, then for every `b ∈ P_y` we have `B(a',b) = B(a,b) + λB(y,b) =
B(a,b)`, so `N(a') = N(a)`. Hence the component of `a` is `U_t × W_t` complete bipartite,
`q` such components, paired bijectively. A minimum vertex cover of `K_{q,q}` (`q ≥ 2`) is
one whole side — a cover meeting both sides with `i, j ≥ 1` vertices leaves the
`(q−i)(q−j) > 0` pairs of `U\A × W\B` uncovered — so `|S| = q²+q−1` forces

```
S = (L\{x,y}) ∪ ⋃_{t∈T} U_t ∪ ⋃_{t∉T} W_t ,        T ⊆ F_q ,
```

and also forces `x, y ∉ S` (otherwise `|S ∩ L| ≥ q` and `|A|+|B| ≤ q²−1 < q²`).

The pencil lines add the last condition: for a line `A` through `x`, `A ≠ L`,
`A ∩ P_y = {x}` and `A` meets each `U_t` in exactly one point and each `W_t` in none, so
`|S ∩ A| = |T|`; dually `|S ∩ B| = q − |T|` for lines through `y`. Both must be `≥ 1`, so

```
1 ≤ |T| ≤ q−1 ,     |S ∩ A| = |T| on the x-pencil,  q−|T| on the y-pencil.
```

Consequences (answering the task's question directly):

* The **total** `q²+q−1` is forced; the split is **not**: any `|T| ∈ [1,q−1]` occurs
  (`2^q − 2` minimum sets per pencil). `T = ∅` (all `W_t`) leaves exactly the `q` lines
  through `x` uncovered and `T = F_q` exactly the `q` lines through `y` — verified for
  q = 2,3,5,7. So the recipe's `(q−1)/2, (q+1)/2` is the *balanced* member, and it exists
  only for odd `q`; `W29` is the `|T| = 2` member (`q=5`), i.e. `2` on each x-line and `3`
  on each y-line.
* The "parity" is thus not an obstruction: any `|T|` works. What is forced is
  `|T| + (q−|T|) = q`, i.e. the *sum* over the two pencils, and the counting is
  `(q−1) + q·|T| + q·(q−|T|)`.

### Computational confirmations (`task3_counting.py`, `task4_extras.py`)

* `U`↔`W` graph = `q` copies of `K_{q,q}`, degrees `[q]` for q = 3,5,7; perfect matching of
  size `q²` found explicitly (9, 25, 49) — so `min vertex cover = q²`.
* q = 3 exhaustive: **no** vertex cover of `P_x\L ∪ P_y\L` of size ≤ 8, exactly `2³ = 8` of
  size 9. Exhaustive over all `C(20,8) = 125 970` candidate 10-sets inside `P_x ∪ P_y`
  (the 2 forced points plus 8): **0 blocking sets**. A blocking set of size < 10 would
  extend to a blocking 10-set, so this covers every size ≤ 10. The theorem is therefore
  checked by brute force at q = 3, not only by the matching argument.
* `tau(W(3,3)) = 11`: exact MIP (HiGHS) — `k=10` infeasible, `k=11` feasible with witness
  `[4,11,13,18,23,25,27,29,30,31,38]`; and that witness **is itself a double pencil**
  (`task4_extras.json`, four descriptions).
* q = 2,3,5,7: all `2^q − 2` admissible `T` block; `|S| = q²+q−1` in every case.

---

## 4. Status

**PROVED (mathematics, above).**

1. `S ⊆ perp(x) ∪ perp(y)` blocking ⟹ `|S| ≥ q²+q−1` for collinear `x,y`.
2. Equality classification: `S = (L\{x,y}) ∪ ⋃_{t∈T} U_t ∪ ⋃_{t∉T} W_t`, `1 ≤ |T| ≤ q−1`;
   hence `|S ∩ x-line| = |T|`, `|S ∩ y-line| = q−|T|`, with `U_t, W_t` the plane-lines
   through `y` resp. `x` (coordinate form: `x0 = t x3`, `x2 = t x1`).
3. `tau(W(3,q)) ≤ q²+q−1` for every prime power `q`; for `q = 3` this is `tau = 11`
   (`q²+q−1 = 11`, and no 10-set blocks — MIP).
4. Corollary for the parent's problem: a blocking set of `W(3,5)` that is contained in a
   double plane `perp(x) ∪ perp(y)` (equivalently: in the union of two planes meeting in a
   GQ line) has **at least 29** points. A hypothetical 28-set therefore cannot have that
   shape; it must be genuinely "spread out". In particular `W29` is a *minimum* member of
   its family (29 = 25 + 4 is tight), not a slack configuration.

**VERIFIED BY COMPUTATION (finite checks, no proof).**

* `board.txt` == independent rebuild (156/156, srg(156,30,4,6)); W29 structure 4/2/3 and
  the `K_{5,5}` decomposition with `T = {1,3}` reproducing `W29` exactly.
* The explicit 11-, 29-, 55-point sets of Section 2 all block (their histograms given).
* All four proof steps, literally, for q = 2,3,5,7; matchings of size `q²`; the q = 3
  exhaustive 10-set scan; `tau(W(3,3)) = 11` by MIP.

**CONJECTURED / STILL OPEN.**

* `tau(W(3,5)) = 29` is **not** proved here. What is missing: a structure theorem saying
  every blocking set of `W(3,5)` with `≤ 28` points is contained in some `perp(x) ∪ perp(y)`
  — together with Theorem 1 that would immediately give `tau = 29` (the parent already
  excludes 27, so `tau ∈ {28,29}`). Nothing in this note excludes a 28-set outside the
  double-pencil family.
* `tau(W(3,7)) = 55` is not claimed: only `tau(W(3,7)) ≤ 55`. The lower bound for
  `W(3,7)` is not addressed at all.
* Whether double pencils are optimal for `q ≥ 5` (i.e. `tau(W(3,q)) = q²+q−1`) is
  conjectural; it holds at `q = 3` (11 = 11) and fails for even `q` (ovoids, `q²+1`).

---

## 5. Files

| file | content |
|---|---|
| `gq.py` | coordinate model of `W(3,q)`, lines, perp-planes, projective lines, blocking test |
| `task1_verify.py` / `task1_verify.json` | Task 1: W29 structure + the 4/10/15 grouped sets + component decomposition |
| `task2_general.py` / `task2_general.json` | Task 2: construction, all admissible `T`, explicit sets/coords, W29 recovery, matchings |
| `task3_counting.py` / `task3_counting.json` | Task 3: `K_{q,q}` components, matchings, exhaustive q=3 cover and 10-set scans, `tau(W(3,3))=11` MIP |
| `task4_extras.py` / `task4_extras.json` | q = 2,5,7 admissibility table; q=3 optimum is a double pencil |
| `task5_geometry_checks.py` / `task5_geometry_checks.json` | literal verification of proof steps 1–4 for q = 2,3,5,7 |
