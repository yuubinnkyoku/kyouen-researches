# W(3,7) 3-ovoid: the two-level eigenspace route — what it proves and why it dies

Dir: `research/experiments/w37-k53-20261202/independent_theory4/`
Run: independent fourth attack on **BLP Question 9.1** (does W(3,q), q > 5 odd, have a
3-ovoid?), continuing K1516 / K1515 / K1513 and `independent_m3_partitions/PROOF.md` (Theorem A).

Labels: **PROVED** (written mathematical argument) · **VERIFIED** (exact reproducible
computation in this dir) · **TESTED** (heuristic, no proof) · **FAILED** (route shown dead).

---

## 0. Verdict

| item | status |
|---|---|
| the two-level-eigenspace formulation is not a relaxation: it is *literally* the m-ovoid condition (§1, Thm 1.1) | **PROVED** |
| **quantization theorem**: every two-level vector of `ker A` over **R** is the "ovoid form" of an actual k-ovoid, k ∈ {1,…,q}; there are **no** genuinely non-0/1 two-level solutions (§1, Thm 1.2) | **PROVED** |
| the whole local data of an m-ovoid (regularity, equitable-partition quotient, its spectrum, Seidel/two-graph class, norm, edge/triangle counts) is **m-isomorphic**: identical for m = 1,2,3,4 (§1, Thm 1.3, `identities.py`) | **PROVED + VERIFIED** |
| `ker A = E_{-(q+1)}` and rank/dim formulas at q = 3,5,7 (`rank_Q A` = 25 / 91 / 225) | **VERIFIED** |
| **integral blindness**: the integer relaxation `A x = m·1, x ∈ Z^n` is feasible for **every** integer m, in particular m = 3 at q = 7 (§2, Thm 2.1) | **PROVED** (1 computed fact each at q=3,5,7) |
| no p-torsion: `rank_{F_p} A = rank_Q A` for all primes p ≤ 71, all q ∈ {3,5,7} | **VERIFIED** |
| explicit integer certificate at q=3: x ∈ Z^40 with all 40 line sums exactly 1, though W(3,3) has **no** ovoid | **VERIFIED** (`intsol1_q3.json`) |
| q=5 positive control: explicit **3-ovoid** (78 points), all two-level identities exact | **VERIFIED** (`m3_q5.json`) |
| q=3: no ovoid (exhaustive, 530 nodes) ⇒ no 3-ovoid | **VERIFIED** |
| the two-level-eigenspace route cannot decide m = 3 | **FAILED** (§3) |
| the integrality/parity route cannot decide m = 3 | **FAILED** (§2, Thm 2.1 + sharpness test §2.4) |
| 3-ovoid of W(3,7): exists? | **STILL OPEN** — nothing here decides it |
| what extra structure would be needed | §4: the **polarity / quadratic form**, i.e. data *not* carried by the incidence matrix |

The headline: the two-level ansatz and the integer lattice are both **provably blind**, and
the reason is structural, not accidental. Both are *equivalent* to (or weaker than) the
0/1 problem, so neither can produce the missing parity-sensitive obstruction.

---

## 1. The two-level structure: exact algebra, and why it has no slack

### 1.1 Setup (all verified for q = 3,5,7)

W(3,q): points = 1-dim subspaces of F_q⁴ with `B(x,y) = x₀y₁−x₁y₀+x₂y₃−x₃y₂`,
lines = totally isotropic 2-spaces. Then

```
n := #points = #lines = (q²+1)(q+1),      q+1 points per line, q+1 lines per point,
A = incidence matrix (n×n),               A·1 = Aᵀ·1 = (q+1)·1,
C := AᵀA = A Aᵀ = (q+1) I + Adj(Γ),
Γ = collinearity graph: SRG with eigenvalues  q(q+1)¹, (q−1)^{q(q+1)²/2}, (−(q+1))^{q(q²+1)/2}.
⇒  rank_Q A = n − q(q²+1)/2 ,      ker A = E_{−(q+1)}(Γ)  (as subspaces).
```

