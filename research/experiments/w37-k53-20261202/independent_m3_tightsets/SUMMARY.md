# Tight-set filters for the 3-ovoid problem of W(3,7) — independent check

Experiment: `research/experiments/w37-k53-20261202/independent_m3_tightsets/`
Code: `tight.py` (main, 8 s), `perp_system_test.py` (linear-algebra side test).
Data: `tight_results.json` (explicit tight sets, forced intersection table, LP check),
`perp_system_test.json`.

Board: canonical `tau-q7-and-w35-census-20261202/w37_board.txt`
(points = sorted `canon(F7^4)`, 400 points, 400 lines, `|P^perp| = 57`, degree 56, SRG(400,56,6,8)).
Everything below is **computed and printed by the code**, not assumed.

---

## 1. The tightness definition, derived and checked (this is the load-bearing part)

The prompt was unsure of the `perp` relation. The normalisation that reproduces
BLP 2009 Thm 4.3 is

> **T is `i`-tight  ⟺  |T| = i(q+1) and |T ∩ P^perp| = i + q·[P ∈ T] for every point P**
> (equivalently `(A + (q+1))·v_T = 2q·v_T + i·1`, A = collinearity matrix, q = 7).

Why: from this definition and `|O ∩ L| = m` for all lines one derives
`v_O·(A+8)v_T = v_T·(A+8)v_O`, i.e. `8m|T| = 2q|O∩T| + i|O|`, which gives **|O ∩ T| = m·i** exactly —
BLP Thm 4.3. The same normalisation makes lines `1`-tight (`|L ∩ P^perp| = 8 = 1+7` for `P ∈ L`,
`= 1` for `P ∉ L`), which is the standard fact `1`-tight = line.

**Verified on the board (exhaustive over all 400 points for each T):**

| check | result |
|---|---|
| all 400 lines are `1`-tight | ✓ (400/400) |
| every partial spread of `i` disjoint lines is `i`-tight | ✓ for i = 1,2,3,5,10,15,20,30,35,45,50 |
| a 32-point set obtained by moving **one** point of a 4-line spread | **not** tight, 20/20 (definition is sharp, not vacuous) |

⚠️ Caveat worth keeping: unions of lines are *not* the only lines inside a tight set. The
240-point 30-tight set contains **44** full lines (30 spread lines + 14 transversals that take
one point from each of 8 classes); the 280-point 35-tight set contains **69** full lines.

## 2. What I could and could not verify about A7 / A6

* **Arithmetic consistency verified**: 120 = 15·8, 280 = 35·8, 40 = 5·8, 240 = 30·8, and
  120+280 = 400 = 40+120+120+120. So the claimed `i` values are exactly `|T|/(q+1)`.
* **NOT verified**: the actual A7/A6 permutation groups. I did not construct them in the time
  budget. Note the subfield-type subgroup that *is* easy to build, `PSL(2,7) = GL(3,2)` of order
  168 (via `Sym^3` of the natural 2-dim module, which is symplectic in char 7), is **too small**
  to have a 120-point orbit (120 ∤ 168), so A7 here really must be the order-2520 group and needs
  a genuine construction. **Label: unverified claim, taken from BLP §7.1 via K1522.**
* **This gap does not affect §3**, which holds for *every* `i`-tight set, hence for the A7/A6
  ones automatically.

## 3. Main result: the tight-set filters are implied by the perp (linear) system

For **any** real `x` with `(A+8)x = 24·1` — the LP/perp relaxation, whose 0/1 solutions are the
"3-ovoids at plane level" — summing the rows `P ∈ T` gives

```
i·|x| + 6·Σ_{P∈T} x_P + 8·Σ_{P∈T} x_P = 24·|T|   ⇒   14·Σ_{P∈T} x_P = 192i − 150i  ⇒  Σ_{P∈T} x_P = 3i
```

(using `|x| = 150`, which the full system forces: `56|x| + 8|x| = 24·400`). So:

> **`|O ∩ T| = 3i` for every `i`-tight set `T` is a consequence of the perp system,
> not an extra condition on it.**

