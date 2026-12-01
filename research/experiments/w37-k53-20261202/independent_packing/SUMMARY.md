# W(3,7) line-free / packing formulation — LP, cuts, ILP

Experiment: `research/experiments/w37-k53-20261202/independent_packing/`
Date: 2026-12-02.  Goal: decide / sharpen `tau(W(3,7))` using the packing (line-free)
formulation instead of the covering formulation.

Notation: `P` = points, `L` = lines, `C` ⊆ `P` blocking (meets every line),
`D = P \ C` line-free (`|D ∩ L| ≤ 7`).  `tau = min |C| = 400 − max |D|`.
Everything below is for the symplectic GQ **W(3,7) = GQ(7,7)**:

| quantity | value | how verified |
|---|---|---|
| points | 400 | `board.py` builds all points of PG(3,7) |
| lines | 400 | all totally isotropic lines of the symplectic form |
| points per line | 8 | `board_verify.json` |
| lines per point | 8 | `board_verify.json` |
| incidences | 3200 | 400·8 |
| λ (common line of a collinear pair) | 1 | no pair on two lines |
| μ (common perp of a non-collinear pair) | 8 | `board_verify.json` |
| perp of a point | 57 points | 1 + 8·7 |
| GQ axiom (p ∉ L ⇒ unique perp point on L) | holds | 0 violations over all 400·~392 pairs |

**Board identity.**  My board is *bit-identical* to the sibling board
`w37-small-blocking-20261202/w37.json` after aligning the point labels
(`verify_sibling.json`: `boards_identical: true`, 400/400 lines coincide).
The sibling's `witness_k55_ilp_twopencil.json` re-verified on my board:
size 55, blocks every line, complement of size 345 is line-free
(`max_line_free = 345`, total deficit `Σ_L (8 − |D∩L|) = 440 = 8·55`).
So `tau ≤ 55` and `max |D| ≥ 345` are reproduced independently.  *(verified fact)*

---

## 1. LP relaxation in the packing form — **optimum 350 exactly**

```
(pack)  max Σ_p x_p   s.t.  Σ_{p∈L} x_p ≤ 7  (all 400 lines),  0 ≤ x_p ≤ 1
(cover) min Σ_p z_p   s.t.  Σ_{p∈L} z_p ≥ 1  (all 400 lines),  0 ≤ z_p ≤ 1
```

**Result: `LP_pack = 350`, `LP_cover = 50`, both exact with rational certificates.**

* packing primal certificate: `x_p = 7/8` for all p (each line sums to 8·7/8 = 7) ⇒ value **350**.
* packing dual certificate: `y_L = 1/8` for all 400 lines.  Dual feasibility is an
  *integer* identity here: every point lies on exactly 8 lines, `8 · 1/8 = 1`, so the
  point slacks are all 0.  Dual value `7 · 400 · 1/8 = 350`.  ⇒ `LP_pack ≤ 350`.
* covering primal `z_p = 1/8` ⇒ 50; covering **dual is integral**: an actual *spread*
  (50 pairwise disjoint lines partitioning the 400 points, found by exact cover,
  `lp_certificates.json`: `partition: true`, 400 points covered once) gives
  `y_L ∈ {0,1}`, point sums exactly 1, value 50.  ⇒ `LP_cover = 50`.
* HiGHS numbers agree: 349.9999999999999 vs dual 350.00000000002 (gap 2·10⁻¹¹);
  cover 49.99999999999999.  Certificates: `lp_results.json`, `lp_certificates.json`.

**Consequence (rigorous):** `max|D| ≤ 350` and `tau ≥ 50`.

**Honest label: this is the *same* bound the covering formulation gives.**
Since `x = 1 − z` is a bijection between the two feasible regions, the two LPs are
exact complements: `LP_pack = 400 − LP_cover = 350` for *every* q, not only q = 7.
So the hope that the packing form is stronger (as reported for W(3,9)) **fails at
W(3,7)**: the LP gap is ≥ 5 on the `|D|` side and ≥ 3 on the `tau` side.

---

## 2. Strengthening cuts — none of the suggested families moves 350

All checks are at the uniform optimum `x* = 7/8`, where every line is *tight*
(line sum = 7, deficit = 1).  Results in `lp_results.json → cuts`.

| cut family (as proposed in the task) | status at `x*` | can it lower 350? |
|---|---|---|
| (a) spread cut `Σ_{L∈S}(8 − Σ_{p∈L} x_p) ≥ 50` | deficits are exactly 1 each ⇒ equality | **No** — it is the sum of the 50 line rows |
| (b) counting identity `Σ_L(8 − Σ_{p∈L}x_p) = 3200 − 8|D|` | holds with 400 at `x*`; `|D|=347` needs 424 | **No** — identity valid for all `x`, not an inequality |
| (c) clique / odd-cycle cuts on the conflict structure | 0 violation over all tested meeting-line pairs and partial spreads | **No** — every such cut is implied by the line rows |
| (c′) quadratic tangent-line cut `S2 ≤ 16|C| − 800` (S2 = ordered collinear pairs) | S2 = 0 at `x*` | **No** — slack |

Notes.
* Spreads **do exist** in W(3,7) (verified: 50 disjoint lines, exact partition), so
  family (a) is a real family — but because each line is tight at `x*`, the spread cut
  is a nonnegative combination of line rows and is satisfied with equality.
* The only cut I could derive that is *not* implied by the line rows is the tangent-line
  inequality `S2 ≤ 16|C| − 800` (from `t ≥ 800 − 8|C|`, t = number of tangent lines).
  It is slack at `x*` (S2 = 0), so it also cannot cut.
* Empirically: adding 80 of these rows (60 meeting-line-pair rows + 20 partial-spread
  rows) leaves the optimum at **350.0**.