| q | n | spectrum of Γ | rank_Q A | dim ker A | predicted dim = q(q²+1)/2 | ker A = E_{−(q+1)} |
|---|---|---|---|---|---|---|
| 3 | 40 | 12¹, 2²⁴, (−4)¹⁵ | 25 | 15 | 15 | ✓ |
| 5 | 156 | 30¹, 4⁹⁰, (−6)⁶⁵ | 91 | 65 | 65 | ✓ |
| 7 | 400 | 56¹, 6²²⁴, (−8)¹⁷⁵ | 225 | 175 | 175 | ✓ |

(`spectrum_report.json`; q=7 reproduces PROOF.md Theorem A exactly.)

For an m-ovoid S put `x = 1_S`, `v = x − (m/(q+1))·1`, `w = (q+1)v = (q+1)x − m·1`.
Then `A x = m·1 ⟺ v ∈ ker A = E_{−(q+1)}`, and

```
v :  level 1 − m/(q+1) on S (m(q²+1) points),   level −m/(q+1) off S ((q+1−m)(q²+1) points)
w :  level q+1−m on S,                          level −m off S          [integer levels]
```

For q=7, m=3: levels 5/8, −3/8 for v and **+5, −3** for w, multiplicities 150 / 250.

### 1.2 Theorem 1.1 (restatement, not relaxation) — PROVED

`A x = m·1 ⟺ x − (m/(q+1))·1 ∈ ker A = E_{−(q+1)}`. This is Theorem A of PROOF.md
transcribed to general q (proof: `A((m/(q+1))1) = m·1` and `ker A = E_{−(q+1)}`).
Consequence: the phrase "m-ovoids ↔ two-level vectors in the (−(q+1))-eigenspace" is an
**identity of solution sets**, not an approximation. There is no relaxation gap to exploit.

### 1.3 Theorem 1.2 (level quantization) — PROVED

Let `0 ≠ w ∈ ker A ⊂ R^n` take **exactly two** values λ ≠ μ. Then

1. `j_L := #{p ∈ L : w_p = λ}` is **independent of L** and equals `k = −μ(q+1)/(λ−μ)`;
2. k is a cardinality, hence an integer, and 1 ≤ k ≤ q (k=0 or k=q+1 would make w constant);
3. so the λ-level set is a **k-ovoid**, the μ-level set is its complement (a (q+1−k)-ovoid),
   and the multiplicities are forced to `(k(q²+1), (q+1−k)(q²+1))`;
4. in particular `λ/μ = −(q+1−k)/k`.

*Proof.* For each line L, `0 = Σ_{p∈L} w_p = λ j_L + μ(q+1−j_L)`, so `(λ−μ) j_L = −μ(q+1)`.
If k ∈ {0,q+1} then every line is monochromatic, and since the lines cover every pair of
points, w is constant — contradiction. Multiplicities follow by double counting:
`|S|(q+1) = n·k`. ∎

**Converse** (also PROVED): a k-ovoid S gives `w = (q+1−k)1_S − k 1_{S^c} ∈ ker A`, two-level.
So the two-level vectors of `ker A` are *exactly* the ovoid forms, scaled.

**Answer to the question "does the two-level system over Q have non-0/1 solutions?": No.**
Not a single one — the two-level condition is *equivalent* to an ovoid condition, with the
level ratio and the multiplicities both rigid. The only slack left is the choice of k, i.e.
another instance of the same problem. For m = 3, q = 7 (levels 5/8, −3/8, multiplicities
150/250) the two-level system **is** the 3-ovoid problem, exactly.

### 1.4 Theorem 1.3 (the local data is m-isomorphic) — PROVED + VERIFIED

Let S be an m-ovoid and `{S, S^c}` the induced 2-partition of Γ.

1. **(regularity)** every p ∈ S has exactly `(q+1)(m−1)` neighbours in S; every p ∉ S has
   exactly `(q+1)m` neighbours in S.
   *Proof:* `Adj v = −(q+1)v`; for p ∈ S, `Σ_{p′~p} v_{p′} = r(1−m/(q+1)) + (q(q+1)−r)(−m/(q+1))`
   `= r − qm`, and this equals `−(q+1)(1−m/(q+1)) = m−(q+1)`, so `r = (q+1)(m−1)`; same for p ∉ S. ∎
