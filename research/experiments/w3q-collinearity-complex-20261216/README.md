# Round 116 — the collinearity complex: the other flag complex of the point graph

Every cap-complex round so far (61–115) used one flag complex of the point graph and
never the other.  Write `Γ` for the collinearity graph of a generalized quadrangle
`GQ(s,t)`.  The cap complex is

    Δ = the clique complex of the *complement* of Γ,

because a cap is a set of pairwise non-collinear points.  This round studies

    Λ = the clique complex of Γ itself,

the complex whose facets are the lines.  `Λ` is *not* the classical line complex of
Klein (a 3-parameter family of lines in `P³`, a hypersurface in the Klein quadric); it
is the clique complex of the point graph, equivalently the 2-section complex of the
linear hypergraph of lines.  The audit of this round flagged the name, and the round
uses "collinearity complex" throughout.

## What the round found

The two complexes come from one graph and behave in opposite ways.

| | `Δ` (caps) | `Λ` (lines) |
|---|---|---|
| purity | impure (round 112) | pure, `dim = s` |
| vertex link | an arbitrary cap complex of an unrelated graph (round 110) | exactly `t+1` disjoint `(s−1)`-simplices |
| Cohen–Macaulay | fails, because impure | fails, because the links are disconnected with positive dimension |
| size on `H(3,4)` | 102,125 faces | 747 faces |

1. **Facets are the lines.**  Three pairwise collinear points of a `GQ` are collinear
   (no-triangle lemma: otherwise two points of one line would both be collinear with a
   point off it), so the cliques of `Γ` are exactly the subsets of lines.  Two lines
   meet in at most one point, so two facets meet in at most one vertex.
2. **Vertex links are rigid.**  Exactly `t+1` lines pass through `p` and they are
   disjoint away from `p`, so `lk_Λ(p)` is `t+1` disjoint `(s−1)`-simplices — on every
   point of every board.  For `s ≥ 2` that link is disconnected with positive dimension,
   so it is not CM (CM forces reduced homology to vanish below the top dimension,
   Reisner/Björner), and `Λ` is not CM either, although it is pure.  `Δ` fails CM for
   the opposite reason.  Purity is necessary, not sufficient.
3. **Manifold criterion.**  `lk ≃ (t+1)` points is a homology `(s−1)`-sphere only for
   `(s,t) = (1,1)`, where `Λ` is a 4-cycle.  All four boards have `s ≥ 2`, so `Λ` is not
   a manifold on any of them.
4. **Duality.**  The point–line incidence relation makes `Λ` and the *pencil complex* the
   two complexes of one relation, so they are homotopy equivalent by **Dowker duality**
   (Dowker 1952).  The no-triangle lemma identifies the pencil complex with the
   collinearity complex of the *dual* quadrangle, hence

       Λ(GQ) ≃ Λ(dual GQ).

   This is a special case of Dowker, not a new theorem, and the identification needs the
   dual to be linear as well: three blocks pairwise meeting in a point but with no common
   point give a nerve that is a triangle while the dual's clique complex fills it (a test
   fixes that toy).  Linearity of the *primal* is what Dowker does **not** need.
5. **Euler characteristic.**  Every face of size `k ≥ 2` lies on a unique line, so
   `f_{k−1} = L·C(s+1,k)`, and the alternating sum is

       χ(Λ) = (st+1)(1 − st),

   symmetric in `s` and `t`, which is what 4 predicts.

## The numbers

| board | (s,t) | points | lines | dim | f-vector | χ | b₁ = 1−χ |
|---|---|---|---|---|---|---|---|
| doily | (2,2) | 15 | 15 | 2 | [15, 45, 15] | −15 | 16 |
| GQ(2,4) | (2,4) | 27 | 45 | 2 | [27, 135, 45] | −63 | 64 |
| W(3,3) | (3,3) | 40 | 40 | 3 | [40, 240, 160, 40] | −80 | 81 |
| H(3,4) | (4,2) | 45 | 27 | 4 | [45, 270, 270, 135, 27] | −63 | 64 |
| W(3,4) | (4,4) | 85 | 85 | 4 | [85, 850, 850, 425, 85] | −255 | 256 |
| W(3,2)* | (2,2) | 15 | 15 | 2 | [15, 45, 15] | −15 | 16 |
| W(3,3)* | (3,3) | 40 | 40 | 3 | [40, 240, 160, 40] | −80 | 81 |
| W(3,5)* | (5,5) | 156 | 156 | 5 | [156, 2340, 3120, 2340, 936, 156] | −624 | 625 |
| W(3,7)* | (7,7) | 400 | 400 | 7 | [400, 11200, 22400, 28000, 22400, 11200, 3200, 400] | −2400 | 2401 |

`*` = rebuilt from the symplectic form on `F_q^4`, sharing no code with the corpus board
module.  `W(3,2)` reproduces the corpus doily and `W(3,3)` the corpus board **down to the
exact integral homology**.  `q = 4` is not prime, so the family excludes it and uses the
corpus board instead (built in `F_4` by the earlier rounds).

Integral homology, measured exactly on the four boards with at most 882 faces:

    H_0(Λ) = Z,   H_1(Λ) = Z^{s²t²},   H_k(Λ) = 0 for k ≥ 2,   no torsion.

`s²t² = 1 − χ` by the Euler formula, and the round measures it directly.  `W(3,4)` and
`W(3,5)` are measured over `F_2` (`[1,256,0,0,0,0]`, `[1,625,0,0,0,0]`); `W(3,7)` has
102,400 faces and is recorded by `χ` only.

**The homotopy type, not just the homology.**  A simplicial collapse preserves the
homotopy type, and the greedy collapse reaches dimension 1 on all five corpus boards and
on `W(3,2)`, `W(3,3)`, `W(3,5)`:

