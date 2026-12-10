# Round 77 — exact integral homology of the links, and the two traps on the way

2026-12-11. Experiment `research/experiments/w33-link-spheres-20261211`.

## Why this round

Round 76 closed every link of `M(W(3,3))` except the dimension-5 vertex link, and
its own limit section named the reason: Smale needs `H_2(L;Z)`, the integral
computation is a Smith normal form of a 936 × 1728 boundary matrix, and the
fallback was a scan of the 25 primes up to 97. That is a limit of the *method*.

The first idea was to replace the scan with a perfect discrete Morse matching —
one critical cell in the top dimension, no coefficients, checkable in one pass.
That idea failed, and the failure is the more useful record.

## The perfect matching does not come out

Quota matchings exist. Once the target critical vector is fixed at
`(1, 0, ..., 0, 1)`, the identity `f_d = c_d + p_d + p_{d+1}` determines the
number of pairs at every level, so the matching is not a free choice of how much
to match. Building it needs three corrections, each found by a control:

1. **One critical cell is impossible.** The tetrahedron boundary refused. `χ(S^d)
   = 1 + (-1)^d`, so a single top cell can only certify a sphere when `d` is odd;
   the CW model needs its base 0-cell. The target is `(1, 0, ..., 0, 1)`.
2. **Greedy per level dead-ends.** At the bottom level 26 edges were asked for 26
   distinct vertices, which requires the 26 edges to be pairwise disjoint — a
   random 26 of 243 are not. Replaced by maximum matching plus trimming to quota.
3. **The sweep direction matters.** Bottom-up, the top level arrives last and
   matches 330 of the 503 cells it needs. Top-down, the bottom level arrives last
   and matches 20 of 26. Both ends are tight, so the sweep runs inwards
   (1, top, 2, top-1, ...) with a lookahead that spends the faces whose own
   sub-faces are nearly used up.

After all that: 31 of 40 attempts build a matching, and **0 of 40 are acyclic**.
Every built matching has a closed V-path. So the round does not claim a perfect
Morse function; the search code stays in `sphere.py` because the quota identity
is what the compression argument rests on, and because a failed search is a fact
about the method.

## The route that worked

Round 66's Morse differential plus the invariant factors of the compressed
matrices. Exact at every prime, no scan. The largest block for the vertex link is
342 × 199 and the arithmetic takes 2.5 s.

One trap here too: round 66's `low` maps a *lower face* to its paired coface, not
the reverse. With the reverse, the tetrahedron boundary compressed to two points
and reported the homology of a contractible space — a wrong answer that looks
clean. The control caught it before any claim was made.

## What is now exact

- All 37,084 nonempty links, individually: integral homology of a sphere of the
  right dimension, no torsion.
- `M(W(3,3))` is a closed topological 6-manifold. Round 76 could say this only
  "provided `H_2(1/27) = 0`"; round 72 only that it was a closed orientable
  pseudomanifold with `χ = 4`.
- `RP²` gives `H₁ = Z/2` and `RP² ∨ S¹` gives `Z + Z/2`, so the machinery is
  known to see torsion. Without that control, "no torsion" would say nothing.

## Left for later

- `M(W(3,3))` and `Δ(W(3,3))` themselves. 39,964 faces with a greedy matching is
  far from round 66's 1,132 critical cells, and `boundary_matrices` did not finish
  in 280 s. The route is round 66's matching, not this round's greedy one.
- `build.py` refuses to regenerate `research/knowledge/generated/` while the
  corpus has pre-existing errors (3,134 of them, none from this lane), so the two
  new items are not yet in the generated index. Nothing was hand-edited.
