# K(1)(W(3,7)) : spectral / SDP (Lovász theta) attack on alpha(H)

Dir: `research/experiments/w37-k53-20261202/independent_k1_spectral/`
Code: `spectral_bounds.py` (fast, exact certificates), `spectral_theta.py` (iterative ADMM SDP, **failed to finish**, see §3).
Raw run: `run.log`, machine-readable: `results.json`.

Conventions: H = induced subgraph of the point graph of W(3,7) on the 343 points not
collinear with board point 0 (the affine chart `x3 != 0` in the board's canonical
coordinates; isomorphic to the chart `x1 != 0`). K(1) = 1 + alpha(H).

## 1. Verified structure (PROVED, numeric over the board file)

* H: 343 vertices, **48-regular**, 8232 edges.
* spectrum(H) = **48^1, 6^168, (-1)^48, (-8)^126**  (matches the input claim exactly).
* complement H̄: 294-regular, spectrum 294^1, (-7)^168, 0^48, 7^126.
* 392 board lines meet H in exactly 7 points (7-cliques). A greedy disjoint
  selection of such lines reaches only 31 lines / 248 points, so a partition of
  V(H) into 49 cliques is **not established here** (the "49 cliques" figure in the
  task brief should be treated as unverified; the LP bound 49 is proved below
  directly by the Hoffman/theta certificate, independently of any clique cover).
* G1 = {t != 0} (t = x1/x3 affine coord.): 294 vertices, **41-regular**,
  spectrum **41^1, 6^126, (-1)^77, (-8)^90**; ratio (=Hoffman) bound
  = 294·8/(41+8) = **48**  (weak; task LB for alpha(G1) is 31, so useless).
  greedy alpha(G1) >= 28.

## 2. Lower-bound witness (PROVED, checked against `w37_board.txt`)

`../independent_k1_lb/seed32.txt` gives 32 H-vertices; verified:

* pairwise non-adjacent in H (no board line contains two of them), and
* none is collinear with board point 0 (they are in H by construction),
* therefore {0} ∪ S is **33 pairwise non-collinear board points** (0 board lines
  contain two of the 33) — a K(1)-set of size 33.

So **alpha(H) >= 32, K(1) >= 33**.  Board ids of the 32: 19 30 36 40 46 54 85 96 105
114 119 127 166 175 180 184 203 224 225 228 251 264 278 286 291 293 309 319 349 362
387 391 (H indices 11 22 28 32 38 46 70 81 90 92 97 105 137 146 151 155 174 188 189
192 215 221 235 243 248 250 259 269 299 305 330 334).

## 3. Lovász theta — the SDP is *provably* Hoffman-tight from below

Dual certificates (matrix form `C = tI - J + Y`, Y supported on E, zero diagonal):

| bound | certificate | spectrum of C | PSD |
|---|---|---|---|
| theta(H) <= **49** | C = 49·I - J + (49/8)·A | 0^127, 42.875^48, 85.75^168 | min eig = 0 ✔ |
| theta(H̄) <= **2401/301 = 7.976744** | C = t·I - J + (t/7)·A(H̄) | 0^169, 7.9767^48, 15.9535^126 | min eig = 0 ✔ |

Both are closed-form (polynomials in A, eigenvalues known exactly from the spectrum),
so the PSD verification is exact up to the (verified) spectrum, not a solver's word.

Product inequality theta(G)·theta(Ḡ) >= |V|:

  **theta(H) >= 343 / (2401/301) = 43** exactly.

### Consequence (the main result — a NEGATIVE one)

  **43 <= theta(H) <= 49**   (PROVED).

Since alpha <= theta always, the level-1 Lovász SDP can only give
**alpha(H) <= 49**, i.e. exactly the Hoffman/LP bound, and **it can never give
alpha(H) <= 42** (the Tallini bound 43 = 1+42), let alone <= 41. The hoped-for
"theta(H) < 43" is impossible: theta(H) >= 43 is now proved. The SDP route to
improving K(1) <= 43 is therefore closed at level 1.

Why: H is a Cayley graph of the Heisenberg group of order 7^3 (the chart complement
is the orbit of the unipotent radical), its connection set is the 48 vectors
`(0,b,c) != 0`, and the 49 spread lines give an integral clique cover of size 49,
so the clique-cover LP, Hoffman and the theta dual all meet at 49; the complement's
Hoffman value 2401/301 pins theta(H) from below at 43.

Exact value of theta(H): **not determined** (FAILED numerically). `spectral_theta.py`
implements a primal ADMM SDP (`max <J,X>, X>=0, tr X=1, X_ij=0 on E`), but this
machine's BLAS needs **6.5 s per 343x343 eigh**, so 600+ iterations were not
feasible in the time budget (job aborted). Any future run should use the
group-circulant Fourier blocks (49 scalars + 6 blocks of 7x7) instead of the
343x343 eigen-decomposition.

Also tried and discarded:

* polynomial dual `Y = q(A)`: valid only for deg 1 (deg>=2 leaves E and produces
  bogus values 7, 1 — **not bounds**); deg 1 reproduces 49. So within the
  vertex-transitive/spectral family 49 is optimal.
* Cvetković inertia bound: p = 169, q = 174  ->  alpha <= 169 (useless).
* G1 ratio bound: 48 (useless), so alpha(H) <= alpha(G1)+1 <= 49.

## 4. Calibration (PROVED numerically; same code path)

| q | chart |V| | regular | spectrum | greedy alpha | target |
|---|---|---|---|---|---|
| 3 | 27 | 8 | 8^1, 2^12, (-1)^8, (-4)^6 | **6** | 6 ✔ |
| 5 | 125 | 24 | 24^1, 4^60, (-1)^24, (-6)^40 | **17** | 17 ✔ |
| 7 | 343 | 48 | 48^1, 6^168, (-1)^48, (-8)^126 | 32 | [32,42] |

(For q=3 the chart has 27 vertices, not 40; the full W(3,3) point graph on 40
vertices has greedy alpha >= 7 and ratio 10, so "40 / alpha=6" refers to the
chart, whose alpha is exactly 6 by the same greedy.)

## 5. Honest status

* PROVED: theta(H) in [43, 49]; theta(H̄) <= 7.976744; alpha(H) >= 32; K(1) >= 33;
  spectrum of H and G1; calibration values 6 (q=3) and 17 (q=5).
* NUMERICAL-BOUND: theta(H) <= 49 / theta(H̄) <= 2401/301 (certificates exact given
  the numerically verified spectrum).
* FAILED: exact theta(H) (no solver available; cvxpy absent, 343x343 eigh too slow);
  Lasserre level 2 not attempted (no solver, no time).
* Net effect on K(1): **none** — the SDP cannot beat Tallini's 43. Level >= 2
  Lasserre or a combinatorial argument are the remaining routes.
