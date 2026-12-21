# Round 110 brief

Setting. `GQ(s,t)` is a generalised quadrangle: two points are either collinear or not,
and a **cap** is a point set with no two collinear members. `Delta` is the simplicial
complex whose faces are the caps, and `M` is the subcomplex spanned by the *maximum*
caps. `alpha` is the maximum cap size, so `dim Delta = alpha - 1`. All complexes are
finite simplicial complexes; homology is integral.

Call the graph `G` on the points that joins `u` to `w` when `u != w` and they are **not**
collinear.

Claims I want attacked. Be adversarial; a counterexample is a better answer than
agreement. Please answer each separately and say clearly which ones are TRUE, FALSE, or
NEED A HYPOTHESIS.

1. `Delta` is exactly the clique complex (flag complex) of `G`; equivalently, `Delta` is
   determined by its 1-skeleton. I have this verified face-for-face on four boards.

2. For a face `sigma` of a simplicial complex `X`,
   `lk_X(sigma) = {tau : sigma u tau is a face of X, tau disjoint from sigma}`.
   With this convention, for `sigma` a face of a flag complex `Delta`:
   (a) `lk_Delta(sigma)` is the clique complex of the graph induced on the common
       non-neighbours of `sigma`;
   (b) `lk_{lk_Delta(sigma)}(v) = lk_Delta(sigma u {v})` for every vertex `v` of
       `lk_Delta(sigma)`.

3. **Consequence I am about to publish.** If `Delta` is a flag complex of dimension `d`
   and every *vertex* link `lk_Delta(v)` is a `Z`-homology `(d-1)`-manifold, then
   `Delta` is a `Z`-homology `d`-manifold. (Induction using 2(b).) Is this right as
   stated, or does it need extra hypotheses -- connectivity, `d >= 1`, purity, the links
   being of the expected dimension, `d = 0` exceptions? Does the *converse* hold without
   hypotheses?

4. `M` is the span of the maximum caps, so `lk_M(sigma) = {m minus sigma : m a maximum
   cap containing sigma}`. Then `M` is NOT a flag complex in general. Is that right? Is
   there any board where `M` happens to be flag?

5. My working conjecture: a face of `Delta` has a `Z`-homology-sphere link if and only if
   it lies in a maximum cap -- i.e. the "manifold locus" of `Delta` (intrinsically
   defined) equals `M` (geometrically defined). I expect this to be FALSE in general and
   I want the reason. What is the right statement?

6. Control computation, do it by hand or by a short brute-force program and give me the
   number. On the doily -- the `GQ(2,4)` with 15 points, 15 lines, 3 points per line, 3
   lines per point -- take `Delta` to be the complex of all caps. For a point `v` the
   link `lk_Delta(v)` has 8 vertices and 34 faces. What is its reduced homology? My
   program says `H~_1 = Z^3` and everything else zero, i.e. `lk_Delta(v) ~ a wedge of
   three circles`. Confirm or refute, and show the computation.

7. If `Delta` is the clique complex of a graph, what else is known that I should be
   using and am probably not? In particular: is there a standard criterion for the clique
   complex of a strongly regular graph to be a homology manifold, and is there a known
   formula for the homology of the clique complex of the complement of a generalised
   quadrangle's point graph?

Style: no preamble, no restating my setup back to me. Statements, proofs or
counterexamples, and the control number for item 6.
