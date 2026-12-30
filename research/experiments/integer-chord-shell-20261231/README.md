# Integral-chord graph of an entire Gaussian lattice shell

**Object.** For a positive integer N, let S_N be all points (x,y) in Z² with x²+y²=N. Two *distinct* points are adjacent exactly when their Euclidean distance is an integer. This is the graph on the entire shell (no arbitrary translation, rotation of a lattice relative to the center, or restriction to a box). If any prime 3 mod 4 divides N to odd order, S_N is empty. Below assume S_N nonempty. Integer translations of the shell give the same result.

**Classification.** Write N=2^a (product of inert prime powers q^(2f_q)) (product of split prime powers p^e_p), where q=3 mod 4, p=1 mod 4; only positive exponents are listed. Set s=#split primes. Label bins by a unit bit b_0 and one bit b_p for every split prime. Their sizes are

    h(b)=2 product_p (floor((e_p-b_p)/2)+1).

All bins are nonempty, totaling 4 product_p(e_p+1) points. Write delta=(a mod 2, (e_p mod 2)_p).
- If N is a square, delta=0. Each bin is a complete graph on h(b) points and there are no edges between bins. The largest clique has size 2 product_p(e_p/2+1), including the case of no split primes.
- If N is not a square, delta is nonzero. Bin b and bin b XOR delta make a complete bipartite component with two equal sides of size h(b); no other edges. The components are indexed by the unordered bin pairs, giving exactly 2^s components. In particular no triangle has three integral sides on these nonsquare shells.

**Proof.** Identify points with Gaussian integers. Let i denote the imaginary unit, choose once for each split p a Gaussian prime pi_p of norm p, and set inert factor I=product q^f_q. By unique factorization in Z[i], each point has the unique form

    z=i^t (1+i)^a I product_p pi_p^(e_p-j_p) conjugate(pi_p)^j_p,
    t in {0,1,2,3}, 0<=j_p<=e_p.

Label z by t and j_p modulo 2. This gives the bin sizes stated above. For distinct z,w both of norm N,

    |z-w|² = -(z-w)² N/(zw).

This positive integer has integer square root exactly when it is a square in Q(i): a Gaussian rational with positive real square must be real, and a rational square root of an integer is integral. Since -1=i², the condition is equivalent to zw/N = z/conjugate(w) being a square in Q(i). If w has parameters u,k_p, then

    z/conjugate(w) = i^(t+u+a) product_p (conjugate(pi_p)/pi_p)^(j_p+k_p-e_p).

The i^a comes from (1+i)/(1-i)=i. By Gaussian unique factorization (also for negative exponents in its fraction field), the product is a square iff all displayed split-prime exponents are even and the remaining unit is a square (t+u+a even). Thus exactly the designated bins are adjacent. Toggling b_p only when e_p is odd does not alter the number of choices of j_p of that parity. Unit parity likewise has two choices on each side. This proves balance and the graph description.

**Audit.** Run `python3 verify.py` (standard library) and compare to `results.json`. The oracle enumerates lattice points directly without Gaussian factorization, tests each squared distance by integer square root, finds actual connected components, and checks every vertex's full neighbor set is that of a complete or balanced complete bipartite component. It compares the resulting shape-and-size multisets to a separately computed formula using only prime exponents of N. It does not assign/check Gaussian labels point by point; that identification is given by the proof. For N=1..50,000 inclusive: 12,460 nonempty shells, 157,092 points, 1,205,174 pairs, 173,702 integral-length edges, 37,540 components. At N=25, there are two K4 and two K2; at N=50, one K4,4 and one K2,2. The latter exemplifies how doubling a square radius-squared switches from cliques to bipartite components.

**Scope and prior art.** Antonov and Kurz, “Maximal integral point sets over Z²” (Construction 6.12, [author manuscript](https://epub.uni-bayreuth.de/id/eprint/614/1/mips.pdf)), already construct 2 tau(R) pairwise integral circle points for split-prime integer R, consistent with the largest-clique formula at N=R². Bat-Ochir, “On the number of points with pairwise integral distances on a circle,” Discrete Applied Mathematics 254 (2019), 17–32, [DOI](https://doi.org/10.1016/j.dam.2018.07.004), treats extremal integral-distance sets for specified circle radii, without our fixed full Z² shell hypothesis. The deliverable here is the explicit *full adjacency and component-size multiset* for this lattice-shell graph, not a claim of priority in the literature. It does not bound win/loss search on an arbitrary board. The formula presumes the prime factorization of N; no factoring algorithm or cost claim is being supplied.
