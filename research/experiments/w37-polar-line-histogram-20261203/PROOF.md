# PROOF — the polar-pair theorem for m-ovoids of W(3,q)

Session 2026-12-03. Directory `research/experiments/w37-polar-line-histogram-20261203/`.

Status labels: **PROVED** = proof written below. **VERIFIED** = exact machine check on explicit
witnesses (`scripts/verify_polar_pair.py`, output `output/verify_polar_pair.json`).
**NOT PROVED** = true on every witness, no proof in hand.

---

## 0. Headline

**Theorem PP (PROVED + VERIFIED).** Let `q` be arbitrary, `S` an `m`-ovoid of `W(3,q)`, and let
`L` be a **non-isotropic** ("polar") line of `PG(3,q)`. Then

```
        |S ∩ L| + |S ∩ L^⊥| = 2m .
```

The hypothesis is used only on the `q+1` *totally isotropic* lines through each point; `L` and
`L^⊥` themselves are polar and their intersection with `S` is a priori unconstrained.

Consequences:

1. **(PROVED)** With `n_j := #{polar lines L : |S ∩ L| = j}` one has `n_j = n_{2m−j}`, in
   particular `n_j = 0` for `j > 2m`: **no polar line carries more than `2m` points of an
   `m`-ovoid.** This supplies the missing proof of the symmetry that `PROOF9` (`independent_m3_
   integrality/PROOF9.md`, Thm Q) asserted on the strength of 8 witnesses, and of the vanishing
   `n_7 = n_8 = 0` at `(q,m) = (7,3)`.
2. **(PROVED)** If `2m > q+1` then every polar line carries at least `2m − (q+1)` points of `S`.
   At `(q,m) = (5,4)` this forces `n_0 = n_1 = 0`; the stored witness has exactly that
   (`n = (0,0,94,144,174,144,94)`).
3. **(PROVED, calibration)** At `m = 1` the theorem gives `|S ∩ L| ≤ 2` for every polar line;
   together with `|S ∩ L| = 1` on every isotropic line this says **an ovoid of `W(3,q)` is a cap**
   — the key first step of Thas's no-ovoid theorem. So the argument passes the calibration test
   that `K1520` §6 prescribes for candidate polarity arguments ("first reproduce Thas at `m=0`").
4. **(PROVED)** The complement map `m ↦ q+1−m` is consistent: `2(q+1−m) = 2(q+1) − 2m` and
   `(q+1−|S∩L|) + (q+1−|S∩L^⊥|) = 2(q+1−m)`.
5. **(PROVED)** *Fibre regularity.* Fix a polar pair `(L, L^⊥)` and put `j = |S ∩ L|`,
   `j' = |S ∩ L^⊥| = 2m − j`. For `a ∈ L` let `μ_a` be the number of points of `S` in the
   "mixed part" `Π_a ∖ (P(L) ∪ P(L^⊥))` of the plane `Π_a = a^⊥` (see §2). Then
   ```
        μ_a = (q+1)(m − [a ∈ S]) − j'          for every a ∈ P(L) .
   ```
   So the mixed part of `S` is *equally distributed* over the `q+1` fibres, and its row sums take
   only the two values `(q+1)(m−1) − j'` and `(q+1)m − j'`.
6. **Not obtained.** The theorem does **not** decide BLP Q9.1. At `(q,m) = (7,3)` it gives
   `n_j = n_{6−j}` (`n_7 = n_8 = 0`) and leaves, together with the two independent moment
   relations, a non-empty family of integer profiles (`output/target_profile.json`:
   `2(n_0+n_1+n_2) + n_3 = 2450`, `9n_0 + 4n_1 + n_2 = 2625`, 55,089 non-negative integer
   solutions). This is the same degeneration that `K1521` records, so the polar-pair theorem is
   *not* enough to exclude `m=3`; its value is that it is a new **nonlinear, per-line** constraint
   (usable as a pruning rule in an exact search) and that it proves a previously empirical
   symmetry.

