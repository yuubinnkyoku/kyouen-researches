# Round 119 audit record

This file records what was proposed, what was found wrong, and in what order. The order
matters: the first proposal was false, and it was falsified by the computation before the
auditors reported.

## What was proposed

Round 116 computed `H_1(Lambda) = Z^(s^2 t^2)`, `H_n = 0` for `n >= 2`, no torsion, and a
certified collapse onto a graph, by Smith normal form and a greedy collapse search run board
by board. For `W(3,7)` it reported `b_1 = 2401` from the Euler formula alone, because 102,400
faces put the collapse and the `F_2` elimination out of budget. The question: does the shape
of `Lambda` follow from the incidence structure alone?

A premise of the first draft was wrong and is corrected here. The draft said round 116 had no
certificate for `H(3,4)`. It did: 594 of 747 faces removed, 45 vertices and 108 edges on both
sides of the count. What round 116 lacked was any board where the *search* was unnecessary,
and any computation at all for `W(3,7)`. That is the gap this round closes.

The first proposal was a chain-level argument. `Lambda`'s facets are its lines, and two lines
share at most one point. Claim: distinct `d`-faces therefore have disjoint `(d-1)`-faces, so
the boundary columns are disjointly supported primitive vectors, so `im d_d` is a saturated
direct summand, so `ker d_d = 0` for `d >= 2` and `H_1` is free.

## What the computation found first

`W(3,4)` refuted the claim before any auditor returned. Its `Lambda` has `f = (85, 850, 850,
425, 85)`, and `support_report` found two triangles sharing an edge on the *first* pair it
looked at: faces 7 and 11. Inside a facet, distinct faces share faces freely, because a facet
with `m` vertices contains `C(m, k+1)` faces of degree `k`. The disjoint-support property
therefore fails as soon as one facet has four vertices, i.e. as soon as `s >= 3`.

So the intermediate claim is false on exactly the boards that mattered. `ker d_2` of a single
3-simplex is `Z`. The conclusion (`H_n = 0` above degree one, free `H_1`) still held in every
computation.

## What the auditors added

Three external reviews ran in parallel: two opencode models (`deepseek-v4.1-flash-free`,
`muse-ember-1.1-free`) given the statement and proof sketch, and a subagent referee with file
and web access.

All three independently identified the same failure and the same repair.

- **deepseek** produced the sharpest counterexample to the *statement*'s methods: `Delta^3`
  is linear, and its four 2-faces pairwise share an edge, so `ker d_2 = Z`. It also caught a
  real defect in my `Inc` claim: for the facet list `{xy, xz, yz}` the union is `C_3` with
  `b_1 = 1`, while the *clique* complex is the solid triangle with `b_1 = 0`. The identity
  needs "union of simplices", and that equals the clique complex only when the hypergraph is
  *conformal*, which a generalized quadrangle is. That hazard is now a gate
  (`conformality_gate`) and a test.
- **muse** supplied the correct mechanism for the vanishing half: `C_d = sum over facets
  C_d(F)` with `d_d` **block diagonal** for `d >= 2`, not disjointly supported. It also
  noted that the hypothesis is sharp in two different ways and that `X` does not collapse to
  its 1-skeleton.
- **referee119** agreed, and added the prior art that decides the framing: the nearest
  explicit published special case is Goyal-Shukla-Singh on clique complexes of line graphs
  (arXiv:2009.12130); Adamaszek's small flag complexes with torsion show that flagness alone
  permits torsion, so linearity is doing the work; Tits' chamber count is why `s^2 t^2`
  appears; and Dowker's theorem gives the *dual* complex rather than the incidence graph.
  Its blunt line, which the round accepts: the "settles `H(3,4)`" reading is backwards,
  because that is precisely the board where the false step dies.

## What changed

- The proof is now the block-diagonal decomposition for `d >= 2` plus the gluing
  (Mayer-Vietoris) induction for `H_1`, which also gives the rank `b_1 = sum (r_i - 1)`.
  `unique_membership` and `gluing_profile` check the two halves separately.
- The disjoint-support claim survives as `naive_support`, a *diagnostic* that holds exactly
  when every facet has at most three vertices. It is recorded as false, with its witness.
- `W(3,7)` is now settled: the criterion reads only the lines, so 400 points and 400 lines
  cost 3.8 s where the face enumeration did not fit in budget.
- The claim "collapses to its 1-skeleton" is gone. Three triangles in a cycle have `b_1 = 1`
  while their 1-skeleton has `b_1 = 4`; the conclusion is homotopy equivalence to *some*
  graph.
- The `b_1 = s^2 t^2` statement is demoted from "derived without homology" to what it is:
  Euler characteristic plus the absence of homology above degree one. Two lines of counting.
  The Levi graph gives the same number by `|E| - |V| + 1`.
- No novelty is claimed. The item says folklore outright and lists the nearest published
  statements.

## Two bugs in my own code, found by the controls

- `facets` read the largest vertex label off the top-dimensional faces only, so a facet that
  extended to a higher-numbered vertex was reported as maximal. A random linear hypergraph
  exposed it: 23 generators produced 26 "facets". Fixed, with a regression test.
- `gluing_profile` computed `b_1 = sum (r_i - 1)`, which silently assumes the complex is
  connected. Two disjoint triangles give `-1`. The fix is not the number of empty steps --
  a later facet can *merge* two earlier components -- but the component count of the whole
  union: `b_1 = sum (r_i - 1) + (b_0 - 1)`. A test pins the two-component case.

Both were caught by the controls rather than by the boards, which is the argument for having
controls at all.

## Still open

- The criterion is sufficient and not necessary. Cap-side torsion in this corpus stays
  unattributed; the defect profile `2, 4, 6, 6` only says the criterion is unavailable there.
- Whether some weaker combinatorial condition forces torsion-free `H_1` without forcing
  `H_{>= 2} = 0` is untouched.
- The `b_1` rank formula uses `chi` only when `H_2 = 0`; a general formula for `b_1` of a
  non-linear complex would be a different statement.
- `W(3,7)` is now computed at the facet level (gluing rank and Levi rank both 2401, `chi =
  -2400`), so round 116's extrapolation is closed. Its integral homology is still not measured:
  the criterion gives freeness and the rank, not the groups of a Smith form.