2. **(equitable partition)** `{S,S^c}` is equitable with quotient matrix
   ```
   Q_m = [ (q+1)(m−1)      (q+1)(q+1−m) ]
         [ (q+1)m          (q+1)(q−m)    ]
   tr Q_m = q²−1 ,   det Q_m = −q(q+1)² ,   spec Q_m = { q(q+1), −(q+1) }   — for EVERY m.
   ```
   Moreover `Q_m = P_m · diag(q(q+1), −(q+1)) · P_m^{−1}` with `P_m = [[1, q+1−m],[1, −m]]`,
   `det P_m = −(q+1)` **independent of m**: the quotient is the *same linear map* for every
   m, only the basis changes. The `−(q+1)`-eigenvector of `Q_m` is `(q+1−m, −m)` = w.
3. **(norm identity)** `‖v‖² = m(q+1−m)(q²+1)/(q+1)`, `‖w‖² = m(q+1−m)·n`. Both are
   automatically integers/consistent for every integer m; positivity for 0<m<q+1 is
   automatic ⇒ **no integrality constraint on m**.
4. **(design counts)** `e(S) = n·C(m,2)`, `t(S) = n·C(m,3)` (every triangle of W(3,q) lies on
   a line, since 3 pairwise isotropic points would span a totally isotropic 3-space, and the
   Witt index of a symplectic 4-space is 2). Both are exact identities in (q,m), always
   integral ⇒ no constraint.
5. **(Seidel / two-graph)** `Σ = J − I − 2Adj` has spectrum
   `(n−1−2q(q+1))¹, (1−2q)^{q(q+1)²/2}, (2q+1)^{q(q²+1)/2}`; v is a `(2q+1)`-eigenvector of Σ,
   and switching w.r.t. S (`D = I−2P_S`) gives `Σ^S = DΣD` similar to Σ with
   `Σ^S (Dv) = (2q+1)(Dv)`. So the two-graph/equiangular-lines description is m-blind too.
   *Curiosity:* for `m = (q+1)/2` the levels are symmetric and `Dv` is **constant** — the
   switched two-graph is the trivial one. This happens at q=5, m=3 (where 3-ovoids exist)
   and at q=7, m=4 (where 4-ovoids exist). (`seidel_report.json`)

