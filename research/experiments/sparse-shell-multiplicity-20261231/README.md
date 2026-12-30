# Sparse numerator shells: denominator obstruction and a sharp prime-power law

For a genuine circle through at least m ≥ 2 distinct integer lattice points, let c be its rational centre, q its least ordinary simultaneous coordinate denominator, and A/B its positive reduced squared radius. For m ≥ 3 rationality of c follows from perpendicular bisectors. Use the freely splittable numerator F = ∏ p^{e_p}, over the primes p ≡ 1 (mod 4) dividing A but not q; each e_p is its exponent in A. Write κ = 2 if v₂(B) is odd, otherwise 1. Define T = 2q² for odd q, and T = q²/κ for even q.

## 1. A weighted integer-box bound

For **any** positive integers t_p with ∏ t_p ≤ m−1,

    T ≤ 4 ∏ p^{⌊e_p / t_p⌋}.                                      (1)

Empty products are 1. Different coordinates may take different t_p: a large prime power can get more subdivisions than a small one. In particular:
* If at most two primes occur in F and m ≥ 5, subdividing each coordinate in two gives T ≤ 4√F, hence q = O(F^{1/4}). This improves K8253's general 3/10 exponent for five or six points **in this subclass only**. More generally for r ≥ 1 primes, t^r < m implies T ≤ 4F^{1/t}.
* If F=p^e, then T ≤ 4 p^{⌊e/(m−1)⌋}. With M=m−1 this implies q ≤ C F^{1/(2M)}, where C is √2 for odd q, 2 for even q and κ=1, or 2√2 for even q and κ=2. When T>4 it also gives the integer occupancy bound m ≤ 1+⌊e/s⌋ where s is the least positive integer with 4p^s ≥ T.
* High counts do not by themselves imply common support rank ≥3. The conclusion is a tradeoff between q, F, support and count, not an absolute bound on the number of points.

**Proof.** Use the stripped-shell lemma in the proof of [K8253](../multiplicity-denominator-20261231/README.md), not merely the original shell modulo the reduced Gaussian centre denominator. It gives unequal Gaussian integers w_i of common norm n dividing F, with differences divisible by a Gaussian H of norm T and with each w_i coprime to H. More explicitly, start from the integer shell of norm A in a single invertible class modulo d, where d is the reduced Gaussian centre denominator. Divide out the **common** Gaussian gcd G. The remaining w_i are still units in a single class modulo d, and their conjugates also agree modulo d since n=w_i conjugate(w_i). Therefore their differences are divisible by lcm(d,conjugate(d)). The stripped norm contains neither ramified/inert primes nor split primes dividing q (one conjugate would be forced in every w_i); hence n|F. All w_i are odd, so adjoining 1+i gives the modulus H of [K8253], coprime to n. This last coprimality is essential below.

For each p in F choose one of the Gaussian primes π_p over p. Write n=∏p^{a_p}. Each w_i up to a unit has factors π_p^{x_ip} conjugate(π_p)^{a_p−x_ip}, with 0 ≤ x_ip ≤ a_p ≤ e_p. For g=gcd(w_i,w_j) its norm is ∏p^{a_p−|x_ip−x_jp|}. Since g and H are coprime, gH divides the nonzero difference. The triangle inequality on the radius-√n circle gives

    T ≤ |w_i−w_j|² / N(g) ≤ 4∏p^{|x_ip−x_jp|}.                 (2)

Units cause no exception: even when two exponent vectors coincide, the Gaussian points are distinct, and (2) then says T ≤ 4. Partition the integer interval [0,e_p] into at most t_p consecutive blocks of size ≤ ceil((e_p+1)/t_p), hence diameter ≤ floor(e_p/t_p). There are at most m−1 product boxes for m points. The pair sharing one box gives (1). No search for a special representation or alignment is needed.

## 2. The rank-one constants and exponent are sharp

For each **fixed** m ≥ 2 and each of the three regimes above, there are infinitely many distinct circles having **exactly m** lattice points, A=F a power of the fixed prime 5, q unbounded, and

    lim q / A^{1/[2(m−1)]} = C

along a subsequence, for the corresponding C above. Thus (1) is asymptotically optimal in rank one even at the level of its parity-dependent leading constants. The squared-radius denominator B varies; **no claim of sharpness for fixed B**. Also, this does not improve the unrestricted fixed-B lower bound q ≍ A^{1/5} for at-least thresholds 5–8.

**Construction.** Fix M=m−1 and L≥1. Write U=a+bi=(2+i)^L. In each row of the table define V and a nonzero Gaussian scale D:

|regime|V|D|ordinary q|squared-radius B|
|---|---|---|---:|---:|
|even, κ=1|conjugate(U)|2 abs(b)|2 abs(b)|q²|
|odd|i conjugate(U)|h=abs(a−b)|h|h²|
|even, κ=2|i conjugate(U)|(1+i)h, h=abs(a−b)|2h|2h²|