Numerically (`tight_results.json → lp_implication`): a least-squares real solution has
`|x| = 150.000000`, `rank(A+8) = 225`, `nullity = 175` (exactly the `−8` eigenspace, dim 175),
and `|x ∩ T| − 3i = 0` to `4·10⁻¹³` for **all six** tight sets; shifting by 20 random kernel
vectors changes nothing (`max deviation 4.3e-13`) — because the identity only uses row sums of
`T`, and every row of the system is satisfied. The known m-ovoids satisfy `(A+8)v = 8m·1`
**exactly** (m = 2, 6, 4, 4).

Consequence for the parent's goal: **these filters cannot prune anything the linear/perp
formulation keeps** — and that formulation is already recorded as blind (K1516). This is a
proof, not an experiment, and the experiment agrees.

## 4. Forced intersection table (verified, not assumed)

`|O ∩ T|` measured on existing m-ovoids (all match `m·i` exactly):

| tight set T | i | forced for m=3 | m=2 ovoid | m=6 (compl.) | m=4 ovoid | m=4 (compl.) |
|---|---|---|---|---|---|---|
| line | 1 | **3** | 2 | 6 | 4 | 4 |
| 40 pts = 5 lines | 5 | **15** | 10 | 30 | 20 | 20 |
| 120 pts = 15 lines | 15 | **45** | 30 | 90 | 60 | 60 |
| 240 pts = 30 lines (partial spread) | 30 | **90** | 60 | 180 | 120 | 120 |
| 280 pts = 35 lines | 35 | **105** | 70 | 210 | 140 | 140 |
| 400 pts = full spread | 50 | **150** | 100 | 300 | 200 | 200 |

Sources: `independent_m3/m2_32.json` (measured m = 2), `independent_m3/m4_41.json` (measured
m = 4) and their complements. Every entry equals `m·i`; the m = 3 column is the filter the
prompt proposed.

## 5. Why the filters give *zero* pruning — measured

All tight sets above are unions of lines of one spread. In the natural search formulation
(50 spread classes, choose a 3-subset of each class, minimise `Σ_L ||O∩L| − 3|`), a candidate
automatically satisfies `|O∩T| = 3i` **regardless of the 350 non-spread lines**, because
`|O∩T| − 3i = Σ_{L ∈ T}(|O∩L| − 3)`. Measured on a near-solution with line-defect **84**:

```
T = 15 lines :  |O∩T| = 45 = 3i   gap 0   partial objective 0   (rest of objective 84)
T = 30 lines :  |O∩T| = 90 = 3i   gap 0   partial objective 0
T = 35 lines :  |O∩T| = 105 = 3i  gap 0   partial objective 0
```

i.e. the near-solution is already *perfect* on every filter while being far from a 3-ovoid.
**The filter has no discriminating power on candidates; it is a sub-sum of the objective that
the search already minimises.** Branching on `|O∩T| = 3i` is likewise a tautology once the
spread lines are fixed at 3 each. Honest label: **the proposed strong filters do not prune.**

The only residual loophole: an `i`-tight set that is **not** a partial spread. Nothing in this
experiment produced one, and if one exists it is still implied by the perp system (§3), so it
still cannot prune the linear formulation.

## 6. Search results (honest)

* Spread/triple SA, 5 s, 3 restarts (this box): best line-defect **36**, **no witness**.
  This is a sanity run only — far below the effort already spent in sibling experiments
  (`independent_m3`, `independent_k1_*`, `independent_sat*`); it proves nothing new.
* The perp-system feasibility test (`perp_system_test.py`) is the only place a *new* negative
  could come from. HiGHS MILP on `(A+8)x = 24·1`, `x ∈ {0,1}`: **time limit at 30 s and 60 s,
  no primal solution found, no infeasibility proof** (`perp_system_test.json`). So it is
  **undecided** whether the perp system has spurious 0/1 solutions; if it did, that would also
  be a warning against LP/perp-based formulations in general. Not settled here.
* **No 3-ovoid of W(3,7) was found. Q9.1 remains open.** Nothing here is evidence for
  non-existence; §3 is evidence that this family of filters is the wrong lever.

## 7. Files

| file | content |
|---|---|
| `tight.py` | board, tightness test, spread, forced-intersection table, LP identity, near-solution analysis, SA search |
| `tight_results.json` | **explicit tight sets as point lists** (`tight_sets.*.points`, spread line indices), forced intersection table, LP data |
| `perp_system_test.py` / `perp_system_test.json` | MILP feasibility of the perp system (0/1) |
