# Integral tangent lines of a rational lattice-point circle

Translate a given lattice point to the origin. Write the center as U/q=(u,v)/q, where q>0, gcd(u,v,q)=1, U≠0, and M=u²+v². Radius is √M/q. Count **distinct rational-direction tangent lines which meet the integer lattice**, by the length of their primitive integer normal n; this is not a count of lattice contact points. Any such line can be uniquely oriented outward, n·x=c, n·U/q<c.

## Finite-residue test and parametrization

Every rational point on the circle is the second intersection with a line through 0 with rational direction w=(s,t), gcd(s,t)=1, w modulo ± (the case of the tangent at 0 is included). Put S=s²+t², A=U·w and V=2Aw−SU. Substitution in the circle equation q|x|²−2U·x=0 gives the contact point X=2Aw/(qS). Then X−U/q=V/(qS) and |V|²=M S², so V is nonzero. Let g=gcd(Vx,Vy). The outward primitive normal n=V/g gives intercept c=n·X=2A²/(qg); here V·w=AS. A line with primitive integer normal meets the lattice iff its intercept is integer (Bézout). Hence the exact condition is qg | 2A². Conversely, any tangent meeting the lattice with an integer normal has rational contact point (orthogonal projection of the rational center). It arises once modulo ±, including X=0 (w perpendicular to U). Different contact points give distinct lines. Lines through two or more lattice points necessarily have a primitive integral normal; throughout, only tangent lines with a rational direction / primitive integral normal are counted. Tangent lines with irrational slope through a single lattice point are outside this definition.

In Gaussian notation V=(s+it)² conjugate(u+iv). Multiplying by u+iv shows g divides M(s²−t²) and 2Mst. The two factors s²−t² and 2st have gcd 1 or 2 for primitive w, hence g|2M. Set L=2qM. For a unimodular residue r=(s,t) mod L (gcd(s,t,L)=1), define
g_r=gcd(Vx,Vy,2M), using any representative. This is independent of representative, and equals g for every primitive lift. Because qg_r divides L, eligibility qg_r|2A² is a finite residue test. Let R be the eligible unimodular residue classes. No factorization of w or unbounded search for g is necessary.

R is nonempty: take the primitive perpendicular direction to U, yielding A=0 and the tangent at the known integer point. Every residue of R admits primitive representatives in every open angular interval, as also follows from the sector analogue of the count below. In particular infinitely many rational-direction, lattice-meeting tangent lines exist, even if the circle itself has only one lattice point. Normal direction is the parameter angle doubled and rotated by a fixed angle, so the limiting distribution of outward normal angles is uniform.

## Exact linear asymptotic in normal height

Fix the circle. For a primitive lift in residue r, |n|=√M S/g_r. Thus |n|≤H iff |w|²≤Hg_r/√M. For any unimodular r modulo L, primitive pairs in the disk |w|≤T have count
π T²/L² · ∏_{p∤L}(1−p⁻²) + O_L(T log(2+T)).
Indeed Möbius inversion of gcd(s,t)=1 involves only d coprime to L, 1≤d≤T; w/d in its unique residue modulo L has disk count π(T/d)²/L²+O_L(T/d+1), by covering the disk with squares of side L and bounding the boundary strip. Summing errors gives O_L(T log(2+T)), and truncating the absolutely convergent main series contributes O_L(T). For a fixed angular sector the same proof replaces π by half the sector angle; this proves angular density.

Summing over R, dividing by two for w and −w, and substituting the disk radii yields
```
N_C(H) = [π/(2 L² √M) · ∏_{p∤L}(1−p⁻²) · Σ_{r∈R} g_r] H
         + O_C(√H log(2+H)).
```
The constant is explicit positive, so Θ_C(H). The factor can alternately be written 3/(π√M) times Σg_r/(L²∏_{p|L}(1−p⁻²)). Translation by a lattice point changes c by an integer and preserves normal height. This is a fixed-circle asymptotic, not uniform as q or M vary.

Unit circle centered at (1,0): L=2, weight sum 1+1+2=4, constant 4/π. Circle centered at (1/2,0), radius 1/2: L=4, only opposite-parity primitive pairs eligible; 8 unit weights, constant 2/π. For center (1/q,0) with odd prime q, g≤2 and the test reduces to q|s. Mod q this is q−1 out of q²−1 primitive residue choices, independent of parity by CRT. Thus its linear constant is 4/[π(q+1)]; eligible primitive parameter fraction 1/(q+1). For odd q≥3 the circle has only one lattice point, since it lies in 0≤x≤2/q and |y|≤1/q. This shows angular density need not imply many lattice contact points or a uniform positive eligibility fraction as q grows.

## Scope and checking

The identity uses standard rational parametrization, Bézout, Möbius inversion, and lattice counting in disks. The finite residue test and weighted height asymptotic are proved for the specified scope; no claim of priority. The direct verifier uses signed primitive normals and the exact squared-distance equation, independently of the chord parametrization; it compares complete eligible line sets, also checking the finite residue test and special-case constant. No game positions, solver performance or finite-board implications are asserted.
