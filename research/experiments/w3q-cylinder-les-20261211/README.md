# Round 91 — the coinvariant complex is a mapping cone, and it was hiding a second complex

Round 90 closed with a measured fact and no mechanism: of the 58 torsion degrees of
`H_*(C_H)` across the grid, 39 sit in a degree where the untwisted complex `C` has no
homology at all, "a target for a mechanism". The mechanism is not about `C`. It is that
`C_H` contains a second complex `D` which `C` does not have, and where the cone splits that
complex contributes its homology to `H_*(C_H)` directly.

Nothing here needs a Smith form. The round is `F_2` linear algebra on the orbit records,
plus round 88's `H_*(L)` and round 89's `H_*(C_H)` read back as the objects to be predicted.

## What round 88 already contained

Round 88 split the differential of `C_H` into four blocks, proved the dead-to-live block
`C` vanishes identically (a homomorphism `Z/2 -> Z` is zero), and verified the three
relations

```
A_(k-1) A_k = 0,     E_(k-1) E_k = 0,     E_(k-1) B_k + B_(k-1) A_k = 0.
```

It read those as: `D` is a subcomplex, `L = C_H / D` is a free quotient complex, and
`0 -> D -> C_H -> L -> 0` has a long exact sequence. Then it used the sequence only to
compare *ranks*.

The third relation is stronger than it looks. It says `B` is a chain map of degree `-1`

```
B: L -> D[-1],
```

and the block matrix of a degree-`(-1)` chain map is the mapping cone. So

```
C_H = Cone(B).
```

This is not a new hypothesis and it is not a spectral sequence: `C = 0` is a theorem about
`C_H`'s actual differential, so the cone **is** `C_H`. Round 90 withdrew an attribution
built on the hyperhomology spectral sequence precisely because that sequence converges to
`C (x)^L Z` and equals `C_H` only under a projectivity hypothesis that fails here. The cone
has no such hypothesis.

## Two layers, which must not be confused

**The integral layer.** The cone's exact sequence is

```
... -> H_k(L) -> H_(k-1)(D) -> H_(k-1)(C_H) -> H_(k-1)(L) -> H_(k-2)(D) -> ...
```

so with `b_k: H_k(L) -> H_(k-1)(D)`,

```
0 -> coker(b_(k+1)) -> H_k(C_H) -> ker(b_k) -> 0.
```

If `b_* = 0` the extension is trivial and `H_k(C_H) = H_k(L) (+) H_k(D)` in every degree.
Two things follow: `rank H_k(C_H) = rank H_k(L)` always (a finite summand does not move a
rank), and `H_k(D) = 0` forces `H_k(C_H) = ker(b_k)` to be a subgroup of `H_k(L)`.

**The mod-2 layer.** Tensoring `0 -> D -> C_H -> L -> 0` with `F_2` is exact for a
structural reason: `D` already has exponent 2, so `D (x) F_2 = D`. Hence, unconditionally,

```
dim H_k(C_H;F_2) = (d_k - r_(k+1)) + (dim H_k(L;F_2) - r_k),
```

where `d_k = dim H_k(D)` and `r_k` is the rank of the mod-2 bridge
`H_k(L;F_2) -> H_(k-1)(D)`.

`r_k` there is the rank of the mod-2 bridge and **not** the rank of the integral `b_k`.
`H_k(L;F_2)` carries the Bockstein partner `Tor(H_(k-1)(L))` on top of `H_k(L) (x) F_2`,
and the partner can map nontrivially into `H_(k-1)(D)`. So `r_k` can exceed what the
2-primary part of `H_k(L)` could support. The consequence is convenient: the mod-2 test is
*stronger* than `B_* = 0`, so a "split" verdict can only be too pessimistic, never too
optimistic. An earlier version of this file said "iff" here, which is wrong.

## The dead complex

`D` is the subcomplex on the **dead** orbits: those whose stabiliser contains an element
acting on their cells by an odd permutation. It is a complex of `F_2`-vector spaces — a
homomorphism `Z/2 -> Z/2` is `0` or the identity, so the entries are honest — and its
homology is therefore an `F_2`-vector space in every degree.

