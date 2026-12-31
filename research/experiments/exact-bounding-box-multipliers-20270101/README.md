# Exact bounding box census of Gaussian multipliers (2027-01-01)

## Scope
Fix finite noncollinear P⊂Z² (in particular a fixed concyclic template), with k hull edges. Count oriented nonzero Gaussian multipliers z=a+ib rather than translations, primitive multipliers, or symmetry-reduced images. W,H are positive integer coordinate extents, not grid point counts. Let M_P(W,H) be that count.

## Proposition
There is a set E_P of at most 4k positive rational aspect ratios so that H/W outside E_P implies M_P(W,H)≤4k, at every scale. On any fixed rational aspect ray (W,H)=t(w,h), with primitive positive w,h, the count is a quasipolynomial in positive integer t of degree at most one. Away from E_P the degree is at most zero. Linear growth can actually occur even for a non-square concyclic pentagon.

## Proof
Rotate the four axis support directions around the convex hull. Breakpoints are where any direction is normal to a hull edge, hence at most 4k distinct rays in multiplier space. Equivalently, for an edge (dx,dy) rays are the four quarter-turns of (dx,-dy); rational and independent of dimensions. Assign each ray to its following angular sector; continuity of support values legitimates using the interior sector formula on the assigned boundary. The four quarter-turn symmetries ensure each angle gap ≤90°, hence each sector is convex.

Within a sector let d and e be the original support chords from minimum to maximum x and y of zP. W=A·(a,b), H=B·(a,b) where A=(dx,-dy), B=(ey,ex). det(A,B)=d·e. If nonzero, the dimensions specify at most one multiplier, found from the 2x2 matrix inverse; reject if not integral or outside the sector. If zero, the nonzero rows are rationally proportional and the scalar is positive (both widths positive on nonzero rays of a noncollinear hull). Such a sector contributes only for its fixed rational ratio H/W. This proves the 4k bound and identifies E_P via orthogonality of simultaneously active support chords.

For scale t along any fixed aspect ray, nonsingular candidates are t times a fixed rational point, with chamber membership invariant and integrality periodic. A matching singular sector cuts the positive width line at rational endpoints on its two rays. With g=gcd(A1,A2), the width equation needs g|tw; otherwise zero. Choose an integer v with A·v=g; then z=(tw/g)v+j(-A2,A1)/g for j∈Z. The sector restricts j to an interval with endpoints rational multiples of t and one end excluded. Difference of floors/ceilings yields a degree ≤1 quasipolynomial (period includes divisibility condition), equivalent to rational half-open line segment Ehrhart count. Summing disjoint half-open sectors counts each ray exactly once, no correction. This provides O(k) chamber/interval evaluations after the fan and coefficients are prepared (not O(k) bit operations for arbitrarily large W,H).

## Examples
The diamond [(1,0),(0,1),(-1,0),(0,-1)] has W=H=2 max(|a|,|b|). The count is 4W for positive even W=H and zero otherwise.

For the concyclic non-square pentagon P={(±5,0),(0,±5),(3,4)}, normalize multiplier by a quarter-turn to a>0, -a≤b<a. Cardinal points give both extents [-5a,5a]. The fifth point has coordinates 3a-4b and 4a+3b; neither below -5a, first exceeds 5a iff b<−a/2 and second iff b>a/3. They cannot both exceed 5a. Thus W=H iff both extents remain 10a. The number of distinct multipliers is exactly 4(floor(a/2)+floor(a/3)+1) when W=H=10a, and zero on other positive diagonal dimensions. No symmetry quotient was taken.

## Independent finite checks
check.py compares chamber census with direct brute force at W,H=1..30 for the diamond, pentagon and a non-square rectangle. 2700 dimension pairs agree; output.txt records totals. audit.py uses independently constructed convex hulls and tests chamber membership/linear formulas against direct coordinate transforms for 3122 cyclic fixtures sampled from integer norm shells 5,25,50,65,85,125,169,185; 699328 multiplier tests, 320372 nonexceptional dimension pairs in the bounded multiplier range, maximum observed count 12; 3969 exceptional pairs. Also brute enumerates pentagon diagonal 1..1000, matching the formula. The bounded audits support arithmetic implementation, not proof of the universal bound.

## Context and limits
K8255 already computes translation-weighted counts F(U,V)=Σ_z(U−w_x(z))_+(V−w_y(z))_+. The exact-width count is the mixed centered second difference in both dimensions at (W,H). Thus simple computability is not new. Here the result of interest is the hull-size multiplicity bound, exceptional ratios from support chord orthogonality, and explicit pentagon growth. K8256 concerns a fixed height and cumulative placement threshold instead. No result for unrestricted template sets, whole-board counts, or game outcomes.

Standard methods: rotating calipers (Toussaint 1983, https://www-cgrl.cs.mcgill.ca/~godfried/publications/calipers.pdf) and Ehrhart counting of rational polytopes (Beck, https://matthbeck.github.io/papers/quasipol.slides.pdf). The geometric support partition and 1D quasipolynomial method are classical; no claim to priority of the exact specialization.
