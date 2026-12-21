# PROOF15 — H_4 with symmetry: the symmetric locus is EMPTY (and why every relaxation route fails)

**Experiment:** `research/experiments/w37-k53-20261202/independent_h4/`
**Target:** BLP Q9.1 for W(3,7) — does a 3-ovoid exist? Equivalently (K1529, Thm 5), is
`H_4 : A x = 3·1, A x^{∘2} = 3·1, A x^{∘3} = 3·1, A x^{∘4} = 3·1` infeasible over `R^400`?
**Date:** 2026-12-03. **Scripts:** `w37lib.py`, `sym_prime.py`, `h4_sos.py`, `verify.py`.
**Data:** `sym_prime.json`, `h4_sos.json`, `verify.json`.

---

## 0. Verdict in one table

| # | claim | status |
|---|---|---|
| A | `H_4 ⟹ x ∈ {0,1}^400`; hence **every symmetric H_4-solution is a symmetric 3-ovoid** and conversely | **PROVED** (K1529 Thm 5; re-verified here, C1+C2) |
| B | testing **6 elements** (the prime-order classes of `Sp(4,7)`) decides the invariant question for **all** subgroups simultaneously | **PROVED** (Cauchy + `ker(Sp→PSp) = {±I}`) |
| C | **no** nontrivial prime-order element of `PSp(4,7)` has an invariant 3-ovoid; all 7 classes tested exactly | **VERIFIED** (6 classes: branch-and-bound infeasibility certificates `status = 2`; 1 class `[4]`: **PROVED** by size arithmetic, §3.2) |
| D | hence every 3-ovoid (if one exists) has **trivial stabiliser** in `PSp(4,7)`, i.e. `Stab_{Sp(4,7)}(S) ⊆ {±I}` | **VERIFIED** (C) |
| E | corollary: the number of 3-ovoids is `≡ 0 mod 138 297 600` (free action), and through any point it is `0` or `≥ 691 488` | **PROVED from D** |
| F | the spread ansatz (`x` constant on the 50 spread classes) has **no** solution of `H_2`, a fortiori none of `H_4` | **PROVED** (2 lines) |
| G | any "2 values per spread line / per orbit" ansatz collapses to the 0/1 problem (no enlarged family) | **PROVED** (Theorem A per line) |
| H | the box `0 ≤ x ≤ 1` is **not** a relaxation: `H_2 + box ≡ the problem` | **PROVED** (verified identity, C5) |
| I | "is every `H_3` solution outside `[0,1]^400`?" is **equivalent to Q9.1**, not a relaxation of it | **PROVED** (H) |
| J | no degree-based SOS/SDP shortcut exists: the certificate lives in `J = (x²−x) + (Ax−3·1)`, which is real radical with `V(J) = {0/1 solutions}`, so `1 ∈ J ⟺ ¬Q9.1` | **PROVED** (Real Nullstellensatz; argument in §6) |
| K | the "one-sided / strictly convex over the LP polytope" idea | **FAILED** (§6.3) |

**Bottom line.** Q9.1 has **no symmetric solution and no symmetric obstruction**: the
invariant locus is empty at every level, so symmetry can neither produce a 3-ovoid nor
be used to prove its non-existence. Any resolution of Q9.1 must be *asymmetric*. All
relaxation routes proposed in the brief either (i) collapse back to the 0/1 problem
(box, `H_2`, "2-valued", `H_3`-outside-the-box) or (ii) require exactly the boolean
refutation of the linear system `A x = 3·1` over `{0,1}^400` (SOS/Positivstellensatz).

---

## 1. Theorem A — symmetry of `H_4` is symmetry of a 3-ovoid (PROVED)

Per line `L` (8 points) put `p_j = Σ_{q∈L} x_q^j`. Newton's identities give, from
`p_1 = p_2 = p_3 = p_4 = 3`:

```
e_1 = 3,  e_2 = (p_1²−p_2)/2 = 3,  e_3 = (p_1³−3p_1p_2+2p_3)/6 = 1,
e_4 = (p_1⁴−6p_1²p_2+3p_2²+8p_1p_3−6p_4)/24 = 0
⟹ f(t) = t^8 − 3t^7 + 3t^6 − t^5 = t^5 (t−1)^3
⟹ the multiset is {1,1,1,0,0,0,0,0}.
```

Verified symbolically (`h4_sos.py`, C2: `[3,3,1,0]`, `factor = t**5*(t-1)**3`).
Equivalently the SOS identity (C1, exact for integer `x`, residual `1.4e-13` for
Gaussian `x` on all 400 lines)

```
Σ_{q∈L} x_q²(x_q−1)² = (A x^{∘4})_L − 2(A x^{∘3})_L + (A x^{∘2})_L
```

has RHS `3−6+3 = 0`, and a sum of squares vanishing termwise forces `x_q ∈ {0,1}`.
Since every point lies on a line, `x ∈ {0,1}^400`, and with `A x = 3·1` this is a
3-ovoid. **So "H_4 with symmetry" is not a weaker question than "3-ovoid with
symmetry" — they are the same finite question.** This is the reduction the brief asked
for, and it also kills the hope of §1 of the brief: there is no enlarged "two values
per spread class" family (claim G).

## 2. Theorem B — six elements decide all subgroups (PROVED)

Let `S` be `G`-invariant for some `1 ≠ G ≤ Sp(4,7)`.
`K = ker(Sp(4,7) → PSp(4,7)) = {±I}` and `−I` acts trivially on the 400 points, so
every `S` is `{±I}`-invariant. By Cauchy, `G/(G∩K)` has an element of prime order
`p ∈ {2,3,5,7}`; a lift `g` has order `p·(1 or 2)`, and either `g` or `g²` has order
`p` and acts nontrivially on points. Hence

```
  (no nontrivial prime-order element of PSp(4,7) fixes a 3-ovoid)
    ⟹ Stab_{PSp(4,7)}(S) = 1                    for every 3-ovoid S.
```

This is the *strongest possible* symmetry statement: it subsumes every subgroup
enumeration (spread stabiliser, Sylow subgroups, point stabilisers, Singer cycles,
Borel, …). The brief's plan of "enumerate subgroups" is dominated by 6 elements.

### The prime-order classes (symplectic rational canonical form)

| p | class description | representative | point orbits `r` | fixed pts |
|---|---|---|---|---|
| 2 | `V = V_+ ⊥ V_-`, `dim V_± = 2` (hyperbolic planes) | `diag(1,−1,1,−1)` | 208 (16 + 192 pairs) | 16 |
| 2 | `−I` (central, trivial on points — no information) | `−I` | 400 | 400 |
| 3 | `V_1` nondeg. `dim 2`, `dim V_ω = dim V_{ω²} = 1` | `diag(2,1,4,1)` | 140 (10 + 130) | 10 |
| 3 | `V_1 = 0`, `dim V_ω = dim V_{ω²} = 2` | `diag(2,2,4,4)` | 144 (16 + 128) | 16 |
| 5 | non-split (Singer); `5 | q²+1`, `5 ∤ q−1`; one class | random walk | 80 (all size 5) | 0 |
| 7 | nilpotent type `[4]` (regular unipotent) | random walk | 58 (1 + 57) | 1 |
| 7 | nilpotent type `[2,2]` | random walk | 64 (8 + 56) | 8 |
| 7 | nilpotent type `[2,1,1]` (elation / transvection) | `τ_a = I − a aᵀM₀` | 106 (57 + 49) | 57 |

