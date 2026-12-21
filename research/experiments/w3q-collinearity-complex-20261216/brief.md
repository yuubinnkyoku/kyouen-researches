# Round 116 audit brief

Two independent reviewers were used: a subagent with web access (literature + proof
referee) and the standing opencode route.  This file records what was asked and what came
back, because the round's framing changed twice as a result.

## What was sent

The claims, as stated before the audit:

- **C1.** `Λ` = union of the full simplices on the lines; two facets meet in at most one
  vertex; `Λ` is pure of dimension `s`.
- **C2.** `lk_Λ(p)` is `t+1` disjoint `(s−1)`-simplices; for `s ≥ 2` the link is
  disconnected with positive dimension, so it is not Cohen–Macaulay, and neither is `Λ`,
  although `Λ` is pure.  Contrast: `Δ` is impure and fails CM for the opposite reason.
- **C3.** The facet cover is good, so by the nerve lemma `Λ(GQ) ≃ Λ(dual GQ)`; for example
  `Λ(H(3,4))` (dim 4) ≃ `Λ(GQ(2,4))` (dim 2).
- **C4.** `f_{k−1} = L·C(s+1,k)`, hence `χ(Λ) = (st+1)(1−st)`.

Asked: is the object already named and studied; is C3 a named theorem; are C2/C4 recorded;
are the homology groups of these five complexes published; and what is the most important
warning.

## What came back

**C1 — supported, with a caveat.**  "Pairwise collinear triples lie on a line" is a theorem
(the no-triangle argument), not one of the point/line axioms; state it as such.

**C2 — supported for `s ≥ 2`, with a guard.**  For `s = 1` the links are 0-dimensional and CM
is not excluded.  The ingredients are standard: at graph level the hypothesis is
`ω`-clique-regular (Petro–Phillips, arXiv:2502.17845), and the killing tool is the
Reisner/Björner criterion.  Verdict: a two-line folklore exercise, not a result to claim.

**C3 — supported, already known: it is Dowker duality.**  C. H. Dowker, *Homology groups of
relations*, Ann. of Math. 56 (1952) 84–95; modern exposition in Minian, *The geometry of
relations*, arXiv:math/0702197; nerve-lemma route in Björner's Handbook chapter §10.  Two
caveats worth carrying: the "pairwise concurrent ⇒ concurrent" gap is closed only by the
no-triangle lemma, and **linearity is essential to the identification** — for the blocks
`{{1,2},{1,3}}` the two complexes differ.  Dowker's equivalence itself is unconditional.

**C4 — supported, not found in print.**  An immediate alternating sum of the standard
counts, and it equals `χ` of the nerve.  Note the consequence: `χ` depends only on `st`, so
it can never separate `Λ(GQ)` from `Λ(dual GQ)` — and indeed `H(3,4)` and `GQ(2,4)` both
give `−63`.

**Naming — the round's first correction.**  "Line complex" is wrong twice: classical line
complexes are Klein's 3-parameter families of lines in `P³`, and the phrase also reads as a
complex *on* lines (which is the dual side).  Recommended handles: "collinearity complex",
"point–line complex", "clique complex of the point graph".  The round renamed the object,
the module and the directory.  The reviewer also noted the nearest published object:
Cioabă–Guo–Ji–Mim, arXiv:2508.05871, computes the clique complex of the point graph of
strongly regular graphs and states that every 3-clique lies in a unique maximal clique —
prior art for C1's structural remark, so C1 is cited rather than claimed.

**Invariants — the round's surviving content.**  No published integral homology or torsion
of the clique complex was found for any of the doily, `GQ(2,4)`, `W(3,3)`, `W(3,4)`,
`H(3,4)`.  Nearest: arXiv:2508.05871 §6 gives the `L↑1` spectrum of the point graph of
`GQ(3,3)`; the reviewer derived `b₁ = 81` from it, which agrees with this round's exact
value — but the paper never states homology and says nothing about torsion, and the
reviewer's own derivation is not an independent check of the number.

**Most important warning.**  Do not spend novelty on C3 (reviewers read it as Dowker 1952),
on C1/C4 (arithmetic), or on C2 (a two-line exercise).  Also: `Λ` carries no information
about caps — `Δ` is the clique complex of the complementary graph and the two are not
Alexander duals of each other — so `Λ` cannot be used as a warm-up for the cap complex.

## What changed in the round because of the audit

1. Object, module and directory renamed from "line complex" to "collinearity complex".
2. C3 demoted to Dowker duality, with the explicit note that the identification of the
   second complex with the dual board's needs the no-triangle lemma and linearity of the
   dual; a test now fixes the non-linear toy where the identification fails.
3. C1, C2, C4 labelled folklore with their sources, in both items.
4. The novelty claim narrowed to the numbers: the exact integral homology
   `Z ⊕ Z^{s²t²}` with no torsion, and the explicit collapse to a graph giving
   `Λ ≃ ⋁_{s²t²} S¹` on eight boards.
5. A gate was added that checks Dowker's hypothesis (facets meet in at most one point)
   rather than assuming it.
