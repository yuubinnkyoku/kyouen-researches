# w37-level1-moment-20261204 — degree-2 SDP closure and the polar-line trap

Two machine-checked results for BLP Q9.1 (3-ovoids of `W(3,7)`), published as **K1582**.

## 1. `scripts/level1_closure.py` — Theorem LM

The degree-2 (Shor / Lasserre-1) moment relaxation of the m-ovoid problem is
**feasible for every (q, m)**, with a closed-form feasible point

```
M = [[1, δ·1ᵀ], [δ·1, (δ−β)I + (α−β)A + βJ]]
δ = m/(q+1),  α = m(m−1)/(q(q+1)),  β = m(mq−m+1)/(q²(q+1))
```

and spectrum `{0 (mult 1), 0 (mult dim E_{q−1}), 2m(q+1−m)/(q(q+1)) (mult dim E_{−(q+1)}), 1+vδ² (mult 1)}`.
The kernel contains the whole `λ = q−1` eigenspace; at `(7,3)` its dimension is `225 = 1 + 224`
and the `E_{−8}` value is `15/28`.

Checks performed: 8 symbolic identities with sympy (`α, β, δ` closed forms; the two eigenvalue
identities; the two level-2 line identities; the residual of the false polar equality), and
assembling the real `401×401` matrix for `q = 3, 5, 7` with `numpy.linalg.eigvalsh`, comparing
observed multiplicities with the prediction (7 pairs, all match; kernel dims 25/25/91/91/225/225/225).

## 2. `scripts/polar_trap.py` — the trap

`POL` = "`|S ∩ L| = m` for every **polar** (non-isotropic) line". Its *mean* is automatically `m`,
so it looks harmless, but `(q+1)α = mδ` (from `p ∈ L^⊥∖L`) together with `qα = (m−1)δ` (from
`p ∈ L`) forces `m = q+1`. Verified three ways:

| (q,m) | polar histogram `n_j` | mean | POL |
|---|---|---:|---|
| (7,2) | `{0:388, 1:548, 2:578, 3:548, 4:388}` | 2 | false |
| (5,3) | `{0:19, 1:66, 2:150, 3:180, 4:150, 5:66, 6:19}` | 3 | false |

and the `POL`-augmented integer system is infeasible at both `(5,3)` and `(7,2)` (HiGHS), although
both carry genuine m-ovoids. Only the inequality `|S ∩ L| ≤ 2m` (K1579) survives.

## Reproduce

```sh
cd scripts
python level1_closure.py      # writes ../output/level1_closure.json
python polar_trap.py          # writes ../output/polar_trap.json   (~1 min, HiGHS)
```

Both scripts end with `ALL CHECKS PASS`. The `(7,2)` witness is replayed from
`research/experiments/w37-k53-20261202/independent_audit101/audit_movoid_q7_m2_verified.json`;
the `(5,3)` witness is solved fresh with `scipy.optimize.milp`. Geometry comes from
`research/experiments/w37-polar-line-histogram-20261203/scripts/w37geom.py` (single copy, imported
by path).

Requirements: `numpy`, `scipy`, `sympy` (present in the repo's Python 3 environment).
