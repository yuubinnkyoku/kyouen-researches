# τ(W(3,7)): spread equalities, perp rows, and the corrected moment-2 identity

2026-12-02. Directory `research/experiments/w37-k53-20261202/independent_tau_spread/`.

**Verdict up front (details and caveats below).**

1. **τ(W(3,7)) is still in {53, 54, 55}.** k = 54 and k = 53 are both **UNKNOWN** under the
   strengthened models (two variants, 480 s each, all runs reported). Nothing here decides
   the question, so the parent's fallback (`τ = 55` **iff** both 53 and 54 are impossible) is
   *not* established either: 53 is neither exhibited nor excluded.
2. **The "spread equality" family is a linear tautology, not a missing constraint.**
   For a spread `S` (50 pairwise disjoint lines covering all 400 points) and *any* `C`,
   `Σ_{L∈S} |C ∩ L| = Σ_{L∈S} Σ_{p∈L} x_p = Σ_p x_p = K`. So `Σ_{L∈S}(|C∩L| − 1) = K − 50`
   **is the cardinality row itself**. It cannot change the LP relaxation, and CP-SAT
   canonicalises it into a duplicate. Machine-checked: all 40 spreads used here satisfy
   `{"∀S: ⊔_{L∈S} L = P}` (`verify_sym.json`).
   *But* the model variant that carries it — integer line-load variables plus one
   cardinality row per spread — **did refute q = 5, k = 28 in 342 s**, which the plain
   400-boolean model could not do in 480 s. The control (§5) then shows that the credit
   belongs entirely to the **load variables**: `aux` alone refutes it in **37 s** (seed 1:
   **16 s**), so the 40 spread rows make the model **9–21× slower** and buy nothing.
   Answer to the brief's question (1): **the spread equalities do not help.**
3. **The moment-2 identity in the brief is dimensionally wrong and its correct form is an
   identity, not a constraint.** The corrected pair of identities is in §3, verified
   numerically on 9 test sets at q = 5, 7 (including the 55-set). Their only non-tautological
   content is that they are **violated by the cover-LP optimum x ≡ 1/(q+1)**, whereas the
   spread equality and the perp row are both *tight* there. So moment-2 is the one family
   worth pursuing, and §7 says exactly in what form.
4. **The only genuinely spread-derived constraint is the cap** `|C ∩ L| ≤ K − q²`, which
   needs a spread through `L`. Soundness of "every line lies in a spread" is machine-checked
   here via line-transitivity of `Sp(4,7)` (400/400) plus one exhibited spread.

---

## 1. Geometry and board (independent rebuild, verified)

`geom_spread.py` rebuilds `W(3,q)` from `B(x,y) = x₀y₁ − x₁y₀ + x₂y₃ − x₃y₂` over `F_q`:
points = canonical non-zero vectors, lines = totally isotropic 2-spaces.

| q | points | lines | pts/line | lines/pt | collinearity graph | expected |
|---|---|---|---|---|---|---|
| 3 | 40 | 40 | 4 | 4 | srg(40,12,2,4) | ✔ |
| 5 | 156 | 156 | 6 | 6 | srg(156,30,4,6) | ✔ |
| 7 | 400 | 400 | 8 | 8 | srg(400,56,6,8) | ✔ |

Cross-check against `research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt`:

```
{"ref_header": ["400","400"], "identical_in_order": true,
 "identical_as_set": true, "same_num_points": true}
```

The rebuilt 400 lines are the *same 400 sorted 8-tuples in the same order* as the reference
board, so every point index below means the same point as in that file.

## 2. Soundness of the symmetry break (machine-checked, not assumed)

Generators: all transvections `t_{u,a}(x) = x + a·B(x,u)·u`, `u` isotropic, `a ∈ F_q^*`
(2400 generators at q = 7, 624 at q = 5). Orbit BFS (`verify_sym.py`):

| q | points | orbit of point 0 | ordered collinear pairs | orbit of one ordered pair |
|---|---|---|---|---|
| 5 | 156 | 156 (transitive) | 4680 | 4680 (transitive) |
| 7 | 400 | 400 (transitive) | 22400 | 22400 (transitive) |
| 7 | lines 400 | — | line orbit = 400/400 (transitive) | |

Hence `x_{p0} = x_{p1} = 1` for one fixed collinear pair is a sound break, **provided** a
blocking `K`-set is never a cap. At q = 7 that is guaranteed by `K ≥ 51 > 49 ≥` max cap, and
the cap bound is itself confirmed here: k = 50 is **INFEASIBLE at the root** (0.01 s), and a
blocking 50-set would have excess 0, i.e. be a 50-cap. `p0 = 0`, `p1 = 8` (board line 0).

