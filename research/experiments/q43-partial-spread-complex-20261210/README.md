# Round 75 — the dual side of the cap complex

A cap of a generalized quadrangle `GQ(s,t)` is a set of pairwise non-collinear
points, i.e. a set meeting every line at most once. The lines of `b` are the
points of the dual quadrangle `b*`, and two lines of `b` are collinear in `b*`
exactly when they meet. Hence

```
cap complex of b*  =  { sets of pairwise skew lines of b }
                   =  the partial-spread complex of b,
```

and `b -> b*` is an involution. The cap complex is therefore a *dual-invariant*:
the same combinatorial object whether read from points or from lines. The
maximum-cap subcomplex `M` is **not** dual-invariant, because the maximum caps
of `b` and of `b*` are different families of sets.

Rounds 61–74 computed everything on the point side. The four-board census
(“doily”, “GQ(2,4)”, “W(3,3)”, “H(3,4)”) is, as orders, `(2,2)`, `(2,4)`, `(3,3)`,
`(4,2)`: it contains both members of the pair `(2,4)/(4,2)` and one member of the
self-dual `(2,2)`. At `(3,3)` it contains only `W(3,3)`. But there are two
non-isomorphic `GQ(3,3)` — `W(3,3)` and `Q(4,3)` — and they are dual to each
other. **The census was missing exactly one board, the dual of `W(3,3)`.**

## Why this is not a formality

`W(3,3)` and `Q(4,3)` have the same strong-regularity parameters
`(40, 12, 2, 4)` on the point graph, and both have 40 points. So no parameter
count can decide whether the `CP^3` structure of rounds 68–74 belongs to the
*order* `(3,3)` or to its symplectic member. Reading the complex does.

## Controls, predicted before the run

Three controls pin the construction, and all three were fixed in advance:

| control | requirement | result |
|:--|:--|:--|
| doily is self-dual | the two sides are **isomorphic as complexes**, not merely equinumerous | explicit bijection found; face sets agree |
| dual of `H(3,4)` is `GQ(2,4)` | `Σ(H(3,4))` has the `GQ(2,4)` spectrum | `[27,216,720,1080,648,72]` exact — but this is an identity of the builder (`GQ(2,4)` *is* `H(3,4)`'s line side), so it checks the implementation, not the geometry |
| dual of `GQ(2,4)` is `H(3,4)` | `Σ(GQ(2,4))` has the `H(3,4)` spectrum | `[45,720,…,1800,200]` exact |

The point side of three of the four boards is also re-derived from scratch and gated against
round 60 (spectrum, top layer, trapping depth) and round 62 (`complexes.json`,
`Δ` and `M`). `H(3,4)`'s point side is the one board not recomputed: it is the
same complex as `GQ(2,4)`'s dual, and it is taken from there under an f-vector
gate. There is no round-70 gate in the code (the doily's `M` is gated against
round 62's constants). All the gates that exist pass, so the new board is not an
artefact of the builder.

## The fifth board

| | points | dim | `f`-vector | `χ` |
|:--|--:|--:|:--|--:|
| `Δ(W(3,3))` | 40 | 6 | `(40,540,3240,9450,13824,10080,2880)` | −86 |
| `Δ(Q(4,3))` | 40 | 9 | `(40,540,3240,9450,13824,10800,5400,1755,360,36)` | 283 |

The two agree **exactly through layer 5** and separate at layer 6. That is
expected rather than accidental: the counts of `j`-caps for small `j` are
functions of `(s,t)` alone, and `(3,3)` is the same on both sides. The first
place where the geometry can differ is the first place where it does.

The top layer of `Δ(Q(4,3))` is 36 — the spreads of `W(3,3)`, matching `K1716`'s
independent count.

## Homotopy type

Every complex in the census is simply connected (edge-path Tietze elimination,
`max_len` 200 000). Reduced Betti numbers over `F_2`:

| board | point `Δ` | point `M` | dual `Δ` | dual `M` |
|:--|:--|:--|:--|:--|
| doily | `β₂=10` | `β₁=10` | `β₂=10` | `β₁=10` |
| `GQ(2,4)` | `β₄=26` | `β₃=190` | `β₄=387, β₅=24, β₆=1` | `β₃=1796` |
| `H(3,4)` | `β₄=387, β₅=24, β₆=1` | `β₃=1796` | `β₄=26` | `β₃=190` |
| `W(3,3)` | `β₃=89, β₄=1, β₆=1` | `CP³` | **`β₄=282`** | **`β₂=30, β₃=45`** |

The `(2,4)/(4,2)` rows are each other's mirror image, as they must be, and the
agreement is between two separately enumerated complexes.

Reading the diagonal: **the dual of `W(3,3)` has all of its homology in degree 4**
and nothing else, so by the round-69 criterion (simply connected, reduced
homology concentrated in one degree) it is homotopy equivalent to a wedge of
282 four-spheres.

There are five distinct cap complexes in the census, and the criterion decides
all of them: `Δ(doily)` (`∨₁₀S²`), `Δ(GQ(2,4))` (`∨₂₆S⁴`) and `Δ(Q(4,3))`
(`∨₂₈₂S⁴`) are wedges in a single degree, while `Δ(W(3,3))` (`(89, 1, 1)` in
degrees 3, 4, 6) and `Δ(H(3,4))` (`(387, 24, 1)` in degrees 4, 5, 6) are not.

Counting the eight `(board, side)` entries rather than the five complexes gives
5 wedges and 3 non-wedges, because `Δ(H(3,4))` appears twice — as `H(3,4)`'s own
point side and as `GQ(2,4)*`, the two being the same complex by construction.
That is the only double count, and it is also the one entry whose "control" is an
identity of the builder rather than a check.

Both non-wedges are point sides, but not every point side is a non-wedge (the
doily's and `GQ(2,4)`'s are). Two examples, no law — in particular "more points,
not a wedge" is false: `Δ(Q(4,3))` has the same 40 points as `Δ(W(3,3))` and is
a wedge.

**The `CP³` is not dual-invariant.** It is a property of the symplectic member of
the pair `(W(3,3), Q(4,3))`, not of the order `(3,3)` and not of the parameters
`(40,12,2,4)`, which both members share.

A torsion scan of `Δ(Q(4,3))` over all 25 primes up to 97 leaves the reduced
Betti vector unchanged, so the wedge statement is modulo torsion at primes above
97 — the same caveat as rounds 69, 71 and 74, and for the same reason: no SNF is
affordable at this size.

## The dual maximum-cap subcomplex

`M(Q(4,3))` is generated by the 36 spreads. Its `f`-vector is
`(40,540,3240,7290,9072,7560,4320,1620,360,36)`, with

```
H̃_*(M(Q(4,3)); F₂) = (0, 0, 30, 45, 0, …)
```

— homology in degrees 2 and 3 and **nothing at the top**, so `M(Q(4,3))` is not a
pseudomanifold. That is forced: the 36 spreads pairwise intersect (`K1716`), so
no ridge of a spread lies in exactly two spreads.

Independently, the nerve of the 36 spreads is a complex on 36 vertices with
`f = (36,630,2820,5040,5040,3360,1440,360,40)`, and its reduced Betti numbers are
again `(0,0,30,45,0,…)`. The nerve lemma therefore reproduces a homology that was
computed on a 10-dimensional complex by a 8-dimensional one built from 36
vertices — a genuine two-route check, not a restatement.

The trapping depth on the dual side is `τ* = 4`: every partial spread of size
`≤ 3` extends to a spread, and of the 9 450 four-partial-spreads 7 290 do extend
and 2 160 do not. (The covered count 7 290 is also `f₃` of `M(Q(4,3))`, which is
the same statement read on the subcomplex.) The point side has `τ = 4` as well,
by coincidence rather than by duality.

## What the round does not do

- No SNF, so torsion above 97 is not excluded; every homotopy statement here is
  modulo that.
- The dual sides of `W(3,4)` and `H(3,9)` are not attempted; `W(3,4)`'s cap
  complex is already out of budget at 2.49 M faces in its five smallest layers.
- `M` versus `Δ` on the dual side is compared by Betti numbers only; no
  Morse-theoretic reduction is run there.

## Files

| file | role |
|:--|:--|
| `dualside.py` | line/dual construction, cap enumeration, exact ranks, nerve, structure tests, `π₁` bridge |
| `run.py` | driver; every quoted number is recomputed and gated, except `H(3,4)`'s point side, which is the same complex as `GQ(2,4)`'s dual by construction and is reused under an f-vector gate (`reused_from` in the artifact) |
| `test_dualside.py` | 24 tests, including the self-duality and duality controls and the trap tests |
| `output/dualside.json` | the artifact; `sha256` printed by `run.py` |

## Reproduce

```sh
cd research/experiments/q43-partial-spread-complex-20261210
python -m unittest test_dualside      # 24 tests
python run.py                         # writes output/dualside.json, prints sha256
```

`run.py` takes several minutes: two of the eight complexes have ~102 000 faces
and their `F_2` ranks dominate. `python run.py --quick` limits the prime scan and
is not the reproduction of record.