All of 1–5 are identities in (q,m) — verified symbolically over Q with sympy
(`identities.py`, output transcribed in §0) and numerically on explicit ovoids at q = 3, 5, 7
(`m2_q3.json`, `m3_q5.json`, the sibling's q=7 2-ovoid `p1.txt`):

| ovoid | size | levels of v | regular inside/outside | e(S) | ‖v‖² |
|---|---|---|---|---|---|
| q=3, m=2 | 20 ✓ | ±1/2 ✓ | 4 / 8 ✓ | 40 ✓ | 10 ✓ |
| q=5, m=3 | 78 ✓ | ±1/2 ✓ | 12 / 18 ✓ | 468 ✓ | 39 ✓ |
| q=7, m=2 | 100 ✓ | 3/4, −1/4 ✓ | 8 / 16 ✓ | 400 ✓ | 75 ✓ |

**Conclusion (the m-blindness ledger).** Every quantity in the two-level package — rank,
spectrum, LP value, equitable-partition quotient and its spectrum, Seidel class, norms,
edge/triangle counts, F_p ranks (§2) — is *the same function of (q,m) for every m*, and every
identity it satisfies holds for all m. Therefore no argument built from this package can
separate m = 3 from m = 2 or 4. This is exactly the ghost theorem (K1516), now extended to
the equitable-partition/two-graph level: **even the "local structure" of an m-ovoid is
m-independent.**

---

## 2. The one arithmetic lever left: the integer column lattice — and its failure

The ghost theorem covers `Q`, `R`, `F_p`-linear algebra, LP and spectra. It does *not*
literally cover the **integer column lattice** `L := A·Z^n ⊂ Z^n`. That is a genuinely
different object: `m·1 ∈ L` is a lattice-membership question, not a field question.
This section settles it.

### Lemma L (odd m needs 1 ∈ L) — PROVED

If an odd m-ovoid exists and a 2-ovoid exists, then `1 ∈ L`.
*Proof.* `m·1 = A 1_S`, `2·1 = A 1_T`, m odd ⇒ `1 = m·1 − ((m−1)/2)(2·1) ∈ L`. ∎
(q = 3,5,7 all have 2-ovoids — for q=7 explicitly in `partition_2ovoids.txt`, for q=3 and q=5
verified here by search; and BLP Cor. 5.2 gives them for all odd q.)

So: **if `1 ∉ L`, then W(3,q) has no odd m-ovoid at all — no ovoid, no 3-ovoid, no 5-ovoid,
no 7-ovoid.** This is the sharpest possible integrality obstruction, and it is *q-sensitive*
by construction.

### Lemma P (mod-p certificate) — PROVED

If for some prime p there is `y ∈ Z^n` with `yᵀA ≡ 0 (mod p)` and `y·1 ≢ 0 (mod p)`, then
`1 ∉ L`. Equivalently: `1 ∉ colspace_{F_p}(A)`.
*Proof.* `y·(Ax) = 0` for every `x ∈ Z^n`, yet `y·1 ≠ 0`. ∎

### 2.1 Theorem 2.1 (integral blindness) — PROVED

Let `ρ = rank_Q A` and let `r` be the order of the class `[1] ∈ Z^n/L` (finite, because
`(q+1)·1 = A·1 ∈ L`). If `rank_{F_p} A = ρ` for **every** prime `p | (q+1)`, then `r = 1`,
i.e. **`1 ∈ L`; hence `m·1 ∈ L` for every integer m.**

*Proof.* `r | (q+1)`. If `r > 1`, pick `p | r`; then `p | (q+1)` and `Z^n/L` has p-torsion,
so the Smith normal form of A has an invariant factor divisible by p, so
`rank_{F_p} A < ρ` — contradiction. Hence r = 1. ∎

**The computed hypothesis.** `rank_{F_p} A = rank_Q A` for **all** p ≤ 71 at q = 3, 5, 7
(`lattice_report.json`; exact integer elimination, and `1 ∈ colspace_{F_p}(A)` for every
such p — so Lemma P never fires either). In particular the primes dividing q+1 are covered:

| q | q+1 | primes p \| (q+1) | rank_{F_p} A | ρ | 1 ∈ L ? |
|---|---|---|---|---|---|
| 3 | 4 | 2 | 25 | 25 | **yes** |
| 5 | 6 | 2, 3 | 91, 91 | 91 | **yes** |
| 7 | 8 | 2 | 225 | 225 | **yes** |

So at q = 7: `1 ∈ L`, and therefore `3·1 ∈ L`: **there is an integer vector x ∈ Z^400 with
A x = 3·1.** The 3-ovoid condition is a 0/1 condition on top of a lattice condition that is
already satisfiable. No integrality, parity, congruence or Smith-normal-form argument can
exclude m = 3, because the lattice point exists.

Note the structural reason: q+1 = 8 is a 2-power, and the only prime that could obstruct is
2 — where the incidence matrix has full rank. (In general: **the torsion of coker A is
coprime to q+1**, empirically; that is precisely the statement that the integer relaxation is
m-blind.)

**Independent check at q=3 (VERIFIED).** `intsol1_q3.json` is an explicit
`x ∈ Z^40`, entries in [−3,4], with **all 40 line sums exactly 1** — even though W(3,3) has
*no* ovoid (exhaustive search, `q3_ovoid.py`, 530 nodes, 0 solutions). `3x` has all line sums
3. This is the purest demonstration: *the integral relaxation is feasible in a case where the
0/1 problem is infeasible*, so integrality carries strictly less information than the 0/1
condition — and at q=7 the same lattice feasibility holds.

**TESTED (honest negative).** A direct min-conflicts search for an integer `x` with
`A x = 1` at q=7 did **not** find one (two runs, ranges [−3,4] and [−4,5], 150 s + 260 s,
best F = 8 and F = 48; `intsol_q7.log`, `intsol_q7_b.log`). Existence is nevertheless
**PROVED** by Theorem 2.1 — the failure is a search failure, and interestingly the plateau
value F = 8 is the same one the 0/1 m=3 search hits (PROOF.md §5). An explicit q=7 witness
would be nice; it is not needed for the argument.

### 2.2 The sharpness test — PROVED criterion, and the lattice fails it

Any property P that is (i) necessary for the existence of a 3-ovoid in W(3,q) and (ii) a
function of the incidence matrix and its lattice, must satisfy:

```
P(q=5, m=3) = TRUE     (3-ovoids exist at q=5: 605 800 000 of them, and we exhibit one)
P(q=7, m=3) = FALSE    (the claim to be proved)
```

i.e. it must **differ between q=5 and q=7**. The membership `1 ∈ L` is TRUE at q = 3, 5 **and**
7 (Theorem 2.1) — at q=3 where no 3-ovoid exists, and at q=5 where they do. So the strongest
integrality invariant available is *constant across both sides of the truth*, and therefore
cannot be the obstruction. This is the same test K1516 §6 proposed for `m=0` (reproduce Thas);
the q=3/q=5 pair is its m=3 analogue.

**Conclusion.** The integrality/parity route is **FAILED** — not for lack of computing power,
but because the lattice condition is provably satisfied for every m at q = 3, 5, 7.

---

## 3. Task 2: the exact small-q picture

| q | n | 3-ovoid? | how settled | two-level data |
|---|---|---|---|---|
| 3 | 40 | **no** | PROVED via complementation (a 3-ovoid = 30 points ⇒ complement is a 10-point ovoid; Thas). Also VERIFIED exhaustively: no ovoid (`q3_ovoid.py`). | v-levels 1/4, −3/4; w-levels 1, −3; no 0/1 solution; but `1 ∈ L` and an explicit integer solution of `A x = 1` exists |
| 5 | 156 | **yes** | K1515/K1476 census (605 800 000); **independently re-found here** in 80 min-conflicts iterations and verified (`m3_q5.json`) | levels ±1/2, 78/78, regular 12/18, e(S)=468, ‖v‖²=39 — all exact |
| 7 | 400 | **open** | PROOF.md §5 (≈10⁹ flips, best F=8); this dir: the two-level and lattice relaxations are both *feasible*, so they give no information | w-levels 5, −3, multiplicities 150/250; every identity of §1.4 holds for m=3 exactly as for m=2 |

**Task 2's question, answered precisely.** "Does the two-level equation system over Q (or over
F₂, F₃) have solutions that are not 0/1?"
* **Over Q and R: no** — Theorem 1.2. Every two-level vector of `ker A` is the ovoid form of a
  genuine k-ovoid; the levels and multiplicities are rigid. There is nothing to exclude.