The break is not vacuous: `witness55_sym.py` transports the known 55-set by the single
transvection `t_{(1,0,0,0),6}` to a 55-point blocking set that **contains both `p0` and `p1`**
(`witness55_sym.json`, all 400 lines covered, excess 40, `T = 78`). So the broken k = 55 model
has an explicit certificate.

## 3. The moment identities, corrected

Notation: `k_L = |C ∩ L|`, `K = |C|`, `T = Σ_L C(k_L,2)` (= number of collinear pairs inside
`C`), `P(u)` = the `q(q+1)` points collinear with `u`, `a_u = |C ∩ P(u)|`,
`e_u := (q+1)x_u + a_u − (q+1)`.

`moments.py` verifies, exactly and on every test set (`moments.json`, 0 failures on 9 cases at
q = 5 and q = 7 including the 55-set, one line, two lines, random 20/40/55/80-sets):

```
(I1)  Σ_u a_u                    = q(q+1)·K
(I2)  Σ_{u∈C} a_u                = 2T
(I3)  Σ_u e_u                    = (q+1)·(Σ_L (k_L − 1)) = (q+1)((q+1)K − v)
(I4)  Σ_u e_u²                   = 4q·T + (q+1)²(v − K) + (q+1)K(K−1) − (q+1)q(2q+1)K
```

At q = 7 these read `Σ_u e_u = 8·excess = 64(K−50)` and
`Σ_u e_u² = 28T + 8(K−50)(K−64)`; on the 55-set, `64·5 = 320` ✔ and
`28·78 − 320 = 1824` ✔ (direct count agrees).

Two consequences that matter for the search design:

* **These are identities for arbitrary `C`.** Given the line loads, they carry no information
  at all; adding them as constraints on top of `k_L = Σ_{p∈L} x_p` is a no-op. The brief's
  `Σ_u e_u = 8X` with `X = K − 50` is out by a factor of 8 (`Σ_u e_u = 8·Σ_L(k_L−1) = 64X`),
  and `Σ_u e_u² = 2T + 8X` does not hold in any of the 9 test cases; the correct coefficient
  of `T` is `4q = 28`, not 2.
* **They are the only family here that is not tight at `x ≡ 1/(q+1)`.** There `a_u = q` and
  `e_u = 0` identically, so (I4) *fails*: it demands `28T − 320` (e.g. 576 at `T = 32`), not 0.
  Contrast: the spread rows and the perp rows below are both satisfied *with equality* at
  `x ≡ 1/(q+1)`, which is exactly why they cannot move the `v/(q+1) = 50` LP bound.

Everything above is `K`-independent; at `K = 54`, (I4) plus `e_u ≥ 0` gives `T ≥ 12`
(and the profile bound `T ≥ 21` is stronger), so the moment route prunes profiles only
through `T`, which the sibling profile decomposition already fixes.

## 4. Model

`run.py`, CP-SAT (OR-Tools 9.15.6755), all variants share

```
x_p ∈ {0,1}                                p = 400 points
cover       Σ_{p∈L} x_p ≥ 1                (400 rows)
cardinality Σ_p x_p = K                    (1 row)
cap         Σ_{p∈L} x_p ≤ K − q²            (400 rows; K−49 at q=7, K−25 at q=5)
symmetry    x_p0 = x_p1 = 1                (sound by §2)
```

and differ only in what is added:

| variant | added |
|---|---|
| `plain` | — (the 400-boolean model) |
| `aux` | `lo[L]` integer, `lo[L] = Σ_{p∈L} x_p`, `1 ≤ lo[L] ≤ K−q²` (400 aux vars) |
| `spread` | `aux` + `Σ_{L∈S} lo[L] = K` for each of the 40 spreads |
| `perp` | `Σ_{v∈P(u)} x_v + q·x_u ≥ q` for all 400 points `u` |
| `spread_perp` | `spread` + `perp` |

The `perp` row is sound: for `u ∉ C` the `q` lines through `u` each need a point of `C`, and
they are pairwise disjoint off `u`, so `a_u = |C ∩ P(u)| ≥ q`; for `u ∈ C` the row is slack.

## 5. Results

