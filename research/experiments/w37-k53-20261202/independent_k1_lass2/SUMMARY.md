# independent_k1_lass2 — beyond level 1 for K(1)(W(3,7))

Goal: improve the upper bound on `K(1)(W(3,7)) = 1 + alpha(H)`, where `H` is the
chart graph of `W(3,7)`: vertices = `F_7^3` = points of `PG(3,7)` with `x2 != 0`,
`i ~ j  <=>  j - i in S = {(0,u1,u2) : (u1,u2) != 0}` (Cayley graph of the
Heisenberg group `H_3(F_7)`, `n = 343`, `d = 48`).

**Bottom line: the level-1 SDP value is 49, not 43. There is a 7-wide SDP gap, and
the level-2 relaxation is the only SDP route left; it is out of reach in this budget
because level 2 needs degree-4 moments. No upper-bound improvement at q = 7 was
obtained here.** (The combinatorial bound 42 and hence `K(1) <= 43` stand.)

---

## 1. PROVED — `theta(H) = q^2` exactly (9, 25, 49 for q = 3,5,7)

This contradicts "43 <= theta(H)" in the task statement. Both halves are explicit:

* **Upper (dual certificate).** `lambda_min(A) = -(q+1)` (-4, -6, -8), `d = q^2-1`,
  so with `c = q^2/(q+1)` (= 49/8 at q=7)

      q^2 I - J + c A  >= 0,   i.e.  lambda_max(J - cA) = q^2.

  Verified numerically: min eig `= -9.6e-14` (fp zero) and `lambda_max(J-cA) =
  9.000000000 / 25.000000000 / 49.000000000`. This is exactly the sibling's
  certificate `49 I - J + (49/8) A >= 0` — it bounds theta by **49**, not by 43.

* **Lower (primal feasible point, closed form).** With `D2 = {(t,u) : t != 0, u != 0}`

      X = (1/q^3) * ( I + A_{D2} / (q-1) ),        (X = (1/343)(I + A_D2/6) at q = 7)

  is translation invariant and `X_ij = 0` on every edge (only the `D2` class carries
  a coefficient, and `S`, `D1`, `D2` are disjoint). `tr X = 1`, `X 1 = (1/q) 1`,
  hence `tr(JX) = 1'X1 = q^3/q = q^2`; and `lambda_max(X) = 1/q`, `X >= 0`, because
  on the Fourier blocks `rho_m(A_{D2})` has minimum eigenvalue `-(q-1)`.
  Verified: `tr(JX) = 9, 25, 49` exactly, min eig `~1e-16`, `lambda_max = 1/q`,
  `edge_leak = 0`, `|X1 - 1/q| = 6e-17` (`step4_primal.py`, `step4_primal.json`).
  This is the *same* `X` as the sibling's `H_primal` (`full_max_eig = 0.142857`).
  Therefore `theta(H) >= q^2`, and with the dual certificate `theta(H) = q^2`.

