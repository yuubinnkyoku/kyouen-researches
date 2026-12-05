# Even-order symmetry forces the hemisystem case

The symmetry route to Q9.1 was closed at `q = 7` by K1610, which proved the
involution parity lemma and then solved the `p = 2` orbit instance numerically
(208 orbits, HiGHS infeasible). This directory re-derives that closure in
**closed form for every odd `q`**, and shows the resulting exception is sharp.

## The statement

Let `q` be odd, `S` an `m`-ovoid of `W(3,q)`, and `σ ≠ ±I` an involution of
`Sp(4,q)`. Every non-central involution is `+1` on a hyperbolic plane `W` and
`−1` on `W^⊥`, which is again a hyperbolic plane, so the fixed projective points
are two `(q+1)`-caps

```
A = P(W)  and  C = P(W^⊥),    A ⊥ C pointwise.
```

The lines through `A ∪ C` are exactly the `(q+1)²` `σ`-invariant lines of
`W(3,q)`; each contains one point of `A`, one of `C` and `(q−1)/2` pairs, and
they partition the non-fixed points. So if `S` is `σ`-invariant the membership
bits `α = [a ∈ S]`, `β = [b ∈ S]` are constant, and

```
|S| = (α+β)(q+1) + (q+1)²(m−α−β) = m(q²+1)
    ⟹  m = (α+β)(q+1)/2 ∈ {0, (q+1)/2, q+1}.
```

Since `α+β ≡ m (mod 2)`, the middle value needs `m` odd, hence `q ≡ 1 (mod 4)`.
Consequently a **nontrivial `m`-ovoid with even-order symmetry is a hemisystem**,
and for `q ≡ 3 (mod 4)` every nontrivial `m`-ovoid has an **odd-order**
stabiliser. At `q = 7` that leaves `m ∈ {0, 8}`, i.e. nothing nontrivial —
K1610's numerical `p = 2` result, without the ILP.

## Files

| file | role |
| --- | --- |
| `w37.py` | independent `W(3,q)`: points, isotropic lines, involutions from non-isotropic 2-spaces, Singer elements |
| `verify.py` | checks the five proof ingredients for **every** involution at `q = 3, 5, 7`; rebuilds the `q = 7` Singer census and tests 14 objects against all 1225 projective involutions |
| `small_q.py` | `q = 5`: ILP for a `σ`-invariant 3-ovoid (the allowed case). `q = 3`: complete DFS over all 2-ovoids (the forbidden case) |
| `output/verify.json` | geometry, ingredient checks, census, per-`m` fixed-point counts |
| `output/small_q.json` | the `q = 5` object and the `q = 3` enumeration |

## Measurements

```
q   group involutions   projective   ingredients   (q+1)^2   fixed pts   allowed m
3   90                  45           90/90          16        8           {0,4}
5   650                 325          650/650        36        12          {0,3,6}
7   2450                1225         2450/2450      64        16          {0,8}
```

`σ` and `−σ` induce the same permutation of points, which is why the projective
count is half the group count; `45 / 325 / 1225` agrees with K1643.

**Sharpness at `q = 5`** (`q ≡ 1 (mod 4)`, so `m = 3 = (q+1)/2` is allowed): the
ILP returns a genuine `σ`-invariant 3-ovoid.

```
|S|             78
line histogram  {3: 156}          (verified again from coordinates only)
points of A     0
points of C     6                 (exactly one cap, as the theorem forces)
per A–C line    exactly 1 pair    (k = (m−α−β)/2 = 1)
involutions fixing it   1 of 325  (the one imposed)
```

So the exception in the theorem is not vacuous, and K1659's "odd-order
stabiliser" for the stored `W(3,5)` witness is a property of that witness: at
`q = 5` there are 3-ovoids with and without an involution.

**Negative control at `q = 3`** (`q ≡ 3 (mod 4)`, `m = 2` forbidden): a complete
DFS finds exactly 432 two-ovoids — reproducing K1695's count — and **none** of
the 432 is fixed by any of the 45 projective involutions.

## What this does not do

Q9.1 stays open. `m = 3` at `q = 7` is not excluded by anything here: the theorem
only says such an object cannot be fixed by an involution, which K1610 had
already established by computation. Odd-order subgroups (orders 7, 9, 21, 25,
27, 35, 45, 49 ...) remain computational, and the closed form gives nothing for
them.

The involution parity lemma itself — `(q+1)²` invariant lines, one point of each
cap on each, and `S` containing exactly one cap — is K1610 (9). What is new here
is the closed-form size count `m = (α+β)(q+1)/2`, the `q ≡ 1 (mod 4)` condition,
the stabiliser corollary, and the `q = 5` construction.

## Prime `q` only

`w37.py` does arithmetic modulo `q`, which is a field only when `q` is prime, so
the computational checks cover `F_p` for `p = 3, 5, 7`. The theorem itself only
needs `q` to be an odd prime power. A `q = 9` probe (which would give a second
realised instance of the exception) was written and dropped: the builder's point
count assertion fired with `821 != 820`, because `3` is not a unit modulo `9` and
the normalisation silently produced the zero vector. Reaching `q = 9` needs a
real `F_9`, and no `F_9` result is claimed here.

The `q = 7` Singer census (`2^16` subsets) and the four-partition it reveals are
reproductions of K1653/K1695/K1697, kept as calibrations: the implementation
must reproduce `4 / 6 / 4` before its negative results are worth reading.