Its homology *dimensions* were already computed by round 88 and stored as `betti_f2_dead`.
The first draft of this round claimed the object was new, which is false; the honest
statement is that round 88 computed the dimensions and never used `D` as a complex. This
round compares the two computations on **32 of 32 rows, no mismatch**, and adds the dead
differential's ranks, the bridge, and the use of `D` as a summand of `C_H`.

Across the grid `D` has **664 chains** and **132 dimensions** of homology, and it appears in
14 of the 32 rows.

| row | dead chains | `H_*(D)` |
|:--|:--|:--|
| `doily/Delta/G` | `[0,1,2,1,1]` | `[0,0,1,0,0]` |
| `doily/Delta/Sylow2` | `[0,4,11,5,2]` | `[0,0,4,0,0]` |
| `GQ(2,4)/Delta/G` | `[0,1,1,1,2,1]` | `[0,0,0,0,1,1]` |
| `GQ(2,4)/Delta/Sylow2` | `[0,5,17,22,20,4]` | `[0,0,2,0,5,1]` |
| `GQ(2,4)/M/G` | `[0,1,1,1,1,1]` | `[0,0,0,0,0,1]` |
| `GQ(2,4)/M/Sylow2` | `[0,5,17,22,11,4]` | `[0,0,2,4,0,1]` |
| `W(3,3)/Delta/G` | `[0,1,0,1,0,1,0]` | `[0,1,0,1,0,1,0]` |
| `W(3,3)/Delta/Sylow2` | `[0,9,0,3,0,11,0]` | `[0,9,0,3,0,11,0]` |
| `W(3,3)/M/G` | `[0,1,0,1,0,1,0]` | `[0,1,0,1,0,1,0]` |
| `W(3,3)/M/Sylow2` | `[0,9,0,3,0,11,0]` | `[0,9,0,3,0,11,0]` |
| `H(3,4)/Delta/G` | `[0,1,3,4,4,2,4,2,2]` | `[0,0,1,0,1,0,2,0,0]` |
| `H(3,4)/Delta/Sylow2` | `[0,7,40,58,51,10,31,17,6]` | `[0,0,10,0,16,0,10,0,0]` |
| `H(3,4)/M/G` | `[0,1,3,3,2,2,3,2,2]` | `[0,0,1,0,0,0,1,0,0]` |
| `H(3,4)/M/Sylow2` | `[0,7,40,42,18,10,25,17,6]` | `[0,0,10,1,0,0,4,0,0]` |

Two of the 16 rows with dead orbits have **acyclic** `D`: both on the doily's maximum-cap
subcomplex, where `doily/M/G` has four dead chains and `H_*(D) = 0` while `doily/Delta/G`
has `H_2(D) = Z/2`. Chain counts decide nothing. And on exactly four rows — the four
`W(3,3)` rows with dead orbits — the dead differential **vanishes identically**, so
`H_*(D) = D` and every dead orbit is an independent class. Those four rows are where the
2-torsion of the grid is concentrated: `(Z/2)^9`, `(Z/2)^3`, `(Z/2)^11` on each side.

## The split, and an honest count of what it is evidence for

`b_* = 0` on **24 of 32 rows**, and on those the prediction `H_*(L) (+) H_*(D)` reproduces
round 89's exact integral vector on all 24, in every degree, summand by summand, with no
Smith form anywhere in the prediction.

That number needs taking apart, and the artifact carries the pieces:

| | rows |
|:--|--:|
| split rows | 24 |
| ... with a match | 24 |
| ... mismatching | 0 |
| ... round 89 actually *computed* | 14 |
| ... round 89 set by the dead-free identity | 10 |
| ... with dead orbits at all | 8 |
| ... whose `H_*(D)` is nonzero | **6** |

So the comparison is worth exactly what it is worth: ten of the 24 are round 89's own
identity route, where `H_*(C_H) := H_*(L)` by definition and the comparison is a thing with
itself; eight more are dead-free or have an acyclic `D`, so the prediction is `H_*(L)` and
the `(+) H_*(D)` clause does nothing. The six rows that exercise a nonzero `H_*(D)` are

