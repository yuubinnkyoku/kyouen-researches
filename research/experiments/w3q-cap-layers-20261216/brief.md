# Round 123 brief — the layers of the cap complex, split by span

Audit this adversarially. Break the statements, find prior art, and say which of the
four claims is already published. Do not be polite about the framing.

## Setting

A cap in a polar space is a set of points with every off-diagonal Gram entry non-zero
(round 121's Rank Lemma, `K2512`). Equivalently it is an independent set of the
*collinearity* graph, i.e. a partial ovoid. Boards here are built from explicit forms:
`W(3,q)` from a symplectic form, `H(3,q^2)` from a Hermitian form, `Q(4,q)` from the
quadric `x0^2 + x1x2 + x3x4` (odd q only), and `GQ(2,4)` as the line side of `H(3,4)`.
Every board is checked against the `GQ(s,t)` point-graph parameters
`v = (s+1)(st+1)`, degree `s(t+1)`, `lambda = s-1`, `mu = t+1`.

Write `N_k` for the number of caps of size `k`, `n = (q+1)(q^2+1)` for the number of
points of `W(3,q)`, and `P = (q^2+1)(q^2+q+1) - (q+1)(q^2+1)` for the number of
non-degenerate 2-spaces.

## Claim 1 (two-block closed form, k = 2 and k = 3)

    N_k(W(3,q)) = P * C(q+1,k) + n * C(q+1,k) * (q^k - q^2)        for k = 2, 3

with the two terms being the caps whose span is a non-degenerate 2-space and the caps
whose span is a 3-space with 1-dimensional radical. Verified against the published
values at q = 2, 3, 4, 5 and against fresh enumeration at q = 5 and q = 7.

Check specifically: (i) at a 3-space `U = p^perp` with radical `<<p>>`, is it true that
any choice of `k` of the `q+1` fibres and one point from each is a cap, i.e. that two
points in different fibres are always non-orthogonal? (ii) is subtracting
`C(q+1,k) * q^2` the right correction for the caps lying in one of the `q^2`
non-degenerate planes inside `U`, or does a cap with 2-dimensional span sit in more
than one such plane? (iii) does the argument need char 2 separated? (iv) does the
formula survive at `k = q+1`, where I claim it fails (see Claim 2)?

## Claim 2 (where the third block enters)

For `W(3,q)` and `k <= 3` exactly two blocks occur. The block "span is 4" is empty for
`k <= 3` and non-empty at `k = 4`: `30, 6480, 285600, 5070000` at `q = 2,3,4,5`. So the
`k = q+1` case fails: at `q = 3, k = 4` the blocks are `2x2: 90`, `3x2: 2880`,
`4x4: 6480`, summing to `9450`.

Is the failure at `k = 4` really the first one, or is there a `q` where the two-block
formula already fails at `k = 3`? I believe not, since 3 points span at most 3
dimensions, which makes the claim a dimension count rather than a result — say so if
you agree.

## Claim 3 (the Hermitian deviation)

For `H(3,q^2)` the block `3x3` (span a *non-degenerate* 3-space, impossible for an
alternating form) exists already at `k = 3`:

    H(3,4)   k=3:  2x2: 240   3x2: 2160   3x3: 2880      (sum 5280)
    H(3,9)   k=3:  2x2: 22680 3x2: 725760 3x3: 1632960   (sum 2381400)

and the total `3x3` count on `H(3,4)` over all sizes is `18160`, which agrees with
`K2513`. So the closed form of Claim 1 cannot hold on a Hermitian board, and the
missing term is exactly this block. Is the `18160` agreement a coincidence of
definitions, or the same object?

## Claim 4 (positivity of the cap polynomial)

With `Z(lam) = sum_k N_k lam^k` computed from the six spectra built here, `Z` is
strictly log-concave on all six, but real-rooted on only one (`GQ(2,4)`, i.e. the line
side of `H(3,4)`). Number of real roots: doily 3/5, `W(3,3)` 5/7, `H(3,4)` 5/9,
`Q(4,3)` 6/10, `GQ(2,4)` 6/6. The point graphs are not claw-free, so
Chudnovsky–Seymour does not apply. Are the Sturm counts right? Is log-concavity here
implied by some theorem I have missed?

## Prior art I need judged

1. Closed forms in `q` for the number of `k`-caps of `W(3,q)`, `k = 2,3`. The corpus
   says UNOWNED (`K2513` has a stratum formula checked only at `q = 3`; `K2512` has a
   negative result for a naive fibre count). Is it in the literature?
2. `H(3,q^2)`'s `3x3` stratum at `k = 3` and its count.
3. Log-concavity / real-rootedness of the independence polynomial of the point graph
   of a generalized quadrangle — is anything known?

## What I want from you

The single weakest link, in one sentence, then the detailed objections. If a claim is
just a dimension count dressed up, say that too.