The nilpotent types of `sp(4,7)` are the partitions of 4 in which the multiplicity of
every **odd** part is even: `[4]`, `[2,2]`, `[2,1,1]`, `[1^4]`. They are separated by
`#Fix = 1, 8, 57, 400`; all three nontrivial ones were found by the random walk
(`fixed-point counts covered: [0,1,8,10,16,57]`). `p=2` and `p=3` are semisimple
(`char 7 ≠ 2, 3`); the form pairs the `λ` and `λ^{-1}` eigenspaces, so
`dim V_λ = dim V_{λ^{-1}}`, giving exactly the two split `p=3` classes. For `p=5`,
`5 ∤ q−1` forces the non-split torus of order `q²+1 = 50`, and the Frobenius
`x ↦ x^7` sends `ζ ↦ ζ²`, so all order-5 elements are conjugate: one class.

## 3. Theorem C — every class is empty (VERIFIED)

### 3.1 The exact 0/1 system and its seven certificates

For each representative `g` with orbit partition `Ω_1..Ω_r` we solved the **exact 0/1
system**

```
z ∈ {0,1}^r ,     Σ_c z_c |L ∩ Ω_c| = 3   ∀ L ∈ L(W) ,     Σ_c z_c |Ω_c| = 150
```

(`Σ_c z_c|Ω_c| = 150` is implied: summing all line equations gives `8|S| = 3·400`).

| g | `r` | 0/1 feasible | solver status | real relaxation | time |
|---|---|---|---|---|---|
| `p2` non-central | 208 | **no** | 2 (infeasible) | feasible | 5.2 s |
| `p3` `1+1│2` | 140 | **no** | 2 | feasible | 59.5 s |
| `p3` `2+2` | 144 | **no** | 2 | feasible | 0.3 s |
| `p5` Singer | 80 | **no** | 2 | feasible | 11.5 s |
| `p7` `[4]` | 58 | **no** | 2 | feasible | 0.07 s | ← also **PROVED**, §3.2 |
| `p7` `[2,2]` | 64 | **no** | 2 | feasible | 0.1 s |
| `p7` `[2,1,1]` | 106 | **no** | 2 | feasible | 0.3 s |
| `−I` (control) | 400 | — | 1 (time limit) | feasible | 61.8 s |

`status = 2` is HiGHS' branch-and-bound **infeasibility certificate**. Every solver run
that returned a witness would have been re-verified directly against `A`
(`is_nd_ovoid`); no witness was ever returned. `verify.py` re-derives the class data with
an independent seed and checks two **rigorous necessary conditions** (§3.2, §3.3).

**Note the last column.** The *real* relaxations are all feasible (exact `mod 2^31−1`
rank test: no inconsistency). So the obstruction is **integrality, not linear algebra**
— the same phenomenon as K1516/K1520/K1528, now at orbit level. This is why every
linear/spectral argument is blind here.

### 3.2 The regular unipotent class is empty by *size arithmetic* alone (PROVED)

Let `g` have nilpotent type `[4]`: its orbits on the 400 points are **one fixed point
and 56 orbits of size 7** (verified: `r = 58 = 1 + 57`, `#Fix = 1`). A `g`-invariant
3-ovoid is a union of orbits, so with `a ∈ {0,1}` the fixed-point indicator and `b` the
number of chosen 7-orbits

```
150 = |S| = a + 7b  ⟹  a ≡ 150 ≡ 3  (mod 7),
```

which is impossible for `a ∈ {0,1}`. **No 3-ovoid is invariant under a regular
unipotent element.** (This is exactly the kind of arithmetic that the `mod 2` and linear
relaxations cannot see: `150` is even and `7` is odd, so the parity system is blind to
it.) The same DP check (`verify.py`, `size_arithmetic`) shows the remaining six classes
*pass* this test (`150` is representable), so no further class is settled this way.

### 3.3 The mod-2 (parity) relaxation is blind (VERIFIED, a genuine negative result)

Since `z ∈ {0,1}`, the system implies its `mod 2` version

```
Σ_c z_c |L ∩ Ω_c| ≡ 1  (mod 2)      for all 400 lines L
```

