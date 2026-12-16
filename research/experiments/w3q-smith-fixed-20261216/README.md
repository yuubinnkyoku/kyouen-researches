# Round 115 — the geometric fixed set of a cap complex is again a cap complex

Round 114 measured the critical group of the collinearity graph, a graph invariant no
homotopy type sees. This round goes to the other side of the same coin: it measures what a
*group action* leaves fixed, not in the chain complex but **in the space**.

The corpus's `C^G` (K2112–K2119) is the *invariant chain complex*: free on the orbits whose
stabiliser acts by even permutations, with `rank H_k(C^G) = ` the multiplicity of the trivial
representation (K2112). It is not the fixed point set of the action on `|Δ|`, and the
difference is not cosmetic — see §5.

The observation the corpus has never used is that the fixed point set of a cap complex has a
name in the same language: **it is the cap complex of the orbit space.** Everything in the
round follows from that.

## 1. The construction

`Δ` is the complex of caps, a flag complex on the points. Let a finite group `G` act
simplicially (a collineation group always does).

**Claim.** `|Δ|^G` is the simplicial complex whose simplices are the sets `S` of `G`-orbits
of points with `∪S` a cap.

*Proof.* A point of `|Δ|` lies in the interior of a unique simplex `σ`. If that point is
fixed by `G`, then `gσ = σ` for every `g` (the interior is invariant), and in barycentric
coordinates the coordinates are constant on the orbits of `G` acting on `σ`. So the fixed
points inside `|σ|` form the simplex on the orbits of `σ`, of dimension `#orbits(σ) − 1`, and
every such point is fixed. If `σ, τ` are invariant, `σ ∩ τ` is invariant with orbit set the
intersection of the orbit sets, so the cells glue along faces, and a set `S` of orbits
appears exactly when `∪S` is a simplex. Two invariant simplices with the same orbit set give
the same point set, which is why the simplices of `|Δ|^G` are sets of orbits and not
invariant simplices. ∎

Consequences used below:

* `|Δ|^G` is again a flag complex — the clique complex of the graph on the *cap orbits*
  where `O ~ O'` iff `O ∪ O'` is a cap;
* an orbit is a vertex exactly when **it is itself a cap**, so an orbit of size > 1 can
  contribute a fixed point that is not a point of the quadrangle;
* `dim |Δ|^G ≤ α − 1`, since a cap of orbits has at most `α` points, and
  `dim |Δ| = α − 1`.

The engine computes exactly this: `orbit_graph` keeps the orbits that are caps and joins
compatible pairs, and `all_cliques` enumerates the cells. The tests check the rule against a
from-scratch reimplementation on a non-flag complex (the octahedron) whose fixed sets can be
written down: a reflection gives the equator 4-cycle, a 3-fold rotation gives two poles.

## 2. The corpus's `psi` is the Euler characteristic of the fixed set

`signed_orbit_sum` (rounds 81–83) sums `(−1)^#orbits` over the invariant caps, and
`psi = −F`. The invariant caps are in bijection with the cells of `|Δ|^g`, with
`dim = #orbits − 1`, and the empty cap contributes `1`. Hence

    psi(g) = chi(|Δ|^g) − 1        (checked on every element row: `psi + 1 = chi`)

So the quantity the corpus has been calling a Hopf-trace-like signed sum — the thing K2100
uses to read characters off fixed simplices — is a **topological Euler characteristic**. That
is what makes the next paragraph a theorem rather than a numerical coincidence.

## 3. Lefschetz makes it a mod-`p` gate on `chi(Δ)`

For `g` of `p`-power order the eigenvalues of `g` on `H_k(Δ;Q)` are `p`-power roots of unity,
and `tr(g|H_k)` is a rational integer, so

    tr(g|H_k) = rank H_k  (mod p),

