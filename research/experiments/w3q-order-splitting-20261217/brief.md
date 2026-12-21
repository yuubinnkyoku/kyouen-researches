# Round 120 brief: two threads, one of which survived

## Where the round started and why the first plan died

Round 119 had just proved that a complex whose facets pairwise share at most one point has
`H_d = 0` for `d >= 2` and free `H_1`, and that every collinearity complex `Lambda(GQ)`
satisfies the hypothesis, so `Lambda ~= vee_{s^2 t^2} S^1`.

The first plan for this round was to transport that whole cap-complex machinery to the line
side by duality: "the cap complex of the dual quadrangle is the partial-spread complex". Two
things killed it before any code was written.

1. `K2059` records that the cap complex of every one of the four classical boards is simply
   connected, proved by Tietze certificates. So a right-angled Artin group reading of
   `pi_1` was dead on arrival, and with it the intended separation tool.
2. `K1971` (sixty rounds earlier) already owns the duality dictionary, the f-vectors of
   `Delta(Q(4,3))`, the maximal-partial-spread censuses and the identification
   `dual(H(3,4)) = GQ(2,4)`. Re-deriving it would have been a wasted round. The computation
   below confirmed the owned numbers exactly, which is the point of an entry gate.

What `K1971` does *not* own is the linearity of the spread complex, which is the second thread
here and the one that produced a theorem-shaped result.

## Thread A: the Smith form of `f(A)` is arithmetic in `Z[x]/(m_A)`

For an integer matrix `A` diagonalisable over `Q` with distinct integer eigenvalues
`lambda_i` of multiplicities `n_i`, and `D = prod_{i<j}(lambda_i - lambda_j)`:

    p not dividing D  =>  coker f(A) (x) Z_(p) = (+)_i (Z/p^{v_p(f(lambda_i))} Z)^{n_i}.

Proof: `x - lambda_i` are pairwise comaximal in `Z_(p)[x]`, so CRT splits `O_(p)` into a
product of discrete valuation rings; a finitely generated torsion-free module over such a
product is free on each factor with rank equal to the isotypic rank `n_i`; `f(A)` acts on the
i-th factor as `f(lambda_i)`. This is standard algebra and is not claimed as new. What it
buys here is a *no-go*:

> For a `k`-regular graph the Laplacian has `f(lambda_i) = k - lambda_i = lambda_1 - lambda_i`,
> which divides `D` for every `i`. So no prime is ever off the discriminant, and the theorem
> can never shortcut a sandpile Smith normal form.

That is the honest explanation of why twenty rounds of exact Smith forms on these boards were
irreducible, and it turns `K2498`'s prime-support bound into the statement that the bound *is*
the discriminant `(k-r)(k-f)(r-f) = (st+1)(s+1)(t+1)(s+t)`, not an artefact of having three
eigenvalues or of the Gram matrix being a Gram matrix.

## Thread B: the spread complex is linear only at `q = 2`

The spread complex's facets are spreads, i.e. sets of lines, so round 119's hypothesis becomes
"two spreads share at most one line". Measured: `q=2` gives `{1: 15}` (linear), `q=3` gives
`{1: 360, 4: 270}`, `q=5` gives `{1: 15600, 6: 29250}`. The closure is unconditional:

    sum over lines C(m_L, 2) = sum over pairs |X cap Y|,   and 1440 > 630 = C(36,2).

So the round-119 criterion is *not* duality invariant, and the doily — the single linear case —
is exactly the board that would have produced a false general theorem.

## What the audits changed

Three independent audits ran (a subagent referee that rebuilt every board from its definition,
plus `opencode` deepseek and muse models). They converged with the computation and with each
other on thread B, and they supplied the literature anchors (Tallini's `q^2-q+1` partial-ovoid
bound; Ball's `1 mod p` ovoid-ellipse intersection; Ball-Govaerts-Storme for `q` an odd prime;
Brouwer-Wilbrink's 200 ovoids of `Q(4,2)`; rosettes and fans). They also corrected me on
three points recorded in `audit.md`: the strict spread complex is a proper subcomplex of
`Delta(GQ*)`, `Delta` is not a Dowker complex so "Dowker duality fails for `Delta`" is a
non-statement, and an earlier corpus number (a link f-vector entry, 936) is wrong; the correct
value is 945.