which is a `GF(2)` linear system and can be decided exactly. Result (`gf2_orbit.py`):
**consistent for all seven classes**, with ranks `60, 58, 55, 44, 33, 33` out of
`r = 208, 140, 144, 80, 58, 64` — i.e. the parity content is only a third to a half of
the variables and leaves `2^25 … 2^148` parity-solutions. So, unlike the `F_2` count
`rank A = 225` of K1520, **no parity/`F_2` argument can exclude a symmetric 3-ovoid
either**: the obstruction is genuinely arithmetic (`mod 7`, `mod 3`), not `2`-adic.

### 3.4 A structural lemma for the involution (PROVED, machine-checked)

`σ = diag(1,−1,1,−1)`: `V_+ = ⟨e₁,f₁⟩`, `V_- = ⟨e₂,f₂⟩` are **hyperbolic planes**, so
`P(V_±)` are PG-lines but **not** lines of `W(3,7)` (a first version of this note wrongly
assumed they were polar lines — corrected here). Verified: `|Fix| = 16`, exactly **64**
`σ`-invariant lines, all of the form `⟨a,b⟩` with `a ∈ P(V_+)`, `b ∈ P(V_-)`, and all
**8** lines through any fixed point are invariant, each meeting `P(V_-)` in exactly one
point. On such a line the points are `a, b, a+tb (t ∈ F_7^*)` with `t ↦ −t` pairing the
last six, so

```
3 = |S∩L| = [a∈S] + [b∈S] + 2k  ⟹  exactly one of a, b lies in S.
```

