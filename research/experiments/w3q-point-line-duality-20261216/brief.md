# Round 118 audit record

## What was run

Two subagents were started in parallel at the beginning of the round:

- `referee2` — an adversarial, web-enabled literature referee for claims B1–B5 (below).
- `explorer` — an independent implementer asked to rebuild `W(3,q)` from the symplectic polar
  space, compute the critical groups of the point and line graphs of all four boards with its
  own code, and say whether the groups agree.

**Neither had returned a verdict when this round was committed.** That is recorded here rather
than papered over: the round's content is a self-contained computation plus a proof, and it
does **not** rest on any claim that the literature is silent. Round 117's `K2498` already
records Sin's survey listing the incidence Smith problem as open, and this round makes no
prior-art claim of its own beyond the two reproductions it gates on.

## The claims as sent

- **B1.** For any `GQ(s,t)` the point and line graphs have the same Laplacian spectrum, hence
  the same number of spanning trees and critical groups of equal order.
- **B2.** Consequently `|K|` agreement is forced, not an independent observation.
- **B3.** The critical groups need not be isomorphic even when the orders agree; for `W(3,3)`
  versus `Q(4,3)` the order `2^81 * 5^23` agrees and the 2-parts differ.
- **B4.** `Q(4,3)`'s point graph is `W(3,3)`'s line graph, so the classical isospectral pair is
  the point/line pair of one quadrangle.
- **B5.** The incidence graph `[[0,A],[A^T,0]]` gives a third critical group.

## What the round's own measurement did to them

**B1 was refuted by the round itself.** A spectrum is a multiset with a cardinality: the point
graph has `v` vertices and the line graph `b`, so they can only be isospectral when `v = b`,
i.e. when `s = t`. `GQ(2,4)` (27 points, 45 lines) makes this immediate. B1 was narrowed to
"isospectral iff `s = t`", which is what is gated, and B2 with it: `|K|` agrees iff `s = t`,
and for `s != t` the two spanning-tree counts genuinely differ. The round had gated B1 in its
original form and the driver reported four failures; the hypothesis, not the test, was wrong.

**B3 survived and became the round's point.** At `s = t` the order is forced, so only the group
structure is free. The doily's two sides are isomorphic; `W(3,3)`'s are not
(`2^8, 8, 32^14` against `2^14, 8, 16^6, 32^8`, both of order `2^81`). So `W(3,3)` is the first
board here whose two ends carry non-isomorphic critical groups.

**B4 was confirmed computationally** — the line graph and the dual's point graph are equal as
adjacency lists on all four boards — and it is the round's interpretive content: round 114's
separation is the point/line asymmetry of one quadrangle, not a coincidence between two
graphs that happen to share a spectrum. Whether that identification is *already standard* in
the literature is exactly what `referee2` was asked and did not answer in budget; the round
therefore states the identification as a computation, not as a discovery.

**B5 was computed** for all four boards and is reported as an object without an
interpretation.

## Defects found in this round's own code

- A connectivity guard that could never fire: the Smith form of a zero matrix is the empty
  list, not a list of zeros, so testing for a zero invariant factor never triggers on a
  disconnected graph. Replaced with an explicit connectivity test plus a length check.
- A hard-coded value for the doily's `|K|` order was wrong (a guess, not a published number).
  Replaced by a gate on Ducey–Hill–Sin's invariant factors, which the computation reproduces
  exactly.
- Integer keys in a JSON artifact come back as strings, so a generated table silently read
  `None` and printed "trivial" for `W(3,3)`'s 2-parts. Caught because the printed values were
  checked against the console output above them.

## What is not established

- Whether Laplacian-isospectral point/line pairs of dual quadrangles are a known remark.
- Whether the two groups can be isomorphic for infinitely many `q` at `s = t`.
- Any interpretation of the incidence graph's critical group.