All runs: 2 search workers, 480 s (`wave.ps1`) or 420 s (`control.ps1`) limit, seed 0.
`conf` = conflicts, `branch` = branches. Every FEASIBLE/OPTIMAL result was re-verified against
the board inside `run.py` (`verify_witness`: size, distinctness, all 400 lines covered,
load histogram, `T`).

### The assigned question: q = 7, k = 54 and k = 53 (2 workers, 480 s)

| K | variant | status | wall | conflicts | branches | conflicts/s |
|---|---|---|---|---|---|---|
| 54 | `plain` | **UNKNOWN** | 480.0 s | 2 084 681 | 6 080 527 | 4 343 |
| 54 | `aux` | **UNKNOWN** | 420.0 s | 8 479 | 75 926 | 20 |
| 54 | `spread` | **UNKNOWN** | 480.0 s | 4 551 | 74 433 | 9.5 |
| 54 | `spread_perp` | **UNKNOWN** | 480.1 s | 4 776 | 74 677 | 9.9 |
| 53 | `plain` | **UNKNOWN** | 420.1 s | 2 398 454 | 7 364 175 | 5 709 |
| 53 | `aux` | **UNKNOWN** | 420.1 s | 7 199 | 114 511 | 17 |
| 53 | `spread` | **UNKNOWN** | 480.0 s | 4 735 | 141 899 | 9.9 |
| 53 | `spread_perp` | **UNKNOWN** | 480.0 s | 4 709 | 141 876 | 9.8 |

No verdict anywhere: **τ(W(3,7)) remains in {53, 54, 55}.** The two formulations fail in
opposite ways — `plain` explores ~4–6 k cheap nodes/s and never finishes; `aux`/`spread`
explores ~10–20 nodes/s (each node ~50–100× more expensive) and never finishes either. There
is no budget in which this comparison changes sign for q = 7 within the time box.

### The key transferable test: q = 5, k = 28 (τ(W(3,5)) = 29, so k = 28 must be UNSAT)

| variant | status | wall | conflicts | branches |
|---|---|---|---|---|
| `plain` | **UNKNOWN** | 480.1 s | 2 947 184 | 6 654 597 |
| `perp` | **UNKNOWN** | 420.1 s | 3 429 673 | 7 824 323 |
| `spread` | **INFEASIBLE** | 342.5 s | 30 955 | 1 318 262 |
| `spread_perp` | **INFEASIBLE** | 374.9 s | 30 955 | 1 318 262 |
| **`aux`** (control, no spread rows) | **INFEASIBLE** | **37.3 s** | 3 787 | 40 163 |
| **`aux`, seed 1** (control) | **INFEASIBLE** | **16.4 s** | 2 386 | 19 710 |

This is the decisive measurement, and it **reverses the hypothesis**: the refutation is
delivered by the **auxiliary line-load variables alone**. `aux` without a single spread row
is **9–21× faster** than `spread` (37 s and 16 s vs 342 s) and needs **8× fewer conflicts**
(3 787 vs 30 955). With only 26 lines per spread and cap `K − 25 = 3` at q = 5, the plain
model is weak; posting `lo[L] = Σ_{p∈L} x_p` with the integer domain `[1, K−q²]` turns the
same feasible set into a formulation CP-SAT resolves in seconds. Adding the 40 spread rows on
top of it makes it *slower*, exactly as §2 predicts (they are duplicate cardinality rows).

### Calibration

| q | K | variant | status | wall | note |
|---|---|---|---|---|---|
| 7 | 50 | plain | **INFEASIBLE** | 0.01 s | no 50-cap; root presolve |
| 7 | 55 | certificate | **FEASIBLE** | — | `witness55_sym.json`, verified, `T = 78` |
| 7 | 55 | plain | UNKNOWN | 60 s | CP-SAT cannot find it unaided (341 k conflicts) |
| 5 | 29 | plain | **OPTIMAL** | 6.95 s | τ(W(3,5)) = 29 reproduced, `T = 26` |
| 5 | 28 | plain | UNKNOWN | 480 s | ✘ plain model does not reproduce the UNSAT |
| 5 | 28 | **aux** | **INFEASIBLE** | **37.3 s** | ✔ refuted by the load reformulation |
| 5 | 28 | spread | **INFEASIBLE** | 342.5 s | ✔ but 9× slower than `aux` |

## 6. Did the spread equalities help? (the answer the brief asked for)

**No. They are provably redundant, measurably harmful, and the one win in this experiment
belongs to a different modification — the auxiliary load variables.**

1. *Provably redundant.* §2: `Σ_{L∈S} lo[L] = Σ_p x_p = K` is the cardinality row. Identical
   feasible set, identical LP projection.
