# 3-ovoid of W(3,7): the four-point layer collapses to one free integer

Question: do the four-point statistics of `W[S]` (Pasch configurations, induced
4-cycles, quadrangles) exclude a 3-ovoid of `W(3,7)`? Answer: **no — every
four-point statistic is an affine function of the single integer `N5 = 6a + b`,
and `N5` is free inside a wide window.**

## Setup

All lines below are **non-isotropic** lines of `PG(3,7)`; there are
`q^2(q^2+1) = 2450` of them and each point lies on `q^2 = 49`. For a
hypothetical 3-ovoid `S` put `n_M = |S ∩ M|` and

| symbol | meaning |
| --- | --- |
| `a` | `#{M : n_M = 0} = #{M : n_M = 6}` |
| `b` | `#{M : n_M = 1} = #{M : n_M = 5}` |
| `c` | `#{M : n_M = 2} = #{M : n_M = 4}` |
| `d` | `#{M : n_M = 3}` |

The equalities across `n` and `2m − n` are the polar-pair identity
`n_M + n_{M^⊥} = 2m` (K1579), *not* an assumption.

## What is forced

`2a + 2b + 2c + d = 2450` (each non-isotropic line counted once) together with
`d = 16a + 6b − 2800` gives `c = 2625 − 9a − 4b`, so the profile is a
**two-parameter** family `(a, b)`. Every four-point statistic then collapses to
one integer:

```
N5              = 6a + b                 # = #5-subsets of S on a line
K4              = 2625 + N5              # #4-subsets of S on a line
#induced C4     = 3150 + 3·N5
Q               = 6300 + 6·N5            # Σ_{non-adjacent pairs} C(μ(p,q),2)
```

So the *whole* four-point layer is a single number. `derive.py` derives the
identities symbolically with `q` and `m` kept general and cross-checks the
`(q,m) = (5,3)` case against the real `W(3,5)` 3-ovoid witness.

## Why this closes the layer

`window.py` counts the integer profiles satisfying all of the above:
**55,089** feasible `(a, b)`, i.e. `N5` runs over `[467, 1747]` — 1281
statistically distinct values, all arithmetically consistent. A congruence scan
finds `N5` divisible by 6 only from moduli 2, 3, 6; there is no modulus at which
the window thins out. So no four-point counting argument can exclude a 3-ovoid:
the layer is blind, and blind for a *structural* reason (it is one free
parameter), not because the window happened to stay open.

## Calibration

`calibrate.py` recomputes every predicate on real objects — the stored
`W(3,7)` 2-ovoid and the `W(3,5)` 3-ovoid — and asserts the identity
`Σ_π C(|S∩π|,3) = C(|S|,3) + 7·Σ_{M non-iso} C(n_M,3)` on them before it is
applied to the hypothetical profile. `census4.py` classifies induced
4-vertex subgraphs by degree sequence, which is a complete invariant here
because `e ≥ 5` is impossible for `m ≥ 2`.

## Files

- `geom.py` — `W(3,q)` point/line model
- `calibrate.py` — witness-driven checks → `output/calibration.json`
- `census4.py` — induced 4-vertex census, 9 types
- `derive.py` — symbolic derivation of every four-point identity
  → `output/derive.json`
- `window.py` — exact integer window + congruence scan → `output/window.json`
- `local_ag2.py` — per-point model over `AG(2,q)` and its MILP feasibility test
  → `output/local.json`

Status: `output/local.json` shows the per-point MILP is **feasible** at both
`q=5` (where a witness exists) and `q=7`, so that model is also blind.
