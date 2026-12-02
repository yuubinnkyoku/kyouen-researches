# Independent audit of K1529 (H_4 ⟺ 3-ovoid)

Auditor: independent agent, fresh code, no reuse of repo verifiers.
Directory: `research/experiments/w37-k53-20261202/independent_audit110/`.
Item under audit: `research/knowledge/items/K1529-H4-equivalence.md` (NOT edited).

Geometry rebuilt from scratch (`wk.py`): points = 1-dim subspaces of GF(q)^4,
lines = totally isotropic 2-spaces for ω(u,v)=u0v2−u2v0+u1v3−u3v1.

| q | points | lines | line size | point degree | pair multiplicity | rank A | dim ker A |
|---|---|---|---|---|---|---|---|
| 5 | 156 | 156 | 6 | 6 | 1 | 91 | 65 |
| 7 | **400** | 400 | **8** | 8 | 1 | **225** | **175** |

## PASS/FAIL table

| # | Claim | Verdict | My numbers |
|---|---|---|---|
| 1 | SOS identity for 8 symbolic vars + random reals | **PASS** | `simplify(LHS−RHS) = 0`; max rel. err 1.99e−15 (q=5), 1.53e−15 (q=7) over 200 random real x × all lines |
| 2a | genuine 3-ovoid at q=5 satisfies A x^{∘j}=3·1, j=1..4 | **PASS (exact)** | 3-ovoid found independently (78 pts, every line exactly 3); integer residuals **exactly 0** for j=1,2,3,4 |
| 2b | every real H_4 solution with A x=3·1 is 0/1 | **PASS (q=5, numerical)** | 40 Adam starts minimising Σx²(x−1)² over {Ax=3}: min 7.96e−25 → 0, **0** non-binary minimisers, all with 78 ones; q=7: min found 0.739 > 0, no zero (consistent, not a proof) |
| 3a | d=1: rank A = 225, affine space dim 175 | **PASS** | rank A = 225, ker = 175, explicit particular+kernel basis dim 175 (‖A x0−3‖∞ = 6.9e−14) |
| 3b | d=2 two-valued ghost, residuals ~1e−14, fails at j=3 | **PASS at q=5, q=3; PARTIAL at q=7** | q=5 k=2 (52 pts) & k=4 (104 pts): j=1,2 residual ≤ 8.9e−16; j=3 = **3√2/8 = 0.530330**. q=3 k=2: j=3 = **3/8 = 0.375000**. q=7 k=4: 4-ovoid **not rebuilt** (searches failed); its residual **15/32 = 0.468750** confirmed exactly from the value arithmetic |
| 3c | 4-valued ghost: 2Σv^j=3 for j=1,2,3 exactly, j=4 → 3/16 | **PASS (exact, arithmetic)**; realisation on a q=7 4-partition **NOT reproduced** | sympy: Σv^j = 3/2 for j=1,2,3; Σv⁴ = **51/32**, so 2Σv⁴−3 = **3/16 exactly**; e = (3/2, 3/8, −1/16, **0**) |
| 4 | Vandermonde forces a single count vector m per line; (4,2,2) values | **PASS** (direction used); **caveat** on the converse | det V = −abc(a−b)(a−c)(b−c) ≠ 0 for distinct non-zero values ⇒ m = V⁻¹(3,3,3) unique. (4,2,2) solution: **(−0.060327, 0.510774, 1.109879)** = item's (−0.0603, 0.5108, 1.1099) |
| 5 | any line-regular partition with r ≥ 5 forces a 3-subset | **PASS (exhaustive)** | 64 compositions of 8 into r ≥ 5 parts, **0** without a sub-multiset summing to 3 |
| 6 | (2,2,2,2) quartic has exactly 2 real roots | **PASS** | e = (3/2, 3/8, −1/16, 3/128); discriminant **−3375/262144**; roots 1.081115, 0.606288, **−0.093701 ± 0.164247i** ⇒ exactly 2 real |

Everything the item asserts numerically that I could rebuild matches to the printed digits.

## Details

### 1. The identity (PASS, but it is termwise)