* Why: `x*` is a *fractional ovoid*; the 3-unit gap is pure integrality — a blocking set
  of size 50 would be an ovoid, and (classical result, **not** re-proved here) W(3,q) with
  q odd has no ovoid, so `tau ≥ 51` at least.  This is not expressible by a polynomial-size
  family of linear cuts on the point variables.  **Label: empirical + structural argument
  (the "no ovoid for q odd" step is literature, not verified in this directory), not a
  theorem about all cut families.**

---

## 3. Exact ILP (HiGHS via `scipy.optimize.milp`, 600 s each, in subprocesses)

Model `cover`: 400 binary `z_p`, 400 rows `Σ_{p∈L} z_p ≥ 1`, minimise `Σ z_p`
(`ilp.py`).  All runs hit the time limit; **no optimality proof was obtained**.

| run | status | incumbent | dual bound | gap | nodes |
|---|---|---|---|---|---|
| `cover` | time limit | 63 (verified blocking) | 50.0 | 20.6 % | 7276 |
| `cover`, symmetry break `z_{p0}=1` | time limit | **56** (verified blocking) | 51.0 | 8.9 % | 5300 |
| `dec |C| ≤ 54` | time limit, `primal_status = None` | — | — | — | — |
| `dec |C| ≤ 53` | time limit, `primal_status = None` | — | — | — | — |

* The symmetry break is valid (`Sp(4,7)` is transitive on points), so the run with
  `z_{p0}=1` proves rigorously `tau ≥ 51` — weaker than the already known `tau ≥ 53`.
* The two decision runs are **inconclusive**: neither a witness (`|C| ≤ 54`) nor an
  infeasibility proof.  **No claim of `tau ≥ 54` or `tau ≥ 55` is made.**
* The 56-set found here is a valid but non-optimal blocking set
  (`max|D| = 344`), i.e. the ILP did not even reach the known 55.

---

## 4. Local search for a smaller blocking set (task 5) — **negative / inconclusive**

`tabu.py`: fixed `|C| = k`, 1-swap moves, tabu on both endpoints, exact O(1) move values
(`gain(x) − loss(y) + [xy collinear with its line currently covered once]`).

* **Positive control failed**: for `k = 55` (a 55-set provably exists) the tabu run with
  90 s / 1 restart did not find one (best 95 uncovered lines).  The implementation is too
  slow (the "line covered exactly once" correction loop is O(#singleton lines · 8) Python
  work per move), so **no conclusion at all can be drawn from the `k = 54`, `k = 53` runs**
  — they are reported as inconclusive, not as evidence that 54-sets are rare.
* Much better behaved: a seeded search around the verified 55-set (`seeded_ls.py`).
  *Structural datum:* the known 55-set is perfectly *1-uniform* — **every one of its 55
  points has exactly 7 private lines** (lines whose only C-point it is).  Histogram: `{7: 55}`.
  So deleting any single point leaves exactly 7 uncovered lines; a 54-set "one point away"
  would need a point with 0 private lines, and none exists.
* Seeded 1-swap hill-climb from "55-set minus a point" (`k = 54`, 85 s, 11 restarts from
  different dropped points): best = **13 uncovered lines**, i.e. no 54-set in that
  neighbourhood.  `seeded_ls.json`.  *Inconclusive for the global question.*

---

## 5. Bottom line

* `LP_pack = 350` **exactly** (rational certificates on both sides), `LP_cover = 50`
  exactly with an integral (spread) dual.  The packing form is *not* stronger than the
  covering form at W(3,7): they are exact complements.
* All the suggested cut families are satisfied with equality / slack at the uniform
  optimum; adding them leaves 350.  The gap is integrality, not cutting planes.
* ILP: no proof either way within 600 s; best rigorous bound from these runs `tau ≥ 51`,
  best witness `|C| = 56` (`max|D| = 344`).  The known values `tau ≤ 55`,
  `max|D| ≥ 345` were reproduced independently on a verified board.
* Local search: implementation too weak to be informative; a seeded search shows the known
  55-set is 1-uniform (7 private lines per point) and no 54-set lies within 11 one-point
  neighbourhoods of it.
* **No improvement of the known interval `53 ≤ tau ≤ 55` was obtained.**
  In particular nothing here proves `tau ≥ 54` or `tau ≥ 55`; honest status of tau(W(3,7))
  is unchanged.

**What would be needed to settle it** (best guesses from this experiment):
1. a branch-and-bound that carries the tangent-line inequality `S2 ≤ 16|C| − 800`
   (S2 = ordered collinear pairs) as a *quadratic* constraint — the linear relaxation
   cannot see it, but it is the only structural cut that is not implied by the line rows;
2. or an exhaustive search over "near-ovoids": `|C| = 54` forces `32 ≤ S2 ≤ 64`, i.e. at
   most 32 collinear pairs among `C(54,2) = 1431` pairs, so C is a cap with a handful of
   defects — a dedicated cap enumerator (not a generic MILP) is the right tool.

*(Status labels: "verified" = exact computation re-checked from artifacts in this
directory; "LP/ILP value" = exact rational certificate or HiGHS optimum; "empirical" =
finite search with no proof; "inconclusive" = time limit reached.)*

## Files

| file | content |
|---|---|
| `board.py`, `board_w37.json`, `board_verify.json` | board build + verification |
| `verify_sibling.py`, `verify_sibling.json` | board identity vs sibling, 55-set re-verification |
| `lp_pack.py`, `lp_results.json` | both LPs, cut checks, cut-augmented LP |
| `spread_cert.py`, `lp_certificates.json` | exact dual certificates (incl. the spread) |
| `ilp.py`, `ilp_*.json` | ILP runs with status/bounds |
| `tabu.py`, `tabu_*.json` | local search for smaller blocking sets |
