# n_j for m-ovoids of W(3,5) — is the non-isotropic line profile a rigid invariant?

Experiment `w37-k53-20261202/independent_nj_q5`, independent implementation.
Answers the question left open at the end of K1520 ("何を制御すればよいか" item 1:
the *shape* of the n_j distribution beyond the two moments).

**Verdict: NO. n_j is not a rigid invariant.** Among 380 explicit 3-ovoids of
W(3,5) we find **54 distinct n_j vectors**; the variation is confined to a
2-dimensional lattice and is invisible to the moments of order ≤ 3.
All computations below are self-contained (`w35lib.py` re-derives W(3,5) from
F_5^4 and uses nothing else from the repo).

---

## 1. Geometry and polarity 【VERIFIED】

`W(3,5)` built from `V = F_5^4` with `B(u,v) = u0v2 − u2v0 + u1v3 − u3v1`.

| item | value | check |
|---|---|---|
| points of PG(3,5) = points of W(3,5) | 156 | = (q+1)(q²+1) ✓ |
| PG(3,5) lines | 806 | = [4 choose 2]_5 ✓ |
| isotropic (= GQ) lines | 156 | each with q+1 = 6 points ✓ |
| non-isotropic lines | 650 | = q²(q²+1) ✓ |

Polarity `L ↦ L^⊥` (the symplectic polarity of `B`):

- **fixed-point-free** on the 650 non-isotropic lines: `L^⊥ = L` in **0** cases;
- **involution**: `(L^⊥)^⊥ = L` in all 650 cases; the map is a bijection of the
  650-set onto itself;
- `L ∩ L^⊥ = ∅` for every non-isotropic `L` (**0**/650 exceptions) — `L, L^⊥` are
  skew, giving exactly **325 polar pairs**;
- isotropic lines are **absolute** (`L^⊥ = L`) in 156/156 cases.

## 2. Explicit m-ovoids 【VERIFIED】

Randomised local search on `Σ_{isotropic L} (|S∩L| − m)²` (two independent
construction styles for m = 3: unrestricted start, and a spread-based start that
picks m of the 6 points on each line of a 26-line spread). 590 samples over
6 processes, every returned set re-checked from scratch:

| m | \|S\| | samples | all 156 isotropic lines meet S in exactly m | distinct point sets |
|---|---|---|---|---|
| 2 | 52 | 60 | 60/60 | 60 |
| 3 | 78 | 380 | 380/380 | 380 |
| 4 | 104 | 150 | 150/150 | 150 |

Also verified for every sample: `|S∩L| + |S∩L^⊥| = 2m` for all 650 non-isotropic
lines (0 violations), and `|S| = m(q²+1)`.

## 3. The identities (K1520) 【VERIFIED, and one corrected reading】

For every one of the 590 samples (0 violations):

| identity | value at q=5, m=3 |
|---|---|
| (a) `n_j = n_{2m−j}` | holds for all 7 coordinates |
| (b) `Σ n_j = q²(q²+1)` | 650 |
| (c) `Σ j n_j = m q²(q²+1)` | 1950 |
| (d) `Σ C(j,2) n_j` | 2535 (= 1170 at m=2, 4420 at m=4) |

**Note on (d).** K1520 states `Σ C(j,2) n_j = N q (m(q−1)+1)/2` with `N`
undisplayed. The identity is **correct iff `N = |S| = m(q²+1)`**:
`78·5·13/2 = 2535` ✓. It does **not** hold with `N = q²(q²+1) = 650`
(that reading gives 21125 ≠ 2535). The closed form we verify is

```
Σ C(j,2) n_j = |S| · q · (m(q−1)+1)/2 ,      |S| = m(q²+1)
```
(= m=2: 52·5·9/2 = 1170, m=3: 78·5·13/2 = 2535, m=4: 104·5·17/2 = 4420),
which also follows directly from `Σ_{non-iso} C(|S∩L|,2) = C(|S|,2) − 156·C(m,2)`.

## 4. KEY QUESTION: 54 distinct profiles 【VERIFIED — refutes rigidity】