Symbolic (`claims_symbolic.py`):

```
simplify( Σ_{p∈L} x_p²(x_p−1)² − [Σ x_p⁴ − 2Σ x_p³ + Σ x_p²] ) = 0     (8 symbols x1..x8)
```
and with arbitrary 0/1 row weights `w`: `Σ w_p(x_p⁴−2x_p³+x_p²) − Σ w_p x_p²(x_p−1)² = 0`.

Reason: `(A x^{∘j})_L = Σ_{p∈L} x_p^j` because A is a 0/1 incidence matrix, so the
"identity" is just `x⁴−2x³+x² = x²(x−1)²` summed over the points of the line.
Consequently it holds for **any** 0/1 matrix — verified as a control on a random
50×20 0/1 matrix (max err 3.6e−15). Numeric on the real geometries: 200 random
real x (scales 1e−3..1e3) × all 156 / 400 lines, max relative error 1.99e−15 / 1.53e−15.

Consequence chain used by the item is therefore sound: H_4 ⇒ Σ_p x_p²(x_p−1)² = 0
line-wise ⇒ x ∈ {0,1}^400; with A x = 3·1 this is a 3-ovoid; conversely 0/1 gives
x^{∘j}=x for all j, so H_4 ⟺ H_d (d ≥ 4) ⟺ 3-ovoid. **PASS**, and the identity is
"geometry-free", which is worth knowing but is not an error.

### 2. H_4 ⟺ 3-ovoid