---

## 1. Setup and notation

`V = F_q^4` with a fixed nondegenerate alternating form `ω`. Points of `PG(3,q)` are the
1-dimensional subspaces; every point is "isotropic" for an alternating form, so the point set of
`W(3,q)` is all of `PG(3,q)` and `v = (q+1)(q²+1)`.

A 2-dimensional subspace `U` is either **totally isotropic** (`ω|_U = 0`) or **nondegenerate**
(`ω|_U` nondegenerate — an alternating form on a 2-space is either `0` or nondegenerate, so there
is no third case; equivalently `U ∩ U^⊥ = 0`). We write

* *isotropic line* for `P(U)` with `U` totally isotropic — these are exactly the lines of `W(3,q)`;
  there are `(q+1)(q²+1)` of them, each point lies on `q+1`;
* *polar line* for `P(U)` with `U` nondegenerate; there are `(q²+1)(q²+q+1) − (q+1)(q²+1)`
  of them (`2450` at `q=7`, `650` at `q=5`), each point lies on `q²`.

`m`-ovoid: `|S ∩ L| = m` for every **isotropic** line `L`. Then `|S| = m(q²+1)`
(double counting point–line incidences: `|S|(q+1) = m·(q+1)(q²+1)`).

For a point `x = P(⟨x⟩)` we write `x^⊥ := P(⟨x⟩^⊥)`, a plane, and `x ∈ x^⊥`.

## 2. Two elementary counts

**(2a) Planes.** The `q+1` isotropic lines through a point `x` are pairwise meeting only in `x`,
and their union is `x^⊥` (a plane has `q²+q+1 = 1 + (q+1)q` points). Hence

```
        |S ∩ x^⊥| = (q+1)·m − q·[x ∈ S] .                                           (2.1)
```

**(2b) Fibres of a polar pair.** Let `L = P(U)` be polar. Then `U^⊥` is 2-dimensional and
nondegenerate, `V = U ⊕ U^⊥` (orthogonality, equal dimensions), and `P(U) ∩ P(U^⊥) = ∅`.
For `a ∈ P(U) ⊂ U` put

```
        Π_a := P(⟨a⟩ ⊕ U^⊥)        (a plane, dim ⟨a⟩ + dim U^⊥ = 3).
```

`Π_a^⊥ = {v : ω(v,a) = 0} ∩ {v : ω(v,U^⊥) = 0} = (a^⊥ ∩ U) ⊕ 0 = ⟨a⟩`, because `U` is 2-dimensional
nondegenerate and `a^⊥ ∩ U = ⟨a⟩` there. So

```
        Π_a = a^⊥ ,                                                                    (2.2)
```

i.e. the `q+1` planes `Π_a` are exactly the polar planes of the points of `L`, and
`Π_a ∩ Π_{a'} = P(U^⊥)` for `a ≠ a'`.

The points of `Π_a` split into three classes: `⟨a⟩` (1 point), `P(U^⊥)` (`q+1` points), and the
**mixed** points `P(⟨a + w⟩)`, `w ∈ U^⊥ ∖ 0` (`q² − 1` points). Every point of `PG(3,q)` outside
`P(U) ∪ P(U^⊥)` is `P(⟨u + w⟩)` with `u ∈ U ∖ 0`, `w ∈ U^⊥ ∖ 0`, and belongs to exactly one `Π_a`,
namely `a = ⟨u⟩`. Therefore, writing `μ_a` for the number of mixed points of `S` inside `Π_a`,

```
        Σ_{a ∈ P(U)} μ_a = |S| − |S ∩ L| − |S ∩ L^⊥| = |S| − j − j' .                  (2.3)
```

## 3. Proof of Theorem PP

Combining (2.1) with (2.2): for `a ∈ P(L)`,

```
        |S ∩ Π_a| = (q+1)m − q[a ∈ S] .
```

