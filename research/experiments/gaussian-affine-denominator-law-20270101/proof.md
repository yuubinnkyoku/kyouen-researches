# Gaussian congruences and exact joint denominator law for rational affine similarities

Let R=Z[i], with norm N. Each map f_j(z)=(a_j z+b_j)/c_j or (a_j conjugate(z)+b_j)/c_j, a_j,c_j nonzero in R. Let d_j(z) be the least positive integer clearing both coordinates of f_j(z). We study square-box natural density on z∈R. In the reversing case conjugate all three coefficients; conjugation of the output does not change d_j. Thus it suffices to treat the first form.

For positive integer thresholds s_j, put g_j=gcd(s_j a_j,c_j), m_j=c_j/g_j. The condition d_j(z)|s_j is precisely c_j|(s_j a_j z+s_j b_j). It is impossible unless g_j|s_j b_j; otherwise it defines the coset z≡r_j mod m_j, with r_j=−u_j s_j b_j/g_j for a Bezout coefficient u_j satisfying u_j s_j a_j+v_j c_j=g_j.

A finite family of these congruences has a solution if and only if each individual is possible and gcd(m_j,m_l)|r_j−r_l for each pair. Indeed, for each Gaussian prime choose a row of largest exponent there, whose residue restricts to each smaller one by pairwise compatibility; ordinary coprime CRT then combines the selected prime powers. If solvable all solutions are exactly one coset modulo m=lcm_j m_j, with density 1/N(m), since multiplication by m gives a Z-lattice of index N(m). Otherwise density is zero. This includes inert and ramified primes and arbitrary affine offsets; it does not presuppose integer centers or reflection normals as in K8180/K8182.

## Exact joint probability law

Let M=lcm_j N(c_j); all d_j divide M. These divisibilities are determined on R/(M), whose uniform residue model gives exactly the natural density. For a rational prime p|M, E=v_p(M), define F_p(e_1,...,e_t) as the preceding simultaneous density with s_j=(M/p^E)p^{e_j}; set it to zero if any e_j<0. This is the cumulative law P(v_p(d_j)≤e_j all j). The conditions determining the p-adic exponent tuple depend only on z modulo p^E. The integer CRT across p gives independent such tuples (not necessarily independence between maps for a fixed p). Therefore for d_j|M the exact density for the tuple (d_1,...,d_t) is

∏_{p|M} ∑_{ε∈{0,1}^t} (−1)^{sum ε} F_p(v_p(d_1)−ε_1,...,v_p(d_t)−ε_t).

This follows by differencing the cumulative law on each coordinate, then multiplying independent prime factors. Tuples outside the divisor box have mass zero.

## Exact single-map support

For each Gaussian prime π dividing c define A=vπ(a), B=vπ(b) (infinity if b=0), C=vπ(c), q=N(π), h=vπ(p) where π|p. Let z vary uniformly modulo the relevant Gaussian prime powers. For S=h e, e=v_p(s), when B<A the numerator always has valuation B; its threshold factor is 1_{S≥max(0,C−B)}. When A≤B, divide numerator by π^A; coefficient is a unit, so the threshold factor is q^{-max(0,C−A−S)}, independent of the affine offset. Multiplying over π|p gives F_p(e).

Consequently the smallest attainable exponent l_p is max_{π|p,B<A} ceil(max(0,C−B)/h), with empty max zero. The largest attainable exponent u_p is max_{π|p} ceil(max(0,C−min(A,B))/h). The CDF is zero for e<l_p and one at e=u_p. For l_p≤e<u_p there is at least one unfixed factor with C−A−he>0; otherwise u_p≤e (the fixed factors have already saturated). Hence F_p(e+1)>F_p(e), and every exponent in [l_p,u_p] has positive mass. By rational-prime CRT the exact support is every integer d with D_min|d|D_max where D_min=∏p^l_p and D_max=∏p^u_p=lcm(denom(a/c),denom(b/c)). This does not imply interval support jointly across maps.

All claims concern natural densities, not finite boxes or game/board bounds. The arithmetic is standard Euclidean-domain CRT and Möbius differencing, not asserted as literature priority.

## Audit

check.py enumerates direct rational-coordinate denominators over each full integer period M×M, compares Gaussian gcd/CRT density, single-map interval support, per-prime inversion and exact joint factorization against count tables. Deterministic seed; small arbitrary magnitudes including reversing maps, nonprimitive triples and nonunit rotation scaling. See output.txt.

For example, let R(z)=(2+i)z/(2-i) and R'(z)=(2-i)z/(2+i). Then each maps a density 1/5 of lattice inputs to lattice outputs; their simultaneous integral-output density is 1/25, whereas two copies of R have density 1/5 and R together with ((2+i)z+1)/(2-i) has density 0. Thus the ordinary denominator alone cannot determine joint compatibility. Both R and R' are rotations. The same framework includes anti-similarities by conjugating their output.

Independent audit (independent.py): 354 arbitrary groups, 545179 direct threshold period points, 109 incompatible groups, with rational rotations as fixed cases. A separate explicit Gaussian-prime valuation check verifies 210 single maps, 570 local thresholds and the claimed support endpoints, including inert, ramified and split Gaussian primes. The two tests use independently written direct-coordinate enumeration and Gaussian gcd calculations. Both scripts are standalone Python and do not launch any game search.
