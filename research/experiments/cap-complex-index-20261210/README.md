# The index: the invariant class is 12 times the primitive generator

Round 74. Round 73 computed

    <z^3, [M]> = -1728

for the `PSp(4,3)`-invariant integral 2-cocycle `z` of `M = M(W(3,3))` and left
the index open: `[z] = k*a` for a generator `a` of the free part of
`H^2(M;Z) = Z`, with `|iota| = |<a^3,[M]>|` in `{216, 27, 8, 1}`. This round
computes `k` and closes the question.

## The method, which is the point

`k` is squeezed between two bounds that come from different worlds and cannot
produce each other's answer:

- **Below**, by `p`-adic lifting in the cochain complex. If `z - delta(b) = p^e w`
  holds in exact integers then `[z]` is divisible by `p^e`. Each step is one
  sparse elimination of the 3240 x 540 system `delta(b') = w (mod p)`, and each
  step is *checked as an integer identity* before it is used, so a solver bug
  cannot survive the check.
- **Above**, from the top self-intersection. `[z^3] = k^3 [a^3]`, so
  `k^3 iota = -1728` with `iota` an integer, hence `k^3 | 1728`, hence `k | 12`.
  This uses the Alexander-Whitney cube and the fundamental cycle, and never
  touches the lifting.

The lifting reaches `4 | k` (values `2, 2, 0, 0` at `p = 2, 3, 5, 7`) and the
cube relation caps `k` at 12. So **`k = 12` and `iota = -1`**.

The lift also produces

    w = (z - delta(b))/12,

an integral 2-cocycle whose class is the primitive generator; `w` takes values
in `{-2,-1,0,1}` on 1,487 of the 3,240 triangles and has content 1. Evaluated
directly by Alexander-Whitney against `[M]`,

    <w^3, [M]> = -1.

**That is a consistency check, not an independent test of `k`.** For any
integral `b` and any `k` dividing `z - delta(b)` entrywise, every term of
`(z - delta b)^3 - z^3` carries a coboundary factor, and a coboundary pairs to
zero against a cycle because `<delta(phi), C> = <phi, dC> = 0`. So
`<w^3,[M]> = <z^3,[M]>/k^3` holds for *every* admissible `k`: had the ladder
stopped at `k = 6`, the same check would have reported `-8` and passed. What it
does catch is a `b` that leaves `z - delta(b)` indivisible, or a `w` that is not
a cocycle. `k = 12` rests on the two bounds alone.

The two bounds are independent of each other, not of everything: the upper one
reuses round 73's Alexander-Whitney implementation (pinned there by the 3x3
torus calibration -- primitive pair `-1`, tripled pair `-9` -- and by a Leibniz
gate on a cochain that is not a cocycle), and the lower one uses this round's
lattice code (pinned against dense elimination and the torus fixtures).

## What it says

`H^2(M;Z) = Z*a` with `<a^3,[M]> = -1`. Then

- `a^2` generates `H^4(M;Z)`: if `a^2 = m b` then `a^3 = m (a b)` and
  `-1 = m <a b,[M]>`, so `m = +-1`. The integral ring is `Z[a]/(a^4)` in even
  degrees;
- the classifying map of `a` is `f : M -> CP^3` (it exists because
  `dim M = 6 = dim CP^3`), and `deg f = <a^3,[M]> = -1`;
- `f^*` carries `c^i` to `a^i`, a non-zero class in every even degree, and for
  every coefficient ring in which `H^*(M;R)` is the CP^3 ring `f` is an
  `R`-homology equivalence.

`beta_k(M;F_p) = (1,0,1,0,1,0,1)` for every prime `p <= 97` (`betti.py`), and
the rational ranks are round 66's. So `M` and `CP^3` are homotopy equivalent
after inverting the primes up to 97; the only thing that could still separate
them is torsion of order divisible by a prime above 97, which would have to sit
in `H_3` (the odd degrees `1` and `5` are forced to vanish, `H^5` by Poincare
duality and `pi_1 = 1`).

## A negative result about witnesses

When a lift fails, the solver returns a cochain `y` with `y^T delta = 0 (mod p)`
and `<y,w> != 0`. It is a 2-cycle only *mod p*, so `<y,delta(b)>` is divisible
by `p` but not by `p^e`, and the integral identity `<y,z> = p^e <y,w>` -- which
this round's first draft asserted -- **fails for `e >= 1`**.

What the witness does establish is the mod-`p` statement, which is enough:
`w` is not a coboundary over `F_p`, so `[z] = p^e [w]` with `[w] != 0` and
`v_p(k) = e` exactly. At `e = 0` the two readings coincide (`b = 0`), which is
why the `p = 5` and `p = 7` witnesses (pairings `1` and `-13`) are genuine
certificates while the `p = 2, 3` ones are not integral pairings. The upper
bound nevertheless comes from the cube relation, which needs no witness.

## Gates

| gate | result |
|:--|:--|
| `f`-vector of `M` | `40,540,3240,9360,13824,10080,2880` |
| `<z^3,[M]>` re-derived | `-1728` |
| lifting | `v_2 = 2`, `v_3 = 1`, `v_5 = v_7 = 0`, each step an exact identity |
| bounds | below `12`, above `12`, asserted equal |
| combined lift `z - delta(b) = 12 w` | verified entry by entry |
| `w` a cocycle | 9,360 of 9,360 4-faces |
| `<w^3,[M]>` recomputed | `-1`, a consistency check only (any admissible `k` gives `D/k^3`) |
| contents | `z` content 1, `w` content 1 |
| `k(z + delta(1))` | `12` (a coboundary must not move it) |
| `k(2z)`, `k(3z)` | `24`, `36` |
| torus fixture | index 1, `3z` gives 3, `4z` gives 4, `6z` gives 6 |
| `partial Delta^4` | an exact cocycle meets no witness (no index is reported) |
| solver | matches dense elimination on 160 random systems, `p <= 7` |
| Betti over `F_p` | CP^3 pattern for all 25 primes `<= 97` |
| tests | 22 pass |
| artifact | `output/index.json`, internal sha256 `9a32376b...`, byte identical over two runs |

## Files

- `lattice.py` — sparse `F_p` elimination, back-substitution, the witness
  construction, the `p`-adic ladder, and the exact-identity check.
- `run.py` — the round-73 pipeline re-run (so the two rounds can disagree), the
  two bounds, the combined lift, the primitive generator, and its cube.
- `betti.py` — the Betti numbers of `M` over `F_p` for `p <= 97`.
- `test_index.py` — 22 tests: the solver against dense elimination, the torus
  fixtures, the exact-cocycle refusal, the node numbers, and a narrow-bound test
  that shows the lifting under-reports if the bound is too small.
- `output/index.json`, `output/index.sha256`, `output/betti.json` — the artifacts.