Splitting `Π_a` into its three classes:

```
        (q+1)m − q[a ∈ S] = [a ∈ S] + j' + μ_a ,
        μ_a = (q+1)(m − [a ∈ S]) − j' .                                              (3.1)
```

Summing (3.1) over the `q+1` points `a ∈ P(L)` and using (2.3):

```
        |S| − j − j' = Σ_a μ_a = (q+1)·( (q+1)m − j ) − (q+1) j' .
```

With `|S| = m(q²+1)` and `(q+1)² − (q²+1) = 2q`:

```
        m(q²+1) − j − j' = m(q+1)² − (q+1)(j + j')
        (q+1)(j+j') − (j+j') = m(q+1)² − m(q²+1) = 2qm
        q (j + j') = 2 q m
        j + j' = 2m .                                                              ∎
```

Nothing else about `S` is used: the hypothesis enters only through (2.1), i.e. through the
`m`-ovoid property on the isotropic lines through each point.

## 4. What was verified, and how

`scripts/verify_polar_pair.py` rebuilds `W(3,q)` from scratch (`scripts/w37geom.py`: canonical
vectors in lexicographic order — the same point numbering as
`w37-k53-20261202/independent_audit101/geom.py`, so stored witnesses replay unchanged), forms the
`q^2(q²+1)/2` unordered polar pairs `{L, L^⊥}`, and checks, for every stored witness:

| q | m | \|S\| | isotropic check | `|S∩L|+|S∩L^⊥|` | `n_j` | symmetry | max j |
|---|---|---|---|---|---|---|---|
| 7 | 2 | 100 | all lines = 2 | 4 (1225 pairs) | 388,548,578,548,388 | `j ↔ 4−j` | 4 |
| 5 | 2 | 52 | all lines = 2 | 4 (325 pairs) | 88,168,138,168,88 | `j ↔ 4−j` | 4 |
| 5 | 3 | 78 | all lines = 3 | 6 (325 pairs) | 9,90,144,164,144,90,9 | `j ↔ 6−j` | 6 |
| 5 | 4 | 104 | all lines = 4 | 8 (325 pairs) | 0,0,94,144,174,144,94 | (out of range) | 6 |

Witness sources: `q=7, m=2` from `w37-k53-20261202/independent_audit101/audit_movoid_q7_m2_
verified.json`; `q=5, m=2,3,4` from `.../audit_movoid_q5.json`. Geometry invariants reproduced:
`(q+1)(q²+1)` points, `(q+1)(q²+1)` isotropic lines (`q+1` per point), `2450` polar lines at `q=7`
and `650` at `q=5`, `q²` polar lines per point.

The `(q,m) = (5,4)` row is the sharpest test of statement 2: `2m = 8 > q+1 = 6`, and the theorem
correctly predicts `n_0 = n_1 = 0` *without* using any property of polar lines.

Two closed forms were also checked numerically against every witness (they are implied by the
definition, not by Theorem PP):
`Σ_j n_j = #polar lines`, `Σ_j j n_j = |S| q²`, `Σ_j C(j,2) n_j = |S|(|S| − 1 − (q+1)(m−1))/2`.

## 5. Honest limits

* Theorem PP is a **necessary** condition. It does not decide existence or non-existence of a
  3-ovoid of `W(3,7)`; after it, the polar-line profile of a hypothetical 3-ovoid is still a
  one-parameter family (`output/target_profile.json`).
* The theorem is polarity-visible only in the weak sense that its *hypothesis* names polar lines;
  the proof itself is a double count of the same incidence data the collinearity graph carries
  (planes `x^⊥` are determined by the graph). So it does not contradict `K1520`'s claim that all
  *linear/LP/spectral/SNF* arguments are blind: this is a nonlinear per-line identity, not a
  linear relaxation, but it is still a counting identity.
* Statements marked PROVED above are proofs; the machine verification is redundant evidence, not a
  proof.
