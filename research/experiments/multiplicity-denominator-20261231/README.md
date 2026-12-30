# Five points break the cube-root denominator law: occupancy–denominator tradeoff

Let a genuine Euclidean circle of squared radius T=A/B (positive coprime integers) contain m≥2 distinct square-lattice points, with rational centre c and least simultaneous ordinary coordinate denominator q. Rationality is automatic for m≥3. Put κ=2 when v₂(B) is odd and 1 otherwise; D=m(m−1)/2, S=⌊m²/4⌋. Define the stripped numerator F as the product of the full prime powers of A supported on p≡1 mod 4 and p∤q (empty product 1). In particular F≤A.

**Occupancy obstruction.** Uniformly in B,
```
q ≤ √κ · m^(1/(m−1)) · F^[⌊m²/4⌋/(m(m−1))].
```
For odd q an additional factor 1/√2 is valid on the right. There is a further discrete parity refinement below. Thus five *or six* points force q=O(A^(3/10)), not merely O(A^(1/3)); seven or eight give exponent 2/7; the successive exponents tend down to 1/4. Three/four have exponent 1/3 and four are known to attain it (K8251). Upper bounds need not be optimal; this inequality alone does **not** establish exponent 1/4 for any fixed m. An even m threshold may also use any smaller odd m's bound (the refined constants need not decrease monotonically).

**Proof.** Use the numerator-shell lemma [K8252](../rational-radius-numerator-shell-20261231/README.md): choose a reduced Gaussian denominator d for c. The m points correspond to distinct zᵢ∈ℤ[i] of norm A, all congruent to the same unit modulo d. For L=lcm(d,conjugate(d)), chosen up to units, |L|=q/√κ. Write G=gcd(z₁,…,zₘ) in ℤ[i]; put wᵢ=zᵢ/G, n=A/|G|². G is a unit modulo d, so the wᵢ are still in a single unit class modulo d, and all have norm n. By equality of norms and inversion of this class their conjugates are also congruent modulo d. Consequently **L divides every difference** of wᵢ. This argument must be repeated *after* G is stripped: G need not be coprime to conjugate(d).

The wᵢ have Gaussian gcd 1. If a ramified or inert prime divided n it would have a common Gaussian prime divisor in every wᵢ, impossible. If p|q splits, some Gaussian λ|p divides d; this follows from q=lcm in ordinary coordinates, or the valuations of L. Then λ divides no wᵢ. If p divided n its conjugate prime would divide all wᵢ, again impossible. Hence n|F. In particular n is odd, gcd(n,q)=1, and modulo 1+i every wᵢ is a unit. Define H=lcm_G(L,1+i); up to a unit H=q(1+i) for q odd, H=L otherwise. H divides all differences, and now gcd(wᵢ,H)=1 for every i (since n is coprime to 2q). This handles q sharing prime factors with the unstripped A and ramification at 2.

Take a=⌊(m−1)/2⌋, b=m−1−a. Let W be the determinant with i-th row
```
conj(wᵢ)^a, …, conj(wᵢ), 1, wᵢ, …, wᵢ^b .
```
Multiply each row by wᵢ^a and use wᵢ·conj(wᵢ)=n. The column constants yield the exact identity
```
(∏ wᵢ^a) W = n^[a(a+1)/2] ∏_{i<j}(wⱼ−wᵢ).
```
W is nonzero. This is **Ramana’s Vandermonde identity**, not an original identity; see D. S. Ramana, [Arithmetical Applications of an Identity for the Vandermonde Determinant](https://arxiv.org/abs/math/0703286) (2007), Theorem 1, equations (1)–(2). The primary paper also uses congruence divisibility. Here the particular deduction is the rational-centre shell transfer, stripping of Gaussian common factors and parity refinement, not a claim of a new determinant-modulus method. Since all wᵢ are units modulo H and all differences are multiples of H, **H^D divides W** in ℤ[i]. Over ℂ Hadamard's inequality bounds |W|² by m^m n^S, since the column absolute degrees sum to a(a+1)/2+b(b+1)/2=S. Combining gives |H|^(2D)≤m^m n^S. This proves the stated bound and allows n instead of F for a given tuple.

If m is odd conjugating W reverses columns, hence W is a real or purely imaginary Gaussian integer, and v_{1+i}(W) is even. For e=v_{1+i}(H), the refined exact inequality is
```
N(H)^D · 2^[m odd and eD odd] ≤ m^m n^S ≤ m^m F^S .
```
Here e=1 for q odd, and e=2v₂(q)−log₂κ for q even. For odd q and m=3 this reads q³≤(3√3/4)F. This factor is a denominator obstruction, not a claim the constant is achieved.

## Complementary construction: lift multiplicity without changing the centre

For any such circle, write vᵢ=Pᵢ−c for M distinct nonzero radius vectors. Around the *same* centre consider the two sets c+(1±ihq)vᵢ for h any positive integer. These are lattice points (q vᵢ integral), have equal new squared radius (1+h²q²)A/B, and the denominator of this radius stays B because B|q². Same-sign copies never collide. A cross-sign collision implies vⱼ/vᵢ=(1+ihq)/(1−ihq); this function of positive h is injective. At most M² values are forbidden, so 1≤h≤M²+1 suffices for 2M distinct points. This is an existence/count guarantee, not a claim of exact multiplicity.

Applying this s times (fixed s≥0) to the [K8251](../integer-radius-four-point-denominator-20261231/README.md) family with A₀=Θ(q³) gives at least 4·2^s points, the same q, B=1 or fixed B=29, and Aₛ=Θ_s(q^(3+2s)). Thus at ≥5/6 points the optimal exponent lies between 1/5 and 3/10 inclusive; exact optimality remains open. This construction and the upper bound are independent directions. Nothing here asserts a game-solver speedup.

## Exact checks

Run `python verify.py > audit.json` (Python 3 stdlib, deterministic, no new dependencies). Three separate audits:
- Direct Euclidean oracle: for 915 reduced centres (0≤a≤b<q≤18), group all points in [−13,13]² by the integer (qx−a)²+(qy−b)². For 13,870 centre/radius classes with at least three points in that finite window, all 22,615 m-thresholds satisfy the sharpened bound with F, including 525 five-point thresholds and 4,483 ramified classes. Largest q seen on ≥5 points is 18, e.g. c=(1,5)/18, A/B=27625/162. These are window populations, not global exact multiplicities.
- Direct shell oracle: group by Gaussian residues, compute G, then Gaussian Bareiss determinants (no Vandermonde formula used in determinant computation). Check H^D divisibility, Ramana identity and Hadamard/parity bounds on 976 deterministically stratified tuples of m=3…11, four additional targeted tuples and 33 deliberately noncoprime (A,q)>1 tuples of m=3…13. Includes asymmetric d and cases G not coprime to conjugate(d).
- Lower family: 31 examples per B in {1,29}, independent exact centre recovery from coordinates at each of four multiplicities (4,8,16,32), and every squared distance checked. 248 centre reconstructions. The h used were 1,2,3 in these tests; the proof uses the general bounded choice, not this observed pattern.

No academic priority, optimal five-point exponent, exact cardinality, complexity-theoretic hardness, or actual board speedup is claimed.