| m | samples | **distinct n_j** | distinct Sp-invariant point signatures |
|---|---|---|---|
| 3 | 380 | **54** | 94 |
| 2 | 60 | 5 | 7 |
| 4 | 150 | 5 | 8 |

Most frequent 3-ovoid profiles (n_0 … n_6), with sample counts:

```
[13, 82,140,180,140, 82, 13] ×37     [19, 66,150,180,150, 66, 19] ×32
[15, 76,146,176,146, 76, 15] ×30     [14, 78,147,172,147, 78, 14] ×25
[15, 78,138,188,138, 78, 15] ×14     [21, 62,148,188,148, 62, 21] ×14
[17, 72,144,184,144, 72, 17] ×13     [ 8, 94,137,172,137, 94,  8] ×13
...
```

Coordinate range over the 54 profiles (extremes from a targeted climb in
brackets):

| | n_0=n_6 | n_1=n_5 | n_2=n_4 | n_3 |
|---|---|---|---|---|
| min | **8** [8] | 36 | 120 | **140** [140] |
| max | **34** [34] | 96 | 180 | **240** [252] |

2-ovoids (m=2): `[88,168,138,168,88]`, `[96,136,186,136,96]`,
`[94,144,174,144,94]`, `[104,104,234,104,104]`, `[84,184,114,184,84]`.
4-ovoids (m=4): the same five reversed, `n_j(T) = n_{6−j}(S)` for the
complementary 2-ovoid `S`; in particular `n_0 = n_1 = n_7 = n_8 = 0` always.

Sampling is **not** uniform over the (given) 605 800 000 3-ovoids, so the
frequencies above are search artefacts; only the *existence* statements and the
ranges are meaningful. 54 is a lower bound on the number of profiles.

## 5. What is forced, and why the rigidity fails exactly at t = 4

Let `M_t = Σ_j C(j,t) n_j`. Computed on all 590 samples:

| m | forced | varies |
|---|---|---|
| 2 | M_0 = 650, M_1 = 1300, M_2 = 1170, **M_3 = 520** | M_4 |
| 3 | M_0 = 650, M_1 = 1950, M_2 = 2535, **M_3 = 1820** | M_4, M_5, M_6 |
| 4 | M_0 = 650, M_1 = 2600, M_2 = 4420, **M_3 = 4160** | M_4, M_5, M_6 |

**【PROVED】 Third-moment lemma.** For an m-ovoid of W(3,q) (q odd) with
`P = q²(q²+1)/2` polar pairs,

```
M_3 = (m−1)·M_2 − P·m(m−1)² + P·m(m−1)(m−2)/3 .
```

*Proof.* Expand `C(x,3)+C(2m−x,3)` in `y = x−m`: the `y³` and `y¹` terms cancel
identically and

```
C(x,3) + C(2m−x,3) = (m−1)y² + m(m−1)(m−2)/3 ,
```

checked exactly (rational arithmetic, `m ≤ 60`, every `x`) in `lemma_check.py`. Summing over the `P` polar
pairs gives the claim, because `Σ_{650}(x−m)² n_j = 2M_2 + 650m − 650m²` is
itself a function of `M_0` and `M_2`. ∎
Verified numerically on 590/590 samples (60 + 380 + 150).

`M_4` is *not* forced: `C(x,4)+C(2m−x,4)` is **quartic** in `y = x−m`, so it is
not a combination of the forced moments — and indeed it varies
(m=3 over the 54 profiles: `M_4 ∈ [727, 825]`, `M_5 ∈ [142, 240]`,
`M_6 ∈ [8, 34]`; m=2: `M_4 ∈ [84, 104]`; m=4: `M_4 ∈ [2294, 2314]`,
`M_5 ∈ [688, 728]`, `M_6 ∈ [84, 104]`).

**【PROVED】 The profile lattice is 2-dimensional.** With `n_j = n_{2m−j}` there
are four free coordinates `(n_0,n_1,n_2,n_3)` for m = 3, and the two independent
forced identities are