2. *Measurably harmful.* On q = 5, k = 28 the aux-only model refutes in **37.3 s / 3 787
   conflicts** (seed 1: **16.4 s / 2 386 conflicts**); adding the 40 spread rows makes it
   **342.5 s / 30 955 conflicts**, and `spread_perp` is 374.9 s. The spread rows cost **9–21×
   wall time and 8× conflicts** and buy nothing. On q = 7 the same ordering shows up as a
   ~450× per-node cost with no verdict.
3. *The perp rows do nothing either.* At q = 5, k = 28 `perp` alone is UNKNOWN (3.43 M
   conflicts in 420 s), i.e. no better than `plain`; and it is exactly tight at
   `x ≡ 1/(q+1)` (`Σ_{v∈P(u)} x_v + q x_u = q²+q)/(q+1) + q/(q+1) = q`), so it cannot move the
   `v/(q+1) = 50` LP bound. This reproduces the sibling's LP diagnostic from the other side.
4. *What actually helped (the useful by-product).* The **integer load reformulation**
   `lo[L] = Σ_{p∈L} x_p ∈ [1, K−q²]` is what refutes q = 5, k = 28. It is cheap, sound, has
   no auxiliary combinatorics, and it is *not* what the brief proposed. It does **not**
   transfer to q = 7 within the time box (§ above), but it is the first formulation in this
   project that has closed a case at q = 5 that the plain model could not, so it is the
   natural thing to carry forward — in particular as `lo`-based propagation combined with the
   moment-2 cut of §7.
5. *Calibration honesty.* τ(W(3,5)) = 29 is reproduced (OPTIMAL at 29 in 6.95 s, witness
   verified, `T = 26`), and the k = 28 UNSAT is now reproduced too — but only by the aux /
   spread variants, not by `plain`. The sibling's report that "q = 5, k = 28 is UNKNOWN after
   600 s" is therefore a statement about *its* formulation, not about the instance; the
   instance is easy once the loads are reified. That is worth recording: the q = 7 timeouts
   say even less about existence than the sibling already argued.


## 7. What to do next (recommendation)

The measurement says the promising family is **(I4), not the spread equalities**. The form
that is *not* an identity in the linear relaxation, and that must be tried, is

```
Σ_{ {u,v} collinear } x_u·x_v  =  T          (11200 products at q = 7)
```

with `T` fixed by the profile (`T = 32 + t_3 + 3t_4 + 6t_5` at K = 54; equivalently
`T = Σ_L C(k_L,2)`). This is (I2)/(I4) rewritten over pairs; it excludes `x ≡ 1/(q+1)`
(violated: 0 vs `T`), which neither the spread rows nor the perp rows do. Two cheap
strengthenings that follow from the same derivation and *are* linear:

* `Σ_{v∈P(u)} x_v ≥ q(1 − x_u)` is already in (§4); its LP slack is zero, so **do not**
  expect it to move the bound (consistent with the sibling's LP diagnostic).
* `T ≥ 12` at K = 54 from (I4) and `e_u ≥ 0`; the profile bound `T ≥ 21` dominates it.

If a pair-product encoding is too heavy for CP-SAT, the same cut can be posted as
`Σ_u e_u² = 4qT + (q+1)²(v−K) + (q+1)K(K−1) − (q+1)q(2q+1)K` with 400 products, or relaxed to
`Σ_u e_u² ≤ ...` / `≥ ...` with `e_u ∈ [0, K]` bounded by (I3).

## 8. Files

| file | role |
|---|---|
| `geom_spread.py` | rebuilds W(3,q), finds spreads by exact cover, `geom`/`spread` subcommands |
| `run.py` | CP-SAT model, all variants, `--hint`, witness self-verification |
| `verify_sym.py` | transvection orbits, symmetry-break soundness, spread validity, 55-set check |
| `witness55_sym.py` | transports the 55-set onto the symmetry-break pair (certificate) |
| `moments.py` | exact moment identities, 9 test cases |
| `wave.ps1`, `control.ps1` | parallel launchers (Start-Process, one JSON per run) |
| `geom_q{3,5,7}.json` | geometry (points, lines) |
| `spreads_q{5,7}.json` | 40 spreads each (q=7: 50 lines/spread, q=5: 26) |
| `verify_sym.json`, `moments.json`, `witness55_sym.json` | machine-checked outputs |
| `res_*.json`, `log_*.txt` | one result / log per run |
