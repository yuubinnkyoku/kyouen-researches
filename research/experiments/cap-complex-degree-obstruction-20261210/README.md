# The integral lens: the top self-intersection of the degree-2 class

Round 73. Rounds 67-72 read `M = M(W(3,3))`, the maximum-cap complex, over `F_2`:
`H^*(M;F_2) = F_2[a]/(a^4)`, all 39,964 links homotopy spheres, `M` the only
pseudomanifold of the eight complexes and orientable. None of that can see one
integer.

Let `a` generate `H^2(M;Z) = Z`, well defined up to sign, and

    iota = <a^3, [M]>.

`iota` decides the homotopy type. `H^2(M;Z) = Hom(H_2,Z) = Hom(pi_2,Z) = Z`
because `M` is simply connected (K2059) and Hurewicz gives `H_2 = pi_2 = Z`. And
every map `f : M -> CP^3` pulls the generator back to `k*a`, so `deg f = k^3 iota`:
`|iota| != 1` forbids a degree-1 map, `|iota| = 1` exhibits one.

Mod 2 cannot separate `+-1` from `+-3` or `+-9`, so the integer has to be
computed.

## What this round found

**An orientation twist, which is the whole difficulty.** Cochains are stored on
ascending vertex tuples, but a simplex is an oriented object: a simplicial
automorphism `g` acts by `z(g sigma) = eps(g, sigma) z(sigma)`, and
`eps = -1` on **1,620 of the 3,240 triangles** of `M`. Forgetting `eps` — that
is, asking for orbit-constant values — does not merely lose information, it
produces a *wrong* answer: the invariant 2-cocycle space collapses to the
constants, which is what this round first computed and then had to discard. That
wrong answer contradicts `H^2(M;Q)^G = Q` (the group is simple, so its action on
`H^2(M;Z) = Z` is trivial), which is how the bug announced itself.

With the twist the invariant 2-cocycle space is **1-dimensional**, with values
`+-1, +-3`; and the invariant *coboundary* space is **0-dimensional**, because a
constant cochain is not invariant. The resulting `z` satisfies `delta z = 0` on
all 9,360 4-faces.

**The integer.** `[M] = sum_Q sign(Q) Q` is verified to be a cycle on all 9,360
ridges. With the Alexander-Whitney front-face product,

    <z^3, [M]> = -1728 = -12^3,

and the value does not move when `z` is shifted by the coboundary `delta(1_E)`
(the all-ones 1-cochain, whose coboundary is 1 on every triangle).

**Reading it.** Write `z = k*a`. Then `z mod 2` is the constant 1-cochain, which
is `delta(1_E)`, so `z` reduces to a coboundary mod 2 and `k` is even. With
`k^3 | 1728` that leaves `k in {2, 4, 6, 12}` and

    |iota| in {216, 27, 8, 1},

and only `k = 12` gives `|iota| = 1`, i.e. a degree-1 map to `CP^3`.

**What is not claimed.** `iota` itself is not determined: the index `k` has to be
pinned, either by computing the index of the invariant cocycle lattice directly
or by exhibiting a nontrivial 2-cycle `S` with `<z,S> = +-1`. This round does not
claim `M ~ CP^3`.

*Added in round 74 (K2067):* `k` is pinned, `k = 12` and `iota = -1`. The pin is
a two-sided one -- a `p`-adic lifting of `[z]` gives `12 | k`, the cube relation
above gives `k | 12` -- and the lift also produces the primitive generator
`w = (z - delta(b))/12`, whose cube is `-1` computed directly.

## Calibration

The 3x3 torus pins the Alexander-Whitney product and the orientation signs: on
it, the intersection number of the two *primitive* cocycles (period 1, solved for
by `delta x = 0` plus the period) is `-1`, while the coordinate-difference
cocycles, which have period 3 and are therefore three times primitive, meet in
`-9` — ratio 9. The Leibniz rule is also checked pointwise on all five
4-simplices of `partial Delta^4`, on a cochain that is *not* a cocycle, so the
gate can actually fail.

## Gates

| gate | result |
|:--|:--|
| `f`-vector of `Delta` / `M` | `40,540,3240,9450,-` / `40,540,3240,9360,13824,10080,2880` |
| `sum_Q sign(Q) Q` a cycle | 9,360 of 9,360 ridges cancel |
| `z` a cocycle | 9,360 of 9,360 4-faces |
| `D` a cohomology invariant | unchanged under `z -> z + delta(1_E)` |
| `D` sign | flips under `z -> -z` |
| torus calibration | `-1`, tripled `-9`, ratio 9 |
| triangle orbits / 4-face orbits | `360 + 2,880` / `2,880 + 6,480` (K2046) |
| `beta_2(M)` recheck at `p = 1000003` | `3240 - 501 - 2738 = 1` |
| tests | 19 pass |
| artifact | `output/degree.json`, sha256 `78cace9c...`, byte identical over two runs |

## Files

- `run.py` — the complex, the orientation signs, the twisted invariant solve, the
  Alexander-Whitney product, the fundamental class, the torus calibration.
- `test_degree.py` — 19 tests: orientation (including an `RP^2` refusal), `delta`
  on `partial Delta^4`, the Leibniz rule, graded commutativity, the calibration,
  the null space, and the artifact's numbers.
- `output/degree.json`, `output/degree.sha256` — the artifact.