* **Over F₂, F₃:** the F_p solution space of `A x = m·1` is exactly the reduction of the
  rational one (rank equality, verified for p ≤ 71), so it is huge (p^175 at q=7) and contains
  mostly non-0/1 vectors — but it is *the same* at q=3, 5, 7, so it cannot be q-sensitive.
  `1 ∈ colspace_{F_p}(A)` for every tested p and every m, so no mod-p certificate exists
  (Lemma P never fires).
* **Integrality/parity: no** — Theorem 2.1 (`1 ∈ L`), plus the sharpness test of §2.2.

---

## 4. Why the eigenspace approach fails, and what would be needed

**The precise failure.** The two-level-eigenspace reformulation is not a relaxation but an
*identity* (Thm 1.1), and the two-level condition is so rigid that it *forces* the ovoid
structure (Thm 1.2). So this route has **zero slack**: any statement equivalent to
"A x = m·1 + x two-level" is equivalent to "x is an m-ovoid indicator". Nothing is gained by
moving the problem into `E_{−(q+1)}`; the 175-dimensional eigenspace is big, but the two-level
slice of it is exactly the ovoid set. Extending the analysis to the integer lattice does not
help either: the lattice point exists for every m (Thm 2.1), and the invariant is provably
constant across q=3/q=5/q=7, i.e. across both sides of the truth.

**What extra structure would be needed.** A successful obstruction must use data that the
incidence matrix does not carry. Concretely:

1. **The polarity / quadratic form.** Thas's no-ovoid theorem for odd q is *not* an incidence
   statement: it uses the symplectic polarity (the q+1 lines through p ∈ O all lie in the
   plane p^⊥, and the polarity involution organises them). The polarity is a *correlation* —
   extra data on top of the point–line incidence, invisible to A (A sees only which pairs are
   collinear). Any parity-sensitive argument must live here. Equivalently: a *quadratic form*
   refining the symplectic one, with its Arf invariant / type, which is exactly what changes
   between char 2 (ovoids exist) and odd char (they do not).