* q=5 3-ovoid: found by fresh local search in 0.9 s (78 points, 156/156 lines with
  exactly 3). Exact integer check: `max |A x^{∘j} − 3| = 0` for j = 1,2,3,4
  (stronger than the item's "exactly" — this is 0, not 1e−14). Note line size is
  6 at q=5, so this also confirms that the argument is independent of the line size.
  At q=5 a 3-ovoid is a hemisystem ((q+1)/2 = 3), as expected.
* Designed search for non-0/1 H_4 solutions: minimise the explicit non-negative SOS
  functional over the affine space {A x = 3·1} (dim 65 at q=5, 175 at q=7) with Adam
  from 40 random starts (`solver_search.py`).
  - q=5: min 7.96e−25 → every minimiser is 0/1 (max distance to {0,1} = 2.2e−13),
    78 ones, all four moments residual ≤ 1.1e−12. **0 non-binary zeros.** The affine
    minima are exactly the 3-ovoids.
  - q=7: best (lowest) value found 7.385e−01 with max distance to {0,1} = 0.34 and
    support 151; moments j=2,3,4 residual 0.34/0.25/0.43. No zero of the SOS was
    found, i.e. no numerical evidence against the item — but this is a search, not a
    proof (it does not establish inf > 0).
  - The q=7 3-ovoid search also failed (swap-SA 3M iters: cost 14; min-conflicts 1.2M:
    cost 26), consistent with Q9.1 but not evidence.

### 3. The blind degrees

**(a)** rank A = **225** at q=7, so `A x = 3·1` has a 400−225 = **175**-dimensional
affine solution space (explicit basis built; ‖A x0 − 3‖∞ = 6.9e−14). **PASS.**
(For contrast: q=5 has rank 91, kernel 65 — the item's 175 is a q=7 statement.)

**(b) Two-valued ghost.** For a k-ovoid S, x = α1_S + β1_{S^c}; the 2×2 system
kα+(s−k)β = 3, kα²+(s−k)β² = 3 was solved exactly in sympy and evaluated on the
actual ovoids found:

| geometry | |S| | j=1 | j=2 | j=3 (exact) | item |
|---|---|---|---|---|---|
| q=5, k=2 | 52 | 4.4e−16 | 4.4e−16 | **3√2/8 = 0.530330** | 0.530 |
| q=5, k=4 | 104 | 8.9e−16 | 8.9e−16 | **3√2/8 = 0.530330** | 0.530 |
| q=3, k=2 | 20 | 4.4e−16 | 4.4e−16 | **3/8 = 0.375000** | 0.375 |
| q=7, k=4 | — | — | — | **15/32 = 0.468750** (arithmetic only) | 0.46875 |
| q=7, k=2 | — | — | — | 15√5/32 ± 15/32 = 0.579407 / 1.516907 | 0.579 / 1.517 |

The complete exact table (`residual_table.py`, s=4,6,8, all k) reproduces **all five**
of the item's quoted j=3 numbers, including the 0.579/1.517 pair, which comes from the
two branches at (s,k)=(8,2). So the arithmetic of the item is right.

**Partial failure (my side):** I could not rebuild a 4-ovoid at q=7 (needed for the
"residual over a real ovoid" check): swap-SA 3M iterations (cost stuck 14) and
min-conflicts 1.2M (cost 26) both failed; a 2-ovoid at q=7 failed too (cost 44). The
value 15/32 for (s,k)=(8,4) is nevertheless exact and forced, so the item's number is
correct — only its *geometric* instantiation at q=7 is unverified by me.

**(c) Four-valued ghost (exact, sympy).** v = (0, ½, (1±√(3/2))/2):

| j | Σ v^j | 2Σ v^j | 2Σ v^j − 3 |
|---|---|---|---|
| 1 | 3/2 | 3 | 0 |
| 2 | 3/2 | 3 | 0 |
| 3 | 3/2 | 3 | 0 |
| 4 | **51/32** | 51/16 | **3/16** |

Polynomial: `t⁴ − 3t³/2 + 3t²/8 + t/16` (e₄ = 0, `e_4`-free family ✓). **PASS for the
arithmetic.** The numerical residual check on an actual q=7 4-partition (item's
4.4e−16 and ‖A x^{∘4}−3‖ = 3/16) was **not** independently reproduced: the K1520
4-partition of W(3,7) into four 2-ovoids was not rebuilt (swap-SA 4M iters: cost 316;
min-conflicts 1.2M iters: cost 380; an earlier variant also had a bookkeeping bug and
was discarded). Note the statement itself is forced: on any (2,2,2,2) line-regular
partition with these four values, every line gives exactly 2Σv^j, hence residuals
0,0,0,3/16 — so no discrepancy is expected, only a missing independent realisation.

### 4. Vandermonde (PASS, with one caveat)

* det [[λ_i^j]] = **−abc(a−b)(a−c)(b−c)** ≠ 0 whenever the three line values are
  distinct and non-zero ⇒ the count vector m on a line is `V⁻¹(3,3,3)`, hence **the
  same on every line** ⇒ the value classes are m_i-ovoids. The direction the item uses
  is correct.
* Partitions of 8 into exactly 3 positive parts are exactly the item's five
  {(6,1,1),(5,2,1),(4,3,1),(3,3,2),(4,2,2)} — enumerated and matched.
* Solving Σ m_i λ_i^j = 3 (j=1,2,3) per m (4000 random starts each):

| m | real solutions with 3 distinct values | values (one representative) |
|---|---|---|
| (6,1,1) | yes (1) | (−0.5044, 0.3470, 1.4224) |
| (5,2,1) | yes (2) | (−0.2753, 0.4339, 1.3809) / (−0.3766, 0.2173, 1.1450) |
| (4,3,1) | yes (2) | (−0.1555, 0.5314, 1.3409) / (−0.0708, 0.6668, 1.2830) |
| (3,3,2) | yes (1) | (−0.125, 0.375, 1.125) = (−1/8, 3/8, 9/8) |
| (4,2,2) | yes (2) | **(−0.060327, 0.510774, 1.109879)** ✓ item; other (−0.2127, 0.2889, 1.1348) |

**(4,2,2) reproduces the item's values to all printed digits** and the multiset
{4,2,2} = the (2,2,4) partition of K1520. Caveat (LOW): the claim "the equations
determine (λ_i) uniquely" is only true in the direction used (values → m). In the
other direction m does **not** determine the values (two distinct real multisets for
(5,2,1), (4,3,1), (4,2,2)). Also every m is algebraically solvable, so the exclusions
in the item's table are geometric (no 1-ovoid for q odd; 3-ovoid = Q9.1), as the item
itself says. My independent search for a 1-ovoid at q=5 failed (best cost 24), which
is consistent with the classical "W(3,q), q odd, has no ovoid" but is not a proof.

### 5. r ≥ 5 (PASS, exhaustive)

64 compositions of 8 into r ≥ 5 positive parts (r = 5..8), **0** of them without a
sub-multiset summing to 3 (subset-sum scan over parts). So a line-regular partition
with r ≥ 5 does force a 3-ovoid, hence r ≤ 4 in a 3-ovoid-free geometry. **PASS.**

### 6. (2,2,2,2) quartic (PASS)

H_4 with four values each twice per line ⇒ Σ v_i^j = 3/2 (j = 1..4). Newton gives
e1 = 3/2, e2 = 3/8, e3 = −1/16, e4 = **3/128**; f(t) = t⁴ − (3/2)t³ + (3/8)t² + (1/16)t + 3/128.

```
discriminant = -3375/262144  != 0
roots: 1.0811145, 0.6062883, -0.0937014 +- 0.1642467 i   -> exactly 2 real roots
```
Matches the item's "2 real roots" and "−0.0937 ± 0.1642i". Hence no 4 real values,
so no (2,2,2,2) line-regular H_4 partition. **PASS.**

## Discrepancies

| id | severity | finding |
|---|---|---|
| D1 | INFO | The "SOS identity" is termwise (`x⁴−2x³+x² = x²(x−1)²`) and needs no geometry: it holds for every 0/1 matrix (verified on a random 0/1 matrix). The item's proof is correct; "SOS identity" oversells the content slightly. |
| D2 | MEDIUM (audit gap, not an error) | q=7 instantiation of the 2-valued ghost (k=4) not reproduced: no 4-ovoid at q=7 rebuilt (searches failed). Its number 15/32 = 0.468750 is confirmed exactly by value arithmetic. |
| D3 | MEDIUM (audit gap) | q=7 4-partition (2,2,2,2) not rebuilt, so the item's residuals 4.4e−16 and ‖A x^{∘4}−3‖ = 3/16 are confirmed only as forced arithmetic (0,0,0,3/16). |
| D4 | LOW | "the equations determine (λ_i) uniquely" (claim 4) is false in the m → λ direction; only λ → m is unique (that is all the proof needs). |
| D5 | LOW | Any "exactly"/"残差" statement verified here came out as exact 0 in integer arithmetic where the item quotes ~1e−16; i.e. the item's numbers are floating-point realisations of exact identities. No conflict. |

Not audited (outside the six claims): the parity certificates / rank 99–100 claim for
the four 2-ovoids of K1520, the (1,1,6) no-solution claim, the Jacobian-rank-2
singularity claim, the H_2/H_3/H_4 reduction formulas in k = x − (3/8)1, and the
q=5 4-partition values ("residual 0.46875/1.517" family).

## Verdict

Claims 1, 2, 3a, 3c (arithmetic), 4, 5, 6: **PASS**, with my own independent numbers.
Claim 3b: **PASS** at q=3 and q=5 (exact residuals), **partially verified** at q=7
(exact value arithmetic, but the geometric object was not rebuilt). The main theorem
`H_4 ⟺ 3-ovoid` is correct and its proof is a one-line SOS argument; the item's
numerical constants were all reproduced (0.375, 0.530, 0.579, 0.46875, 1.517, 3/16,
3/128, 225/175, 2 real roots). No claim in the item was contradicted.

## Files (this directory)

* `wk.py` — from-scratch W(3,q) model; `search.py` / `mc.py` — ovoid & partition searches
* `build_geom.py` — sizes, degrees, ranks; `claims_symbolic.py` — claims 1,3c,4,5,6
* `ghosts.py` — claim 2 exact check + two-valued ghosts; `residual_table.py` — exact residuals
* `solver_search.py` — SOS minimisation over {A x = 3·1}; `run_search.py`, `run_mc.py` — drivers
* `*.npy` — found ovoids; `*.json` — raw results
