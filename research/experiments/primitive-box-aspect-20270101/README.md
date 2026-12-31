# Primitive Gaussian multipliers at a fixed box aspect ratio

## Statement and scope

Let P be a fixed finite, noncollinear subset of Z², and let k be the number of edges of its convex hull. For z=a+ib≠0 let W(z), H(z) be the coordinate spans of zP (not counts of lattice sites). A multiplier is *primitive* here when gcd(a,b)=1, not when it has Gaussian norm one. For fixed coprime positive integers w,h set
`C(t)=#{z primitive: (W(z),H(z))=t(w,h)}` for integers t≥1. Directional multipliers are counted separately, even if they yield equivalent images by symmetry or translation.

Partition the nonzero plane by the rays at which any of the four supporting vertices changes (ties on each ray treated separately). There are at most 4k rays, with at most 4k open sectors, whose walls are rational rays. On each open sector W=A·z, H=B·z for integer row vectors A,B and W,H>0. For every rank-one open sector with B=(h/w)A, let g=gcd(|A₁|,|A₂|)>0 and d=g/gcd(g,w). There exist rational constants α<β (depending only on the sector and choice of unimodular coordinates described below).

**For all sufficiently large t, C(t)>0 iff d divides t for at least one such sector.** If there are no such sectors only finitely many t can occur. Away from these open sectors there are at most 8k primitive multipliers in total across all t (at most one per open full-rank sector and boundary ray).

For a contributing open sector, if d∤t the count is zero; if d∣t, write n=tw/g. Its exact count is
```
sum_{e|n} μ(e) [ceil(β n/e) − floor(α n/e) − 1]
= (β−α) φ(n) + O(2^{ω(n)}).
```
The bound on the absolute error is 2^{ω(n)}. Summing sector-specific contributions and the finitely many other directions gives C(t). Only sectors with the prescribed aspect ratio are used; no universal implication that the aspect ratio of every cyclic template produces an infinite family.

## Proof

The support changes occur when the maximization direction crosses an edge normal, hence at most 4k angles for the four coordinate directions, all determined by integer edge vectors. Between them the chosen four extreme vertices are constant. If z=(a,b), the spans are A·z and B·z with A=(d_x,−d_y), B=(e_y,e_x) for horizontal and vertical supporting chords d,e.

Outside the origin each open sector is a cone. Both spans are continuous and strictly positive on each nonzero ray because P is noncollinear. Full rank implies z=tM⁻¹(w,h), where M has rows A,B. Positive integer multiples of a fixed rational vector have at most one primitive point on a fixed oriented ray, and a boundary ray likewise has at most one. Rank one implies B=cA with c>0; if c≠h/w there are no solutions in this sector. Thus only matching rank-one open sectors can provide infinitely many t.

In a matching rank-one sector gcd(A)=g. Bezout extends the primitive row A/g to a two-by-two integer matrix U with determinant ±1; let (n,s)=Uz. The first coordinate is n=tw/g, an integer exactly when g∣tw. The second coordinate s is integral, and unimodularity means gcd(a,b)=gcd(n,s). The two bounding rational rays of the open sector, upon intersection with A·z=tw, bound the second coordinate by αn<s<βn. The intersection is bounded since both extreme rays have strictly positive W; nonempty interior gives α<β. For each divisor e of n, the count of multiples of e in this interval is ceil(βn/e)−floor(αn/e)−1. Inclusion-exclusion with the Möbius function yields the exact formula. Replacing each summand in brackets by its interval length changes it by at most 1. Thus the main term is (β−α)n sum_{e|n} μ(e)/e=(β−α)φ(n), and the error is at most sum_{e|n}|μ(e)|=2^{ω(n)}.

For n≥1 the ratio φ(n)/2^{ω(n)} is ∏_{p^v∥n} p^{v−1}(p−1)/2. Its bounded sublevel sets are finite: only the p=2 factor can be smaller than 1 and is at least 1/2, the p=3 factor is at least 1, other prime factors grow with prime and every exponent gives growth. Hence this ratio tends to infinity, and every sufficiently large admissible n has positive count. There are finitely many sectors, so taking a common threshold and removing the finitely many full-rank/ray exceptions gives the statement.

Another exact identity independently follows from ordinary multiplier counts M(t): unique positive gcd r of (a,b) yields M(t)=∑_{r|t} C(t/r), since spans scale with r and gcd(w,h)=1. Thus C(t)=∑_{r|t} μ(r) M(t/r). This is the standard visible-lattice-point Möbius inversion applied to the support-fan structure, not a claim of academic priority or a new complexity bound on prime factorization.

## Example

For the cyclic pentagon P={(±5,0),(0,±5),(3,4)}, W=H=10m iff, up to four quarter rotations, z=m+ib with −m/2≤b≤m/3. To see this choose the unique quarter rotation with m>0 and −m≤b<m. The diamond alone has both extents 10m. The fifth point has coordinates (3m−4b,4m+3b); it increases the horizontal span exactly for b<−m/2 and the vertical span exactly for b>m/3. The two conditions never occur together; neither causes the opposite lower extent to cross −5m. So equal extents require both failures. This gives exact primitive count at 10m as 4#{b∈Z:−⌊m/2⌋≤b≤⌊m/3⌋, gcd(m,b)=1}; zero for other square extents. By inclusion-exclusion this is
`4 ∑_{e|m} μ(e)(⌊m/(2e)⌋+⌊m/(3e)⌋+1) = (10/3)φ(m)+O(4·2^{ω(m)})`.
For the closed interval, each divisor's floor-sum differs from its length by at most 1. The quarter-rotations do not duplicate any multiplier.

A rectangle P={(0,0),(2,0),(2,1),(0,1)} gives W=2|a|+|b|, H=|a|+2|b|. Each quadrant has rank two, so at a fixed reduced aspect ratio direction is fixed up to finitely many signs and only one scale is possible for primitive solutions. By contrast the diamond {(±1,0),(0,±1)} has W=H=2 max(|a|,|b|) and the primitive count on each square boundary is 8φ(m) for W=H=2m, including m=1. These examples illustrate both possibilities, not all possible cyclic types.

## Reproducibility and limits

- `check.py`: 54,864 primitive multipliers in [-150,150]^2 for the pentagon, direct coordinate-span comparison against the interval formula at every square size 1..1500; coverage by W,H≥10 max(|a|,|b|).
- `independent.py`: 57,600 exact extent-pair checks (four cyclic templates, W,H≤120) using direct coordinate spans and Möbius inversion of *all* multiplier counts, plus diamond/rectangle contrasts and pentagon closed interval m=1..2000. Coverage: each tested template has a pair with Euclidean distance≥2; any multiplier outside [-120,120]^2 would yield that pair at distance >240, impossible within a 120×120 span box. These finite checks do not prove the general statement; the proof above does.
- Fixed template, directional direct integer multipliers only. Neither all integer embeddings of arbitrary templates nor counts of positions/symmetry or game outcomes. Arithmetic summation may require factoring n, and no complexity improvement for general board solving is asserted.