| row | `H_*(D)` |
|:--|:--|
| `doily/Delta/G` | `[0,0,1,0,0]` |
| `doily/Delta/Sylow2` | `[0,0,4,0,0]` |
| `GQ(2,4)/Delta/G` | `[0,0,0,0,1,1]` |
| `GQ(2,4)/M/G` | `[0,0,0,0,0,1]` |
| `H(3,4)/Delta/G` | `[0,0,1,0,1,0,2,0,0]` |
| `H(3,4)/M/G` | `[0,0,1,0,0,0,1,0,0]` |

and all six match. Six is the real content, and it is smaller than "24 of 24" sounds.

## The mod-2 layer on every row

The formula above reproduces round 88's independently computed `dim H_k(C_H;F_2)` on
**32 of 32 rows**, including the two rows round 89 skipped. Round 88's numbers come from a
separate mod-2 computation on the full complex, not from this formula, so this is evidence
and not a tautology. It is the one statement in the round with no dead-free caveat and no
missing row, and it is the only part of the round that says anything about the two unknowns.

## Where the 39 came from

The attribution closes with no remainder, and it is the answer round 90 asked for.

| | degrees |
|:--|--:|
| torsion degrees of `H_*(C_H)` (30 known rows) | 58 |
| in a degree where the untwisted complex is acyclic | 39 |
| ... with `H_k(L)` carrying torsion in the same degree | 28 |
| ... with `H_k(D)` nonzero in the same degree | 12 |
| ... with both | 1 |
| ... with **neither** | **0** |

Every one of the 39 is accounted for by one of the two complexes the cone is built from, and
neither of them is `C`:

* `L` is the free complex on the **live** orbits with the *signed* orbit-incidence
  differential. It is a quotient of `C_H`, not a subcomplex of `C`, and its homology is not
  `C`'s.
* `D` is the complex on the **dead** orbits. It does not exist in `C` at all: it is created
  by the same sign twist that makes an orbit dead.

So the question "why is torsion supported where the untwisted complex is acyclic" had a
presupposition — that the twist should be supported where `C` is — and the presupposition is
what was wrong. `C`'s degreewise support enters the cone nowhere.

A second statement in the same table needs a qualifier the first draft did not give. On a
**split** row `H_*(D)` contributes only `Z/2`s, so every exponent above 2 is `L`'s. That is
*not* true on a non-split row: `W(3,3)/Delta/Sylow2` degree 3 has
`H_3(L) = Z^3 (+) (Z/2)^3` but `H_3(C_H) = Z^3 (+) Z/2 (+) (Z/4)^2`. The `Z/4`s are created
by the extension, and that row is exactly the case where the mod-2 bridge rank `r_4 = 3`
cannot come from `H_4(L) = Z` — it comes from `Tor(H_3(L))` inside `H_4(L;F_2)`. So the
correct statement is only about split rows, where it is a corollary of the split identity.

## The eight rows that do not split

`GQ(2,4)/{Delta,M}/Sylow2`, all four `W(3,3)` rows with dead orbits, and
`H(3,4)/{Delta,M}/Sylow2`. On these the bridge is nonzero on homology, the cone does not
split, and the split prediction fails — on **6** of the 8 at the level of the torsion, which
is as many as can be checked, since the other two have no round-89 vector.

They are also exactly the rows where the conservative mod-2 bridge test reports a nonzero
class, so on this grid the test has **no false alarms**: it says "split" on 24 rows and all
24 split, it says "not proven" on 8 and the 6 that can be checked all fail.

What the round does *not* do on these 8 is determine the 2-primary group. The extension
`0 -> coker(b_(k+1)) -> H_k(C_H) -> ker(b_k) -> 0` has both ends computed but the class is
not, and the integral `b_k` on `H_k(L)` is not computed at all — only its mod-2 shadow.

The 170 checks of the necessary embedding conditions, `H_k(D) = 0 => Tor H_k(C_H)` embeds in
`Tor H_k(L)`, pass with no failure. They are weaker than the number suggests and the artifact
says so by construction: the test is one-sided (an embedding can never fail it, so a failure
would be decisive and a pass is weak), 132 of the 170 degrees have trivial torsion, 108 are
on dead-free rows where `H_*(C_H)` and `H_*(L)` are the same list, and only 38 have torsion
at all.

## Traps this round walked into, and pinned