| board | collapsed f | edges − vertices + 1 |
|---|---|---|
| doily | [15, 30] | 16 |
| GQ(2,4) | [27, 90] | 64 |
| W(3,3) | [40, 120] | 81 |
| H(3,4) | [45, 108] | 64 |
| W(3,4) | [85, 340] | 256 |
| W(3,5) | [156, 780] | 625 |

A connected graph is homotopy equivalent to a wedge of `b₁` circles, so on those boards

    Λ ≃ ⋁_{s²t²} S¹.

The certificate is recorded per board, not just the final counting: the collapsed complex is
a **subcomplex** of the input, the Euler characteristic is preserved, the dimension is at
most 1 and the graph is connected.  For `H(3,4)` the collapse removes 594 of the 747 faces
(0 vertices, 162 edges, 270 triangles, 135 tetrahedra, 27 four-simplices) and leaves
45 vertices and 108 edges with `χ = −63` on both sides.  A general collapse for all `(s,t)`
is not proved; that is the round's first open item, and `W(3,7)` is the one board where the
round reports `b₁ = 2401` from the Euler formula alone rather than from a collapse
(102,400 faces put both the collapse and the `F_2` elimination out of budget).

**The duality is measured face for face.**  On all five corpus boards the nerve of the
facet cover equals the dual board's collinearity complex as a *complex*, not just up to
homology.  The consequences are dimension-raising:

- `Λ(GQ(2,4))` (dim 2) and `Λ(H(3,4))` (dim 4) are homotopy equivalent, both `Z ⊕ Z^64`;
- `Λ(W(3,3))` and `Λ(Q(4,3))` (both dim 3) are homotopy equivalent, both `Z ⊕ Z^81`.

**The homotopy type does not determine the quadrangle.**  `W(3,3)` and `Q(4,3)` are
different generalized quadrangles of the same order — `Q(4,3)` has `α = 10` and 36 caps of
size 10 (`K1971`), while `W(3,3)` has `α = 7` and no ovoid — yet their collinearity
complexes are homotopy equivalent.  Since the 1-skeleton determines the graph,
`Aut(Λ) = Aut(Γ) = Aut(Δ)`: the complex recovers the board, the homotopy type does not.

## Verification

- **134 gates, 0 failed.**  Every number the axioms predict from `(s,t)` alone — points,
  lines, `f`-vector, `χ`, the link profile, `b₁` — is computed independently of the
  measurement and recorded beside it.  The measurement is never replaced by its
  prediction.
- **Calibration on the other complex.**  From the same `adj`, `Δ` reproduces the
  published face counts 191 / 2,763 / 40,054 / 102,125 and `χ` = 11 / 27 / −86 / 365
  (K2476, K1900).  Eight of the gates are these numbers.
- **Control.**  Deleting one line makes the link of its points have `t` components instead
  of `t+1`, so the link gate fails on the control.  The gate is not vacuous.
- **26 tests**, including a hand-built `GQ(1,1)` (the `(1,1)` manifold exception), a
  machine check of Dowker's hypothesis (facets meet in at most one point), the non-linear
  toy where the *identification* with the dual board's complex breaks, and the
  symplectic rebuild agreeing with the corpus boards.
- **13 mutants**, each a one-line edit of the engine, run in a sibling directory with
  bytecode caching disabled and a 120 s bound (a broken geometry makes clique enumeration
  explode; a hang is recorded as its own status, never silently as a catch).
- **Two opencode runs** on `brief.md` (`deepseek-v4.1-flash-free`, `muse-ember-1.1-free`).
  Muse returned a verdict: A1–A7 all OK, with three caveats that changed the round — (i)
  `W(3,7)`'s `b₁` is an extrapolation from `χ`, not a measurement, so it is now stated as
  such; (ii) the collapse needs a *certificate*, not final counts, which is why the artifact
  now records the subcomplex and Euler-preservation checks; (iii) `Q(4,3)`'s 36 ten-caps are
  a computational premise (K1971), while non-isomorphism of `W(3,3)` and `Q(4,3)` is
  standard for odd `q` independently.  Muse also supplied a cleaner proof of the
  "pairwise concurrent implies concurrent" step, now in K2494.  Deepseek produced no
  verdict in its budget and is kept as a run record, not a review.
- The artifact is deterministic: two runs write byte-identical JSON,
  `sha256 ad9447bfd381d65f8a11f506e9954893f5237108164193779a6cf47c5dadb267`.

## What is not new

The round's audit corrected the framing twice and both corrections are in the items:

- fact 4 is **Dowker duality** (1952), not a new theorem; the only content is the
  identification of the second complex with the dual board's, and that needs the
  no-triangle lemma plus linearity of the dual;
- facts 1, 2 and 5 are folklore: `ω`-clique-regular graphs (Petro–Phillips), the
  Reisner/Björner criterion for CM, and an alternating sum of the standard point and line
  counts.

What the audit could not find in the literature, for any of these five boards, is the
integral homology and the collapse.  The nearest published item is the spectrum of the
point graph of `GQ(3,3)` in arXiv:2508.05871 §6, which does not state the homology.

## Files

| file | role |
|---|---|
| `collinearity.py` | the engine: lines, `Λ`, links, pencils/nerve, dual board, `χ`, collapse, `W(3,q)` from the symplectic form |
| `run.py` | the 134-gate driver, writes `output/line.json` |
| `test_collinearity.py` | 26 tests |
| `mutate.py` | 13 mutants, writes `mutation.json` |
| `brief.md` | the independent audit brief and what came back |
| `output/line.json` | every number and every gate |

Re-run: `python run.py`, `python -m unittest test_collinearity`, `python mutate.py`.
