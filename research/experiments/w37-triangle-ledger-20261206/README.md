# Third-moment (triangle) ledger for m-ovoids of W(3,7)

**Knowledge:** `research/knowledge/items/K1710-*.md`
**Question in scope:** Q9.1 — does `W(3,7)` have a 3-ovoid?
**What this directory adds:** the exact number of collinear triples in any m-ovoid,
hence an exact necessary condition at `m = 3` that no earlier ledger reached.

---

## Why the third moment and not another parameter argument

`K1686` closed the *quadrangle* class: the first and second moments of the load of
an m-ovoid on the 2450 **non-isotropic** lines are forced identities, and at `m = 3`
they produce no contradiction. The next unused invariant is the third moment, i.e.
the number of collinear triples.

`K1642` records the reason a naive version of this is hopeless: a 150-point set of
plane type exactly `{17,24}` already exists (a union of three Ebert Singer elliptic
quadrics), so every argument that only reads plane intersections is blind. That is
true, and it is why the interesting content here is not the total triple count but
its **split** between isotropic and non-isotropic lines.

## The derivation (two lines, proved)

Every plane of `PG(3,q)` is `{P} ∪ (points collinear with P)`, so for an m-ovoid `S`

    |S ∩ P^⊥| = v_P + (q+1)(m − v_P),

giving plane type `{(q+1)m − q, (q+1)m}` with multiplicities `m(q²+1)` and
`(q²+1)(q+1−m)`. A collinear triple lies on a unique line, which lies in `q+1`
planes; a non-collinear triple lies in a unique plane. Therefore, with `X` the
number of collinear triples of `S`,

    Σ_planes C(|S ∩ Π|, 3) = (q+1)·X + (C(|S|,3) − X)      ⇒
    X(m,q) = [ Σ_planes C(n_Π,3) − C(m(q²+1),3) ] / q .

The right-hand side depends only on the plane type, so **`X` is forced**. Since an
m-ovoid also has exactly `400·C(m,3)` collinear triples on isotropic lines, the
non-isotropic part `X − 400·C(m,3)` is forced as well.

## q = 7 numbers

| m | \|S\| | plane type | X (collinear triples) | on isotropic | on non-isotropic | non-iso C(load,2) | status |
|---|---|---|---|---|---|---|---|
| 2 | 100 | {9,16} | **2100** | 0 | 2100 | 4550 | verified on a real 2-ovoid |
| 3 | 150 | {17,24} | **8100** | **400** | **7700** | 9975 | forced only (no object) |
| 4 | 200 | {25,32} | 19800 | 1600 | 18200 | 17500 | predicted; C2 matches K1686 |
| 6 | 300 | {41,48} | **67500** | 8000 | 59500 | 38850 | verified on a real 6-ovoid |

The general second moment is `Σ_noniso C(load,2) = C(50m,2) − 200m(m−1)`, which
reproduces `K1686`'s independently measured `17500` (m=4) and `38850` (m=6) exactly.

## Separation from the whole plane-type package

The `q+1 = 8` Ebert Singer-cycle elliptic quadrics partition the 400 points; a
union of `δ` of them has plane type `{8δ−7, 8δ}`. All `C(8,3) = 56` unions of
three are therefore 150-point sets of plane type exactly `{17,24}`, and — as the
formula predicts — all 56 have `X = 8100`. But their isotropic third moments are

    iso C(load,3) ∈ {1008, 1024, …, 1256},   never 400,

and all 56 isotropic load histograms are distinct. So the triangle ledger is
strictly finer than the entire plane-type / two-character-set package, and it is
the first ledger entry that separates these fakes from a hypothetical 3-ovoid.

## Files

* `triangle_ledger.py` — the whole computation, from scratch: `PG(3,7)` points and
  all 2850 lines split into 400 isotropic + 2450 non-isotropic; planes; `GF(7^4)`
  with an irreducible-quartic count self-check (`588 = (7^4−7^2)/4`); the eight
  Ebert quadrics; the ledger; the 56 fake sets.
* `partition_probe.py` — loads the committed 2-ovoid and 6-ovoid from
  `../w35-2ovoid-class-20261201/independent_w37_m2/result.json`, re-verifies both,
  and records that the stored 6-ovoid is exactly the complement of the stored
  2-ovoid.
* `output/triangle_ledger.json`, `output/partition_probe.json` — results.

## Limits

* Q9.1 is **not** decided. The m=3 row is a forced necessary condition, not a
  contradiction; the ledger is consistent at `m = 3`.
* The ledger identity is elementary and the plane-type input is classical
  (Bamberg–Law–Penttila §4, recorded in `K1642`). What is new here is the moment
  consequence and the `m = 3` values `8100 / 400 / 7700`.
* No m=4 object was constructed in this lane; the m=4 row is a prediction whose
  second moment agrees with `K1686`'s measurement on a real 4-ovoid.
* 4000 random symplectic images of the stored 2-ovoid all met it, so disjoint
  2-ovoids are special (only empirical, 4000 trials, not a proof).
* Nothing here says anything about non-invariant 3-ovoid counts.