because `tr − rank` is a sum of `(ζ − 1)`, each divisible by `(1 − ζ)`, and
`(1 − ζ) ∩ Z = (p)` — the cyclotomic extension is totally ramified at `p`, so
`Z[ζ]/(1 − ζ) = F_p`. The Hopf trace formula for a simplicial map says
`L(g) = Σ` over invariant caps of `(−1)^(|σ|−1) sgn(g|σ)`, and
`sgn(g|σ) = (−1)^(|σ| − #orbits)`, so the two signs cancel:

    L(g) = Σ over invariant caps of (−1)^(#orbits − 1) = chi(|Δ|^g).

Therefore, for `|g|` a power of `p`,

    chi(|Δ|^g)  ==  chi(Δ)  (mod p).

Both sides are computed by completely different code paths and the right side needs the whole
cap complex (102,125 faces on `H(3,4)`), while the left side is a complex of at most 30
vertices. This is the round's gate. Round 114 gated the published homology of `Δ` by an
independent *algebraic* computation; this gates the published **Euler characteristics** by a
*topological* one, and it is the first such check that does not rerun the boundary matrices.

## 4. The measured table

67 rows: 4 identity rows (the whole complex), 4 full-group rows (empty), 47 element-class
rows (one per conjugacy class of elements of prime-power order) and 12 Sylow rows. `chi(Δ)`
is the published value; every element row satisfies the congruence for its own prime.

| board | p | order | fixed | orbits | cap orbits | dim | chi(fixed) | chi mod p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| doily | 2 | 2 | 7 | 11 | 11 | 3 | -1 | 1 |
| doily | 2 | 2 | 3 | 9 | 3 | 0 | 3 | 1 |
| doily | 2 | 2 | 3 | 9 | 7 | 2 | -1 | 1 |
| doily | 2 | 4 | 1 | 5 | 1 | 0 | 1 | 1 |
| doily | 2 | 4 | 1 | 5 | 3 | 1 | 1 | 1 |
| doily | 3 | 3 | 3 | 7 | 7 | 2 | 2 | 2 |
| doily | 3 | 3 | 0 | 5 | 2 | 0 | 2 | 2 |
| doily | 5 | 5 | 0 | 3 | 1 | 0 | 1 | 1 |
| GQ(2,4) | 2 | 2 | 15 | 21 | 21 | 4 | -13 | 1 |
| GQ(2,4) | 2 | 2 | 7 | 17 | 15 | 3 | 7 | 1 |
| GQ(2,4) | 2 | 2 | 3 | 15 | 3 | 0 | 3 | 1 |
| GQ(2,4) | 2 | 2 | 3 | 15 | 9 | 2 | -1 | 1 |
| GQ(2,4) | 2 | 4 | 5 | 11 | 9 | 2 | -3 | 1 |
| GQ(2,4) | 2 | 4 | 3 | 9 | 3 | 0 | 3 | 1 |
| GQ(2,4) | 2 | 4 | 1 | 9 | 1 | 0 | 1 | 1 |
| GQ(2,4) | 2 | 4 | 1 | 9 | 5 | 1 | 1 | 1 |
| GQ(2,4) | 2 | 8 | 1 | 5 | 1 | 0 | 1 | 1 |
| GQ(2,4) | 3 | 3 | 9 | 15 | 15 | 3 | 9 | 0 |
| GQ(2,4) | 3 | 3 | 0 | 9 | 0 | -1 | 0 | 0 |
| GQ(2,4) | 3 | 3 | 0 | 9 | 6 | 1 | 0 | 0 |
| GQ(2,4) | 3 | 9 | 0 | 3 | 0 | -1 | 0 | 0 |
| GQ(2,4) | 5 | 5 | 2 | 7 | 5 | 1 | 2 | 2 |
| W(3,3) | 2 | 2 | 8 | 24 | 8 | 3 | 2 | 0 |
| W(3,3) | 2 | 2 | 0 | 20 | 12 | 2 | -2 | 0 |
| W(3,3) | 2 | 4 | 4 | 14 | 6 | 3 | 2 | 0 |
| W(3,3) | 2 | 4 | 0 | 10 | 4 | 0 | 4 | 0 |
| W(3,3) | 3 | 3 | 13 | 22 | 22 | 4 | -14 | 1 |
| W(3,3) | 3 | 3 | 13 | 22 | 22 | 4 | -14 | 1 |
| W(3,3) | 3 | 3 | 4 | 16 | 10 | 2 | -2 | 1 |
| W(3,3) | 3 | 3 | 4 | 16 | 16 | 2 | -8 | 1 |
| W(3,3) | 3 | 9 | 1 | 8 | 4 | 0 | 4 | 1 |
| W(3,3) | 3 | 9 | 1 | 8 | 4 | 0 | 4 | 1 |
| W(3,3) | 5 | 5 | 0 | 8 | 4 | 0 | 4 | 4 |
| H(3,4) | 2 | 2 | 15 | 30 | 15 | 4 | 11 | 1 |
| H(3,4) | 2 | 2 | 13 | 29 | 29 | 5 | -51 | 1 |
| H(3,4) | 2 | 2 | 7 | 26 | 23 | 5 | -5 | 1 |
| H(3,4) | 2 | 2 | 5 | 25 | 13 | 2 | 5 | 1 |
| H(3,4) | 2 | 4 | 3 | 14 | 3 | 0 | 3 | 1 |
| H(3,4) | 2 | 4 | 3 | 14 | 7 | 1 | -5 | 1 |
| H(3,4) | 2 | 4 | 1 | 13 | 3 | 1 | 1 | 1 |
| H(3,4) | 2 | 4 | 1 | 15 | 9 | 2 | 1 | 1 |
| H(3,4) | 2 | 8 | 1 | 8 | 3 | 1 | 1 | 1 |
| H(3,4) | 3 | 3 | 9 | 21 | 21 | 8 | 5 | 2 |
| H(3,4) | 3 | 3 | 6 | 19 | 10 | 4 | 2 | 2 |
| H(3,4) | 3 | 3 | 3 | 17 | 17 | 4 | 8 | 2 |
| H(3,4) | 3 | 9 | 0 | 7 | 4 | 2 | 2 | 2 |
| H(3,4) | 5 | 5 | 0 | 9 | 5 | 0 | 5 | 0 |

Sylow rows (the subgroups the invariant side used):

| board | p | group order | fixed | cap orbits | chi(fixed) |
|---|---:|---:|---:|---:|---:|
| doily | 2 | 16 | 1 | 1 | 1 |
| doily | 3 | 9 | 0 | 2 | 2 |
| doily | 5 | 5 | 0 | 1 | 1 |
| GQ(2,4) | 2 | 128 | 1 | 1 | 1 |
| GQ(2,4) | 3 | 81 | 0 | 0 | 0 |
| GQ(2,4) | 5 | 5 | 2 | 5 | 2 |
| W(3,3) | 2 | 64 | 0 | 0 | 0 |
| W(3,3) | 3 | 81 | 1 | 1 | 1 |
| W(3,3) | 5 | 5 | 0 | 4 | 4 |
| H(3,4) | 2 | 128 | 1 | 1 | 1 |
| H(3,4) | 3 | 81 | 0 | 2 | 2 |
| H(3,4) | 5 | 5 | 0 | 5 | 5 |

Readings:

1. **The fixed set is not the cap complex of the fixed points.** `W(3,3)` under an involution
   with no fixed point has a 12-vertex fixed complex; `GQ(2,4)` under an order-3 element with
   no fixed point has a 6-vertex one; and `W(3,3)`'s Sylow 2 has an *empty* fixed complex
   with two orbits. Reading "fixed set" as "caps inside `Fix(g)`" is wrong in both
   directions.
2. **All four full groups have an empty fixed complex**, because they are transitive and a
   transitive orbit is not a cap. Meanwhile the invariant chain complex of the same action is
   large and carries torsion (K2113: `H_2(C^{PSp(4,3)}) = Z/3` on `Δ(W(3,3))`, `H_4` has
   `Z/30` and `Z/6` on `Δ(H(3,4))`). Same group, same complex, two different "fixed"
   objects: one is empty, the other has torsion. Both are correct; they answer different
   questions.
3. **The characteristic prime is the one that fixes most.** On every board the element class
   with the most fixed points has order equal to the characteristic: `doily` 2 (7 points),
   `GQ(2,4)` 2 (15), `W(3,3)` 3 (13), `H(3,4)` 2 (15). Non-characteristic primes fix few
   points or none, and the `p`-parts of the Sylow subgroups fix at most two points each.
4. **A Sylow subgroup is nearly invisible.** The geometric fixed complex of every Sylow in the
   table has at most 5 vertices and at most 4 edges, and two of them are empty. This is the
   opposite of the invariant side, where the Sylow rows are exactly where the torsion lives.
5. **`chi` is a class function, not a type function.** Conjugates give isomorphic complexes
   (verified), so `chi` is constant on conjugacy classes (verified over every class member);
   the orbit-size type is strictly coarser, and the artifact records four types where one type
   carries two different values (`doily` involutions with 3 fixed points: `−1` and `3`;
   `W(3,3)` order-3 with 4 fixed points: `−8` and `−2`; `GQ(2,4)` and `H(3,4)` likewise).

## 5. The geometries the fixed complexes are

* **`H(3,4)`, involution with 15 fixed points — the doily.** Its fixed complex has
  `f = (15, 60, 80, 30, 6)` and Betti `(1, 0, 10, 0, 0)`, which is `Δ` of the doily *and* the
  doily's published homology (K1900); the induced non-collinearity graph is `(15, 8, 4, 4)` and
  `graph_isomorphic` returns true against the doily's. So the fixed set is a symplectic
  subquadrangle `W(3,2) = GQ(2,2)` in `H(3,4)`, the fixed structure of a Baer involution: the
  involution class has size **36** here, which is the number of symplectic subquadrangles the
  literature gives for `H(3,4)`. So this row is a *gate* on the machinery, not a new result, and
  an external audit of this round is what pinned the name (the group here is `PGammaU(4,2)` of
  order 51,840 = 2·|PSU(4,2)| = 25,920·2, and the 15-point subquadrangles are the `W(3,q)`-type
  ones; note `|PGU(4,2)| = 8,640` because `GU(4,2) = SU(4,2)` has a kernel of order 3 on the
  projective points, so read the order from `PSU`).
* **`H(3,4)`, order 3 with 9 fixed points — a maximum cap.** The 9 fixed points are pairwise
  non-collinear (`is_cap` true, induced degree 0) and `α = 9`, so the fixed points are a
  maximum cap and the fixed complex contains a **9-simplex**; `dim = 8 = α − 1` attains the
  bound of §1.
* **`W(3,3)`, order 3 with 13 fixed points — a plane with a centre.** The induced collinearity
  degrees are `{12, 3}`: one point is collinear with all other twelve and the others with
  three, which is exactly a polar plane `c^⊥ ∋ c` with `c` the centre. `13 = q² + q + 1`.
* **`H(3,4)`, order 2 with 13 fixed points — a perp.** Degrees `{12, 4}`, and `|x^⊥| = 13 =
  1 + 12` with `s(t+1) = 12`: the fixed set is `x^⊥` for a point `x`, not a subquadrangle.
* **`H(3,4)`, order 5 — five points, no fixed point at all.** The fixed complex is 5 isolated
  vertices (no edges), i.e. five 5-orbits that are pairwise incompatible caps.

## 6. Gates

All 13 driver gates pass (67 rows, 57 s, exact integer arithmetic):

```
identity_chi_matches_published          chi(Δ) = 11, 27, -86, 365
identity_dimension_is_alpha_minus_one   dim Δ = 4, 5, 6, 8
psi_plus_one_equals_chi                 every element row
lefschetz_equals_chi                    brute-force signed sum == chi(|Δ|^g)
congruence_mod_p                        chi(|Δ|^g) == chi(Δ) mod p
congruence_on_every_class_member        every member of every class
class_uniform                           chi is a class function
dimension_bound                         dim |Δ|^g <= alpha - 1
orbit_sizes_are_p_powers                every orbit of a Sylow row
full_group_fixed_complex_empty          all four full groups
no_fixed_points_yet_nonempty            W(3,3) involutions, GQ(2,4) order 3, ...
sylow_fixed_points_at_most_two          all twelve Sylow rows
char_prime_has_most_fixed_points        all four boards
```

The three independent routes to `chi(|Δ|^g)` are: the cell f-vector of the orbit complex, the
corpus's `psi` DP on the quotient graph, and the brute-force signed Hopf sum over *every* cap
of `Δ`. They agree on every element row.

`test_fixedpoint.py` has 25 tests, including the octahedron toys (a non-flag complex, so the
generic rule is tested independently of the cap specialisation), the published Betti numbers of
`Δ` at `p = 2, 3, 5`, and the conjugacy-class structure.

`mutate.py` runs 16 mutants of the engine; all 16 are caught (`mutation.log`). Two of them
raised the round's own quality rather than confirming it, which is the point of the exercise:

* `orbits-use-first-element-only` **survived** the first pass: every test computed orbits of a
  *single* element, so restricting the union-find to `elements[:1]` changed nothing. The fix is
  `test_subgroup_orbits_use_every_element`, which pins the Sylow orbit types of the doily at
  `[8,4,2,1]`, `[9,3,3]`, `[5,5,5]`.
* `invariant-test-uses-first-point` **hung** instead of failing: `cycle_sign` walks whole orbits
  and toggles bits of the mask, so a non-invariant mask is re-entered forever. `cycle_sign` now
  raises on a non-invariant mask, and the mutant fails in 28 s instead of timing out at 200 s.

## 7. What is classical, and what is left

Classical, cited and not claimed: **the description of `|K|^G` as the complex of union-of-orbit
faces** — it is the standard barycentric-subdivision description of the fixed set of a simplicial
action (Bredon, *Compact Transformation Groups*, and it is folklore; §1 is the specialisation to
a flag complex); the Lefschetz fixed point theorem and the Hopf trace formula; the congruence
`chi(X^G) ≡ chi(X) mod p` for `p`-groups (P. Smith; proved as Theorem 7.x in A. Putman's Smith
theory notes); symplectic subquadrangles `W(3,q) ⊂ H(3,q²)` and Baer involutions (Payne–Thas,
*Finite Generalized Quadrangles*); and `Δ` being a flag complex (round 110).

What this round adds: the explicit identification of `|Δ|^G` as the cap complex of the orbit
space (§1) — classical in substance, but this is the form in which it is usable on a quadrangle,
and the corpus had no such statement; the
geometrisation of the corpus's `psi` as an Euler characteristic (§2); the use of the
congruence as an independent gate on `chi(Δ)` and the observation that neither `chi(|Δ|^g)`
nor `f_0(|Δ|^g)` is what an intuition based on `C^G` would predict (§4.1–4.4); and the table.

## 8. The two external audits

`brief.md` was sent to `opencode run` with `deepseek-v4.1-flash-free` and `muse-ember-1.1-free`;
the transcripts are `output/oc-deepseek.txt` and `output/oc-muse.txt`. Neither model produced a
final verdict inside its budget — recorded as such rather than as a review — but their traces did
two useful things:

* muse searched the literature and found that the 15-point fixed structure is a **symplectic**
  subquadrangle `W(3,2)`, fixed by a **Baer involution**, not an `H(3,q)`-type subgeometry, and
  that `H(3,4)` has 36 of them — matching the class size 36 measured here. The write-up says
  "symplectic subquadrangle" because of that, and the row is labelled a gate.
* muse also suspected claim 1 was in print; checking that suspicion myself (MathOverflow
  156364; Bredon) is what demoted claim 1 to folklore, and Putman's Smith-theory notes are what
  the congruence is now cited to.

Both models independently re-read `output/fixed.json` and reproduced the identity rows, the
`psi + 1 = chi` identity and the congruence from the raw rows.

Open: whether `dim |Δ|^G = α − 1` forces a maximum cap of orbit type (it does on `H(3,4)`);
whether the geometric fixed complex can be non-contractible for a `p`-group action here (all
Sylow fixed complexes in the table are wedges of points); and what the fixed complexes of the
maximum-cap subcomplex `M` look like, which is a different and harder object because `M` is
not flag.
