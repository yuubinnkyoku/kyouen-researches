# w37-polar-line-histogram-20261203 — polar lines as a new invariant class, and the polar-pair theorem

Session 2026-12-03.

## Why this experiment

The 3-ovoid problem (BLP Q9.1: does `W(3,7)` have a point set meeting every isotropic line in
exactly 3 points?) is closed off along every *linear* route in this repository:

* LP/spectral/SNF/`F_p`/2-graph/equitable partition are all blind (`K1520`, `K1521`, `K1524`,
  `independent_m3_integrality/PROOF9.md`);
* the symmetry route is closed (every prime-order element class is empty, `K1530`);
* the SOS/Real-Nullstellensatz route is equivalent to the boolean refutation itself (`K1530`).

`K1520` §6 names the surviving axis explicitly: data that the point graph does not see —
symplectic polarity / quadratic form, or nonlinear 0/1 invariants.

**The new object here is the histogram of intersections with the polar (non-isotropic) lines.**
The collinearity graph sees the 400 isotropic lines only (they are its maximal cliques); the
`2450` non-isotropic lines of `W(3,7)` are invisible to it. For an `m`-ovoid define

```
        n_j := #{ polar lines L : |S ∩ L| = j } ,     j = 0 .. q+1 .
```

`PROOF9` touched this only through the 4-cycle count `c₄ = 12n₂ + 9n₃`; the full profile was never
tabulated and the symmetry of the profile was only empirical.

## Result

**Theorem PP (proved here, machine-verified on 4 stored witnesses).** For any `m`-ovoid `S` of
`W(3,q)` and any polar line `L`:

```
        |S ∩ L| + |S ∩ L^⊥| = 2m .
```

Proof: `research/experiments/w37-polar-line-histogram-20261203/PROOF.md` (a two-line double count
over the `q+1` fibres of the orthogonal decomposition `V = U ⊕ U^⊥`; the `m`-ovoid hypothesis
enters only through the local plane identity `|S ∩ x^⊥| = (q+1)m − q[x ∈ S]`).

Consequences: `n_j = n_{2m−j}` (in particular **no polar line carries more than `2m` points** — at
`(q,m) = (7,3)` this excludes `j = 7, 8`); the mixed part of `S` in each polar plane is exactly
balanced; at `m = 1` the theorem reproduces the *cap* property that is the first step of Thas's
no-ovoid proof (the calibration test that `K1520` §6 demands of a polarity argument).

## The theorem as valid inequalities (solver experiment)

`scripts/decide_m3_with_polar_cuts.py` feeds Theorem PP to HiGHS (through `scipy.optimize.milp`)
as valid inequalities for the integer model of a 3-ovoid: `x ∈ {0,1}^400`,
`Σ_{p∈L} x_p = 3` on all 400 isotropic lines, plus `Σ_{p∈L} x_p ≤ 6` on all 2450 polar lines
(Theorem PP with `m=3`), plus the redundant cardinality `Σ_p x_p = 150`.

| model | rows | polar cuts | 240 s result |
|---|---|---|---|
| `cuts+card` | 2851 | 2450 | time limit, **no primal solution** (`output/ilp_cuts_card.json`) |
| `base` | 400 | 0 | time limit, **no primal solution** (`output/ilp_base.json`) |

Honest reading: the polarity inequalities are valid but **do not decide Q9.1 within 4 minutes**,
and they cannot help the *LP* at all, because `x ≡ 3/8` satisfies every one of them
(`8·3/8 = 3 ≤ 6`) — the LP relaxation is still feasible at value `|S| = 150`, exactly as `K1520`
proves for the uncut model. They are a genuine nonlinear (per-line) prune for a combinatorial
search, not a relaxation separator.


## Files

| path | role |
|---|---|
| `scripts/w37geom.py` | exact `W(3,q)` model: points, isotropic lines, polar lines (point numbering identical to `w37-k53-20261202/independent_audit101/geom.py`) |
| `scripts/verify_polar_pair.py` | replays the stored witnesses at `q=5,7` and checks the local plane identity `(2.1)` (the proof's only hypothesis), Theorem PP, the profile symmetry and the two closed forms |
| `scripts/target_profile.py` | closed forms for every `m` at `q=7`; the residual linear system at `m=3` |
| `output/verify_polar_pair.json` | machine-check transcript (`ALL CHECKS PASS`) |
| `output/target_profile.json` | the profile a hypothetical 3-ovoid of `W(3,7)` must have |
| `PROOF.md` | the theorem, its proof, corollaries, and honest limits |

## Reproduction

```sh
python research/experiments/w37-polar-line-histogram-20261203/scripts/verify_polar_pair.py
python research/experiments/w37-polar-line-histogram-20261203/scripts/target_profile.py
```

Both are pure Python (no third-party packages) and deterministic.

## Limits (read before citing)

* Theorem PP is necessary, not sufficient. It does **not** decide Q9.1. After it the polar profile
  of a hypothetical 3-ovoid at `(7,3)` is still a one-parameter family: with `n_j = n_{6−j}` the
  two independent moment relations are `2(n₀+n₁+n₂) + n₃ = 2450` and `9n₀ + 4n₁ + n₂ = 2625`
  (55,089 non-negative integer solutions — `output/target_profile.json`). The third moment adds
  nothing, which is the degeneration recorded in `K1521`.
* The `q=7, m=3` and `m=4` columns of the tables are *targets*, not data: no witness exists.