**Why the earlier "43" is wrong.** `343/43 = 2401/301 = 7.977` is only a valid
*lower* bound for `theta(complement)`; the truth is `theta(complement) = q = 7`
(a fibre `{(u1,u2,1,t) : t}` is a **clique of size 7** in the complement, so
`theta(complement) >= 7`; the sibling's step3 gives a matching primal value 7).
The product inequality then gives `theta(H) >= 343/7 = 49`, consistent with
`theta(H) = 49`. So the level-1 SDP value is `q^2`, the *same* as the
Hoffman/clique-cover LP value: **the level-1 SDP loses nothing but gains nothing**.

Consequence: the SDP gap is real and large —
`theta = 49` vs `alpha <= 42` (proved elsewhere) vs `alpha >= 32`.
For q=3,5 the analogous gaps are `theta = 9` vs `alpha = 6` and `25` vs `17`.

Artifacts: `step3_certificate.py` / `step3_certificate.json`.

## 2. PROVED — exact reduction `alpha(H) = 1 + alpha(H[NBar(P)])`

`H` is vertex-transitive (all `q^3` left translations are automorphisms; verified:
`P_g A = A P_g` for every `g`, `translations_failing = 0`). Hence for **every**
vertex `P`: if `C` is a maximum independent set and `Q in C`, translating `Q` to `P`
gives a maximum independent set containing `P`; therefore `C \ {P}` is an
independent set inside `NBar(P)` (the `q^3 - 1 - (q^2-1) = q^2(q-1) = 294`
non-neighbours), so

    alpha(H) = 1 + alpha( H[NBar(P)] )        and      alpha(H) <= 1 + theta(H[NBar(P)]).

This is an exact size reduction 343 -> 294 for any downstream exact search
(the sibling DP/SAT runs could restrict to `H[NBar(P)]`, `|V| = 294`).

## 3. NUMERICAL — but the reduction gives no bound improvement at q = 7

`theta` of the 294-vertex graph computed by subgradient minimisation of
`lambda_max` over the theta pattern (`M = J - A + free on edges`; every feasible
`M` certifies `alpha <= lambda_max(M)`, so the numbers are valid upper bounds
regardless of convergence). Calibration on `H` itself reproduces the exact
`q^2` to 0.1-0.2 %:

| q | n | theta(H) solver (theory q^2) | theta(H[NBar]) | 1 + theta(NBar) | true alpha |
|---|---|------|------|------|------|
| 3 | 27 | 9.045 (9) | 6.81 | **7.81 -> alpha <= 7** | 6 |
| 5 | 125 | 25.037 (25) | 24.15 | 25.15 -> alpha <= 25 | 17 |
| 7 | 343 | 49.093 (49) | 48.22 | 49.22 -> alpha <= 49 | 32..42 |

So the "peel one vertex" step improves q=3 (9 -> 7, one above the truth) but gives
nothing for q=5 and q=7: empirically `theta(H[NBar(P)]) ~ theta(H) - 1`, i.e. the
theta function is essentially additive along this peeling and the whole gap is
carried by deeper structure. `step2b_subgrad.py`, `step2b_subgrad.json`.

## 4. FAILED / why level 2 was not reached

* **Douglas-Rachford / POCS feasibility search for theta** (`step2_pocs.py`):
  converges to *a* feasible matrix but not to the min-`lambda_max` one; returned
  `339.1 / 290.7` (valid but useless). Fixed by direct subgradient descent on
  `lambda_max` (`step2b_subgrad.py`). Kept as the documented failure.
* **Lasserre level 2 as "a small SDP on the association scheme" does not exist.**
  The order-2 moment matrix is indexed by monomials of degree `<= 2`:
  `1 + 343 + C(343,2) = 58997` rows (matches the ~58900 in the brief). Its entries
  are `y_{S u T}` with `|S u T| <= 4`, so the *variables* are moments of subsets of
  size `<= 4`. Under translation invariance one variable is needed per translation
  class of such subsets, and since `q = 7` has no element of order 2 or 4, the
  stabiliser of a 4-subset is trivial: `C(343,4)/343 ~ 1.66e6` variables.
  The symmetry *does* collapse the PSD blocks (largest block `172 * dim rho = 1204`
  for the six 7-dimensional irreps, `172x172` for the 48 nontrivial characters,
  `173x173` for the trivial one), so the matrices are small but there is no small
  SDP: the variable count is the obstruction. That is why level 2 was not solved
  here, and the brief's premise ("collapses the SDP to a small matrix") is
  correct for the blocks but not for the number of moment variables.
* Clique/line LP (route 2) cannot help: the 392 isotropic-line cliques of size 7
  give the fractional cover `x = 1/7`, value `343/7 = 49`, exactly Hoffman's bound,
  and the clique inequality `7 y_1 <= 1` is *slack* at the theta solution
  (`y_1 = 1/7` exactly). No rounding of that LP can beat 49.

## 5. Recommendation for the K(1) programme

1. Do **not** record `43 <= theta(H)`; the correct statement is
   `theta(H) = 49 = q^2` (for q = 3,5,7 alike), so level-1 SDP and Hoffman/LP all
   give **49**, and the proved `alpha <= 42` is 7 better than every level-1
   certificate. Linear SDP is not capped at 43 — it is capped at 49.
2. `K(1) <= 43` therefore rests entirely on the combinatorial `alpha <= 42`;
   any SDP improvement must come from level 2+, which needs degree-4 moments
   (~1.66e6 invariant variables). A cheaper target with the same strength is the
   **local** level-2 relaxation on `H[NBar(P)]` (294 vertices) or on a single
   fibre-chart, not the global one.
3. The exact identity `alpha(H) = 1 + alpha(H[NBar(P)])` is free progress for any
   exact (DP/SAT/ILP) attack: 343 -> 294 vertices with no loss.

## Files

| file | role |
|---|---|
| `graph_lib.py` | copied from `independent_k1_lasserre` (verified Cayley/geometry model) |
| `step2_pocs.py`, `step2_pocs.json` | FAILED solver attempt (documented above) |
| `step2b_subgrad.py`, `step2b_subgrad.json` | working theta solver + the table in §3 (NUMERICAL) |
| `step3_certificate.py`, `step3_certificate.json` | exact dual certificate `q^2 I - J + cA >= 0` + vertex transitivity (§1 upper, §2) (PROVED) |
| `step4_primal.py`, `step4_primal.json` | exact primal certificate `X = (1/q^3)(I + A_D2/(q-1))` (§1 lower) (PROVED) |