The angles never give b=0 or a=b, since powers of (2+i) and its conjugate are nonassociate by Gaussian prime factorization. For j=0,…,M put w_j = U^j V^{M−j} and P_j = (w_j−w_0)/D. Here D divides U−V: in the first row this is 2ib, and in the other rows it is (a−b)(1−i). Thus all P_j are integral. They are distinct since w_j have different valuations at the chosen factor 2+i. Their centre is c=−w_0/D and all squared radii are 5^{ML}/N(D). An ordinary integer prime common to a,b would divide 5^L, yet 5 does not divide U in the Gaussian ring. Thus gcd(a,b)=1. Since a²+b²=5^L is odd, h is odd; 5 divides neither b nor h (otherwise the norm forces 5 to divide both a and b). Hence the fraction is reduced, with A=5^{ML} and B as stated.

Moreover N(w_0)=5^{ML} is odd and coprime to N(D). Thus the centre fraction is reduced even in the Gaussian ring. For D=d ordinary, an integer k satisfies k c integral exactly when d|k, so q=d. For D=(1+i)h with h odd, D|k for a rational integer k iff 2h|k, so q=2h. In every row F=A.

The argument θ of 2+i is an irrational multiple of π: otherwise some positive powers of 2+i and 2−i would be equal, contradicting their distinct prime factors. Positive multiples Lθ are consequently dense modulo 2π, and enter every open interval infinitely often. The displayed ratio q/5^{L/2} equals 2|sin(Lθ)|, |cos(Lθ)−sin(Lθ)| or twice the latter, respectively. Choose subsequences approaching the maxima; q→∞ and the ratios tend to 2, √2 or 2√2 as claimed. The m+1 point upper bound in the same parity regime would give q ≤ C A^{1/(2m)} = C 5^{ML/(2m)}. Since M<m this fails for all sufficiently large L on the chosen subsequence. **Exactly m points** follows. Other L may yield extras.

## 3. Checks, literature and boundaries

Run `python3 verify.py > audit.json` in this folder (stdlib; no network). The file contains:
1. Independent small Euclidean oracle: collect lattice points in [−11,11]² by the exact numerator of their squared distance to each of 652 primitive centres 0≤a≤b<q≤16. For every threshold 2…window multiplicity, compute A/B directly, and test all admissible box choices via a bounded recurrence. 87,156 classes and 99,964 thresholds; 887 thresholds with ≥5 points and at most two free primes. In 11,961 thresholds the optimized integer-box bound strictly improves K8253's **basic non-parity-refined** determinant bound for T; not a universal domination statement. Window counts are lower bounds on total multiplicity.
2. Independent count of **all** integer points on each constructed circle for L=1…20, m=2…9, 480 cases. A recurrence enumerates every norm-5^{ML} Gaussian integer and directly tests divisibility by D after translation; 10 small complete shells also match an independent Cartesian square scan. Across the 480 cases, 440 have exactly m points (420 already certified by the m+1 upper bound); in 420 cases with m≥3 a perpendicular-bisector solve also reconstructs the centre exactly from the actual integer coordinates. No floating-point tests.

**What is and is not new here.** Factorizing lattice-circle shells into conjugate pairs, and using Gaussian gcds to control chords, are classical. Cilleruelo and Tenenbaum, [An overlapping theorem with applications](https://matematicas.uam.es/~franciscojavier.cilleruelo/Papers/An%20overlapping.pdf), §3.6, Theorem 3.12, explicitly use this gcd/chord principle for small arcs of origin-centred circles. Their Corollary 3.10 considers divisors in ordinary congruence classes. Kurlberg and Wigman, [On probability measures arising from lattice points on circles](https://doi.org/10.1007/s00208-016-1411-4), study the angular distributions of origin-centred shells, including prime powers. The existence of a circle with exactly m lattice points is also classical: Schinzel (1958), [Sur l’existence d’un cercle passant par un nombre donné de points aux coordonnées entières](https://doi.org/10.5169/seals-34627), uses the fixed prime 5 while varying m and fixed centres (1/3,0) or (1/2,0). The distinction here is fixed m and unbounded q with parity-sharp constants, not the use of 5 or exact occupancy alone. Here the specific combination is the coprime **rational-centre denominator** modulus of K8252–53, a sparse-product box estimate, and parity-sharp growth in that denominator for a fixed prime-power numerator family. No academic priority or game speedup claimed. For ≥5 points with many freely split primes the optimal unrestricted exponent remains open.

Independent reviewer PASS: global Cartesian column scans on 12,523 triple-first circles with q≤5258, support rank≤6, including 516 with ≥5 and rank≤2; 9 additional examples with gcd(A,q)>1; modular orbit audit of 900 construction cases (L≤1024, m≤24, q up to 1189 bits; 875 exactly m). Supplied verification replayed byte-identically. Run `python3 independent.py` and compare independent.json. See independent-review.md.