For all 64 pairs `(a,b)` this forces `S ∩ P(V_+) = P(V_+)`, `S ∩ P(V_-) = ∅` (or the
mirror) — a genuine restriction, but not yet a contradiction. The MIP closes it. (This
is why the brief's "3 points on each of two polar lines" picture had to be replaced.)

## 4. Theorem F — the spread ansatz is empty (PROVED, no computation needed)

`W(3,7)` has a spread: verified computationally, 50 pairwise skew lines covering all 400
points (`sym_prime.py`, ILP exact cover on `Aᵀ`).

* **Real version.** If `x` is constant on each spread class (`x|_ℓ = λ_ℓ` for the 50
  lines `ℓ`), the constraint `A x = 3·1` on `ℓ` reads `8λ_ℓ = 3`, so `λ_ℓ = 3/8` for
  every `ℓ`, i.e. `x = (3/8)·1`. Then `A x^{∘2} = 8·(9/64)·1 = (9/8)·1 ≠ 3·1`.
  **No `H_2` solution, hence no `H_4` solution.** Numerically: the least-squares
  solution is `λ = 0.375` with spread `1.9e-15`, `‖Ax−3‖_∞ = 1.1e-14`, and
  `‖Ax^{∘2}−3‖_∞ = 15/8` exactly as predicted.
* **0/1 version.** A union of spread lines meets each spread line in `0` or `8`
  points, never `3`: infeasible (MIP).
* **"Two values per class (2+6 or 4+4)"** — the brief's suggested enlargement: by
  Theorem A any `H_4` solution is `0/1` **pointwise**, and a `0/1` vector constant on a
  class is `0` or `1` on the whole class. So the family collapses to "union of spread
  lines" and is empty. More generally, **any ansatz whose per-line value multiset takes
  at most two values is forced to be `{1,1,1,0^5}`** — the two-valued family *is* the
  0/1 problem (cf. K1528 Thm 3 for `H_3`).

So the brief's "most promising" direction is closed **in two lines**, and the reason is
structural (Newton), not computational.

## 5. Theorem E — counting consequences of trivial stabilisers (PROVED from D)

If a 3-ovoid exists, `G = PSp(4,7)` (`|G| = 138 297 600`) acts **freely** on the set of
3-ovoids. Hence

```
#(3-ovoids) ≡ 0  (mod 138 297 600),
#(3-ovoids through a fixed point) = 0  or  ≥ |G_p| = 691 488,
and  400·m = 150·N  ⟹  N = 8m/3.
```

These are unconditional consequences of Theorem C/D and are the only *global* facts
about 3-ovoids obtained here. (No contradiction: `N ≤ C(400,150)`.)

## 6. Which of the brief's directions are valid — and which are not

### 6.1 Valid but empty
* **(1) Constant on subgroup orbits.** Valid, decidable, and **decided**: empty for
  every subgroup, by §2–§3.
* **(1′) Spread-compatible multisets.** Valid only in the trivial sense — see Theorem F/G.

### 6.2 Valid but equivalent to the problem (no relaxation gain)
* **(2)+(3) The box.** `0 ≤ x ≤ 1` is **not** a relaxation. On a line,
  `Σ_{q∈L} x_q(1−x_q) = p_1 − p_2 = 0` with nonnegative terms, so `H_2 + box` already
  forces `x ∈ {0,1}^400` (identity verified, residual `1.1e-15`). So `H_2 + box`,
  `H_3 + box`, `H_4 + box` are **all exactly Q9.1**. Consequence: any LP/SDP relaxation
  that *contains the box* cannot be strictly weaker than the problem — which is the
  precise sense in which K1528's "strongest LP = 50" is the end of that road.
* **(2) "Is every `H_3` solution outside `[0,1]^400`?"** This is *equivalent* to Q9.1,
  not a step towards it: a `0/1` `H_3`-solution would be inside the box, and `0/1` +
  `H_1` is a 3-ovoid. The `H_3` ghosts of K1528 (`−0.21, 1.13, 0.29`) show the box is
  not automatic, but proving "all `H_3` solutions avoid the box" *is* proving Q9.1.

### 6.3 Failed as a decision method
* **(4) SOS/SDP at low degree.** Let `Q(x) = Σ_L Σ_{q∈L} x_q²(x_q−1)² ≥ 0`. As a
  *function*, `Z(Q) = {0,1}^400` exactly (every point lies on a line), so
  `min_{Ax=3·1} Q = 0 ⟺ Q9.1 is false`. The natural ideal is
  ```
  J = (x_p² − x_p : p ∈ P) + (A x − 3·1) ⊆ R[x_1..x_400]
  ```
  Every complex solution of `x_p² = x_p` is already real `0/1`, so `J` is radical and
  real and `V(J) = {0/1 solutions of Ax = 3·1}`. By the Real Nullstellensatz
  ```
  1 ∈ J  ⟺  V(J) = ∅  ⟺  no 3-ovoid  ⟺  Q9.1.
  ```
  So **the algebraic certificate exists exactly when Q9.1 is true, and it *is* the
  refutation of the boolean linear system `A x = 3·1` over `{0,1}^400`.** The degree-4
  SOS identity is a *reformulation*, not a certificate: it does not put `Q` into
  `(Ax−3·1)` (indeed `Q(3/8·1) = 175.78 ≠ 0`), and the quadratic generators `x²−x` are
  what carry all the difficulty. No degree counting shortens this: the system's
  constraints are degrees 1 and 2, so a degree-`d` Positivstellensatz is available at
  every `d ≥ 2`, and its content is precisely the boolean refutation. **Verdict: no
  decision power; the "degree 4" hope is a restatement.**
* **(4′) Calibration of `Q`.** Minimising `Q` over the affine slice
  (`x = (3/8)1 + K u`, `dim ker A = 175`, 24 restarts, projected gradient, `h4_sos.py`
  C6): `Q(3/8·1) = 175.78`, best value found `5.907` at a non-`0/1` point
  (`max|x_p²−x_p| = 0.46`). An **upper** bound on `min Q` only — it can never certify
  anything (K1528's calibration warning: numerical feasibility statements about this
  problem are void). Recorded as calibration, not evidence.
* **(3′) One-sided / strictly convex functional over the LP polytope.** The strongest LP
  (K1528) is exactly `50 = v/(q+1)` with a fractional optimum, so no convex functional
  over that polytope can have a `0/1` minimiser for `k ≥ 53`. Failed.
* **(2′) `H_3` (or `H_2`) without the box.** Blind (K1528 Thm 2/3/4: `r`-valued ghosts).
  Nothing new to add; the ghosts live outside the box, which is exactly why the box
  cannot be dropped and why it cannot help either.

### 6.4 The offset form (K1529) re-derived exactly
`x = (3/8)·1 + k`, `k ∈ ker A = ker(A)` (`dim 175`). Binomial expansion with
`A k = 0`, `A 1 = 8·1` gives (exact rationals, `h4_sos.py` C4)

```
A x^{∘2} = 3·1  ⟺  A k^{∘2} = (15/8)·1
A x^{∘3} = 3·1  ⟺  A k^{∘3} = (15/32)·1
A x^{∘4} = 3·1  ⟺  A k^{∘4} = (285/512)·1
```

consistent with K1529. Note the constants are *not* `3 − 8(3/8)^j`; the lower-order
`k`-terms contribute (this is an easy place to make an error — it was caught here).

## 7. What would actually decide Q9.1

1. **A boolean refutation** of `A x = 3·1`, `x ∈ {0,1}^400` (CP/SAT/resolution).
   K1528: `k = 50` refutes in 3.3 s, `k = 51` is UNKNOWN after 782 678 conflicts; the
   wall is 4 below the question. Theorem C removes *all* symmetry reductions that could
   have shrunk this refutation — the problem is genuinely asymmetric.
2. **A global (non-symmetry) argument** — e.g. a counting/design argument that does not
   go through the stabiliser. Theorem E (`N ≡ 0 mod 138 297 600`) is the only global
   constraint found, and it is far too weak.
3. **Not**: LP/cut/SOS/spectral/moment/symmetry. Each is now closed with a proof
   (K1516, K1520, K1521, K1526, K1528, and §6 here).

## 8. Reproduction and honesty

```sh
python sym_prime.py     # ~6 min : prime-order classes (MIP), spread, involution structure
python h4_sos.py        # ~21 s  : SOS identity, Newton, offset constants, box, Q calibration
python gf2_orbit.py     # ~3 min : mod-2 parity relaxation for all classes (§3.3)
python verify.py        # ~3 min : independent seed; geometry axioms, size arithmetic, mod 2
```

Files: `w37lib.py` (W(3,7) model, orbit tools, MIP wrapper), `sym_prime.py`,
`h4_sos.py`, `gf2_orbit.py`, `verify.py`; results `sym_prime.json`, `h4_sos.json`,
`gf2_orbit.json`, `verify.json`; this document. Everything is pure `numpy`/`scipy`
(HiGHS) / `sympy`; no external data, no network.
* PROVED — mathematical proof in this document (A, B, F, G, H, I, J, E, and the
  `p7 [4]` class of C by size arithmetic, §3.2).
* VERIFIED — exact finite computation with a solver certificate and direct witness
  re-verification (C for the six remaining classes, D). Caveat: those six 0/1
  infeasibility certificates come from HiGHS' branch-and-bound; no independent formal
  proof is given for them. `verify.py` re-runs the class analysis with an independent
  seed and confirms that the two *a priori* rigorous filters it implements (sub-multiset
  size arithmetic and the `mod 2` relaxation) do not settle them — so the MIP
  certificates are the only evidence there. A solver-free exhaustive DFS was attempted
  and **did not terminate** within a 75 s budget per class (`r ≥ 58`, ~3·10⁵ nodes), which
  is why the MIP path is the one reported.
* FAILED — direction shown to have no decision power (§6.3).
* The `mod p` rank test (`p = 2^31−1`) is a genuine proof of *real* infeasibility when
  it fires; here it never fires, so it only proves that linear algebra is blind. Same
  for the `mod 2` system: it never fires, which is itself the negative result §3.3.

**Not claimed.** No statement about the existence of a 3-ovoid in `W(3,7)` is made or
implied. Q9.1 remains open. What is proved here is that **symmetry cannot be a source of
either a solution or a contradiction**, and that the remaining relaxations are
equivalent to the problem itself.