```
2n_0 + 2n_1 + 2n_2 +  n_3 = 650
15n_0 + 10n_1 + 7n_2 + 3n_3 = 2535
```

(the third is dependent: `(3) = −5·(1) + 2·(2)`). All 54 profiles satisfy both,
so the whole variation lives in a 2-parameter family: **two design moments see
everything except two degrees of freedom**.

## 6. Relation to the Sp(4,5)-orbits 【PROVED + VERIFIED】

- `n_j` is **Sp(4,5)-invariant**: the polarity and the isotropic/non-isotropic
  distinction are both preserved. Verified computationally: random symplectic
  transvection images of a 3-, a 2- and a 4-ovoid reproduce `n_j` exactly
  (9/9 controls).
- Hence **distinct profile ⟹ distinct orbit**. We have **≥ 54 Sp(4,5)-orbits**
  of 3-ovoids (≥ 94 using the finer per-point signature — for each `P ∈ S` the
  multiset of `|S∩L|` over the 25 non-isotropic lines through `P`).
- Consistency: `|Sp(4,5)| = 9 360 000` and 605 800 000 = 2⁶·5⁵·13·233 3-ovoids
  force **≥ 65 orbits** independently. So a large orbit count was expected; the
  new point is that `n_j` **sees** that multiplicity rather than collapsing it.
- **【PROVED】 Complement blindness.** `S^c` is again a 3-ovoid and
  `n_j(S^c) = n_j(S)` (because `n_j = n_{6−j}`). So `n_j` can never separate an
  orbit from the orbit of its complement — a structural reason for part of the
  coarseness (verified on 380/380 samples: complement is a 3-ovoid with the same
  profile, correctly reversed).

## 7. Interpretation

K1520 closed the arithmetic lever ("counting is blind": no integrality/divisibility
condition can exclude any `(q,m)`). This experiment closes the next lever: the
*first-order* profile `n_j` itself is **not** an invariant of the m-ovoid — it is a
2-parameter statistic of a space with at least 54 (probably very many) orbits.
`M_0 … M_3` are forced, and no statement about `n_j` alone can separate two
m-ovoids that happen to share a point of the lattice. Consequently:

- `n_j` carries **no** orbit information beyond two integers; it cannot certify
  non-existence or non-equivalence of m-ovoids;
- for a rigidity-style argument one has to go to genuinely 4-dimensional
  collinearity data (`M_4` and beyond) or to a structure sensitive to the
  *arrangement*, not the *counts* (cf. K1520 §"何を制御すればよいか" items 2–3);
- the 3-ovoids of W(3,5) are a good stress test precisely because `n_j` varies:
  with only 5 profiles for m = 2 and 5 for m = 4, the q=5, m=3 hemisystem case is
  the smallest where the profile genuinely degenerates.

## 8. Files

| file | role |
|---|---|
| `w35lib.py` | W(3,5), polarity, line/point incidence, local search, transvections |
| `run_experiment.py` | phases 1–4: geometry, 590 samples, identities, profiles |
| `analyze.py` | which moments `M_t` are forced vs vary; coordinate ranges |
| `extreme_walk.py`, `extremes2.py` | penalised / warm-started search for extreme profiles |
| `lemma_check.py` | exact (rational) check of the two algebraic lemmas |
| `finalize.py` | consolidates the deliverable JSON |
| `nj_profiles.json` | raw 590-sample log + verification log |
| `analysis.json` | moment analysis |
| `extremes.json` | extreme-profile searches |
| **`nj_q5_results.json`** | **deliverable: profiles, verification log, verdict, all samples** |

Reproduce (Python 3.12, stdlib only):

```sh
python run_experiment.py   # ~2 min on 6 processes
python analyze.py
python extreme_walk.py && python extremes2.py
python finalize.py
```

Labels: 【PROVED】 = mathematical argument given here; 【VERIFIED】 = exhaustive
check over the stated finite objects; no statement here is inferred from sampling
alone except the explicit ranges/counts of §4, which are lower bounds.