2. **A genuinely nonlinear 0/1 invariant.** By Thm 1.2 there is no *linear* or *two-level*
   slack, so the invariant must be a nonlinear function of the 0/1 solution set — e.g. a
   character sum `Σ_{x ∈ {0,1}^n, Ax=m1} χ(…)`, or the class of the 0/1 solution set inside the
   lattice coset `(m/(q+1))1 + ker A`. Note that "count solutions mod p" is not itself a proof
   strategy (the count is the hard object), but a *closed-form* evaluation of such a sum would be.
3. **The known constructions point the same way.** The q=5 3-ovoids (605 800 000 of them) come
   from the Cossidente–Penttila-type construction, which uses a subfield/quadratic structure of
   W(3,5); a q=7 obstruction should be the *non-existence* of the analogous quadratic refinement
   — again polarity data, not incidence data.

**Calibration any future candidate must pass (cheap and brutal):**
```
P(q=3, m=3) = FALSE ,  P(q=5, m=3) = TRUE ,  P(q=7, m=3) = FALSE   (if 3-ovoids do not exist)
P(even q, m=1) = TRUE (ovoids exist) ,   P(odd q, m=1) = FALSE     (Thas)
```
Every invariant computed in this dir — rank, F_p rank, LP value, spectrum, equitable quotient,
Seidel class, lattice membership `1 ∈ L` — is constant on {q=3, q=5, q=7} and therefore fails
this calibration. That is the honest summary of the route.

---

## 5. Files / reproduction

| file | content | label |
|---|---|---|
| `w3q.py` | independent coordinate model of W(3,q); `python w3q.py` prints the parameters | VERIFIED |
| `lattice_test.py` → `lattice_report.json` | rank_{F_p} A and `1 ∈ colspace_{F_p}(A)` for p ≤ 71, q = 3,5,7 | VERIFIED |
| `twolevel.py` | `spectrum` / `find` (0/1 m-ovoid search) / `intsol` (integer search) / `check` (two-level identities) | VERIFIED |
| `identities.py` | sympy: all §1.4 identities as identities in (q,m); `Q_m` similarity, m-free trace/det | VERIFIED |
| `seidel_check.py` → `seidel_report.json` | Seidel spectrum, `(2q+1)`-eigenvector, switching invariance | VERIFIED |
| `q3_ovoid.py` | exhaustive: W(3,3) has no ovoid ⇒ no 3-ovoid | VERIFIED |
| `spectrum_report.json` | spectra / ranks / dim ker at q=3,5,7 | VERIFIED |
| `m2_q3.json`, `m3_q5.json` | explicit 2-ovoid of W(3,3) (20 pts), explicit **3-ovoid of W(3,5)** (78 pts) | VERIFIED |
| `intsol1_q3.json` | integer x ∈ Z^40 with all 40 line sums = 1 (no ovoid exists at q=3!) | VERIFIED |
| `intsol_q7.log`, `intsol_q7_b.log` | honest failed heuristic searches for the q=7 integer witness | TESTED |
| `PROOF4.md` | this file | — |

Reproduce: `python w3q.py` · `python lattice_test.py` · `python twolevel.py spectrum` ·
`python twolevel.py find 3 5 120` · `python q3_ovoid.py 3` · `python identities.py` ·
`python seidel_check.py`. No third-party deps beyond numpy/sympy.

---

## 6. Bottom line

* **PROVED**: the two-level-eigenspace picture is an exact restatement of the m-ovoid problem
  (Thm 1.1), it is *rigid* — every two-level vector of the eigenspace is an ovoid form
  (Thm 1.2) — and its entire local data is m-independent (Thm 1.3). The integer relaxation is
  feasible for **every** m (Thm 2.1), with q+1 = 8 a 2-power and full F₂ rank killing the only
  possible obstruction.
* **VERIFIED**: all of the above numerically at q = 3, 5, 7, including an explicit 3-ovoid of
  W(3,5) with every identity exact, and an explicit integer solution of `A x = 1` at q=3 where
  no ovoid exists.
* **FAILED**: the two-level/eigenspace route and the integrality/parity route. Both are blind,
  provably, and both fail the q=3/q=5 sharpness calibration.
* **OPEN**: whether W(3,7) has a 3-ovoid. What is now excluded is a whole family of arguments:
  anything that factors through the incidence matrix `A` — over Q, over R, over F_p, over the
  integer lattice, and through the equitable-partition/two-graph local structure — cannot
  decide it. The remaining lever is the **polarity/quadratic-form** structure.