1. **A finite summand does not move a rank.** The first form of the prediction subtracted
   `r_k` from the free rank of `H_k(L)`, which produced `rank H_3(C_H) = -1` on
   `GQ(2,4)/Delta/Sylow2`. `-1` is what caught it. `test_rank_is_unchanged_by_the_cone`
   keeps that case, shrunk to a four-generator complex, and asserts that the wrong formula
   disagrees with the exact engine.
2. **`(0,0,1)` in `Z^2 (+) Z/2` is not zero.** A chain whose boundary is `(0,0,1)` is not a
   cycle; the true kernel of `d_1` is the *preimage of the modulus*, larger than the
   coordinatewise kernel. It is pinned in the control that checks `rank H_1 = 1`.
3. **A silent index truncation in the relation product.** `_apply` dropped chain indices past
   the number of columns instead of raising, which would have shortened a product and turned
   a violation into a zero. It raises now.
4. **`run` is not a unique module name.** `verify.py`'s `import run` picked up another
   experiment's `run.py` out of `sys.modules`; it loads this round's by path and asserts the
   path of every module it borrows.

## What this closes, and what it does not touch

Closed:

* Round 90's 39-of-58 observation has a mechanism, and the count closes with no remainder:
  28 live-borne, 12 dead-borne, one degree both, zero neither.
* `D` is computed as a complex (differential ranks, bridge), its dimensions agree with
  round 88 on 32 rows, and it has 132 homology dimensions on this grid.
* Round 89's integral vectors are reproduced on six rows by a route that shares no code with
  its engine and uses no Smith form, and its mod-2 Betti numbers on all 32.

Not touched:

* The integral `b_k: H_k(L) -> H_(k-1)(D)`, hence the 2-primary group on the 8 non-split
  rows and the two rows round 89 skipped. Only the mod-2 shadow of `b_k` is computed. For the
  two unknown rows the theorem does force the free ranks (`rank H_k(C_H) = rank H_k(L)`), and
  the artifact records them as `forced_free_ranks`.
* `H_*(C^H)` has no dead complex. `C^H = Hom_{ZH}(Z,C)` is free on the live orbits with
  *weighted* differentials (round 87), so it is not a cone and the two halves are not mirror
  images. What the cone says about the invariant side is nothing.
* `W(3,4)`, `H(3,9)`, `q >= 8`: untouched, as in rounds 87–90.
* Whether `D`'s homology has a geometric meaning. It is computed, not interpreted.
* The cone identification is a three-line proof in this file; the block relations are
  recomputed as a control, which is not a proof.

## Files

- `cone.py` — bitset `F_2` algebra (echelon, kernel, span membership), the block accessors,
  `dead_homology`, `live_f2_dimensions`, the bridge on homology with its rank,
  `canonical_factors` (a multiset of cyclic orders in invariant-factor form),
  `split_prediction`, `cone_prediction` (both layers), `embedding_check`.
- `run.py` — the grid, the four block relations recomputed directly, the two layers, the
  attribution, and a calibration that re-runs round 89's exact engine on all eight doily
  rows and compares with round 89's stored vectors.
- `verify.py` — recomputes all 31 aggregate keys from the stored rows *including* the derived
  flags, rebuilds the doily and `GQ(2,4)` rows from the cell model and compares the four
  relations, `H_*(D)`, the dead ranks, `H_*(L;F_2)`, the bridge ranks and the split verdicts,
  then recomputes the digest.
- `test_cone.py` — 17 controls: 200 random `F_2` rank trials against a dense elimination, 100
  kernel trials that check annihilation and the dimension, invariant-factor arithmetic, six
  synthetic cones checked against round 89's exact integral engine (including `B != 0` with
  `b_* = 0`, a non-splitting case, and a nonzero bridge rank in the mod-2 formula), and the
  embedding criterion on fabricated types in both directions.

Artifact digest `8e717cb7b45f690cd57d1042f6c41085043afaa22c996f06b996b771012f8900`,
reproduced by an independent run. 31 aggregate keys, all recomputed by `verify.py`; 8
calibration rows re-derived by round 89's engine and all 8 matching; 16 rows rebuilt from the
cell model with 0 relation violations.
