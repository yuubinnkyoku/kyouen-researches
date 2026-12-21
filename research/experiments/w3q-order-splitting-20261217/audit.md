# Round 120 audit record

Three independent audits ran against a written brief. What follows is what they changed,
including the parts that contradict earlier rounds of this corpus.

## 1. Referee subagent (`referee120`)

Rebuilt `W(3,q)`, `Q(4,3)`, `H(3,4)` and their duals from the definitions, verified the GQ
axioms exhaustively, and calibrated against published corpus values before judging: `Delta`
f-vectors `(40,540,3240,9450,13824,10080,2880)` for `W(3,3)`, the four Euler characteristics
`11, 27, -86, 365`, `Lambda(W(3,3))` f-vector `(40,240,160,40)` — all matched.

Verdicts relevant to this round:

- `alpha(W(3,3)) = 7` (not 10) and `alpha(Q(4,3)) = 10`, with `2880` and `36` caps of maximum
  size. Sources: Tallini (partial ovoids of `W(3,q)`, `q` odd, bound `q^2-q+1`, example of size
  `2q+1`); Ball-Govaerts-Storme (every ovoid of `Q(4,q)` is an elliptic quadric for `q` an odd
  prime). `W(3,q)` has ovoids only for even `q`, so `W(3,3)` has none.
- `#spreads(W(3,3)) = 36`; `#spreads(GQ(2,4)) = 200` (Brouwer-Wilbrink: 40 plane ovoids plus
  160 tripods). The second number was missing from the round's own brief.
- The spread complex is **not** linear: `{1: 360, 4: 270}` for `W(3,3)`, `{1: 15600, 6: 29250}`
  for `W(3,5)`, i.e. facets meet in `1` or `q+1` lines. Structurally: four shared lines are
  pairwise skew with exactly four common transversals, a regulus, one ruling of a `Q^+(3,3)`.
  The doily is the only linear case, and generalising from it would have been an error.
- **A reported corpus error that turned out to be an ambiguity, so nothing was changed.**
  The referee reports the vertex link of `Delta(W(3,3))` as `(27, 243, 945, ...)` and says
  `K2476`'s `936` is wrong; the double count supports 945 for `Delta`, since a point lies in
  `9450 * 4 / 40 = 945` four-caps. But `K2033`'s link is the link in **`M`** (39,964 faces),
  not in `Delta` (40,054 faces), and `M` omits trapped caps, so a smaller third entry is
  exactly what one expects there. `936` and `945` are therefore not necessarily the same
  quantity, and the referee's identification of which complex `K2476` means was not checked.
  No corpus number was edited on the strength of this; the disambiguation is left open.
- **Framing corrections.** `Delta` is not a Dowker complex of anything, so "Dowker duality
  preserves `Lambda` but not `Delta`" is a non-statement: there is no duality statement for
  `Delta` to fail. The correct statement is that a flag complex determines its 1-skeleton, so
  `Delta(GQ) ~= Delta(GQ*)` iff `GQ ~= GQ*`. Also, the cap complex of the dual has as facets
  the **maximal partial spreads**, not the spreads; the strict spread complex is a proper
  subcomplex and the two have different f-vectors for `W(3,3)`.

## 2. `opencode` deepseek

Confirmed the non-linearity without any computation, from published incidence counts:

    sum over lines C(9,2) = 40 * 36 = 1440 = sum over pairs |S cap T| > 630 = C(36,2).

That inequality is the version quoted in `K2511`: it needs only "36 spreads, 40 lines, each
line in 9 spreads" and therefore does not depend on this round's enumeration. It also notes
that linearity at `q = 2` is an artefact of the doily and not a theorem for `q = 3`.

## 3. `opencode` muse

Independent verdict on the same questions, reaching the same distribution and adding the
Tits/ovoid-spread duality literature. Also flagged that the duality transport is a
*definitional translation* (collinearity in `GQ*` is meeting in `GQ`), not a theorem, and that
"partial spread complex" is not an established topological object in the literature.

## What this round did with the corrections

- `K2511` states the strict spread complex, quotes the double-count proof of non-linearity, and
  explicitly separates itself from `K1971`'s `Delta(GQ*)` so the two complexes are not conflated.
- `K2510` avoids claiming novelty for the algebra and presents the no-go corollary as the
  contribution.
- No corpus number was edited: the one discrepancy the referee reported is an ambiguity about which complex (see above).
- No claim of Dowker failure for `Delta` appears anywhere in the round.
