# Round28 task-131 — Internal spread-pair census of known10080

**Verdict: exhaustive negative.** Among the 10080 tracked known10080 2-cover
masks, **0 covers are decomposable into two spreads, 0 internal spreads occur,
and 0 spread pairs occur**. The obstruction is strong and uniform: every one of
the 10080 induced line-intersection graphs is connected, simple 8-regular,
triangle-free, and contains an explicit verified odd cycle of length 5. No
tracked edits or commits were made; all artifacts are in
`scratch/spread-pairs-round28/`.

## 1. Geometry and the exact equivalence

Tracked geometry: `research/experiments/w37-3ovoid-plane-20261205/wplane.py`,
`wplane.build(7)` for W(3,7): 400 points, 400 isotropic lines, every line has
8 points, every point lies on 8 lines, and two distinct lines meet in at most
one point. Tracked inputs: round17 `out/orbit_closure.json` (`mask_hex`, 10080
distinct 400-bit line masks) and `out/analysis_orbits.json` (`record` fields
`hex`, `profile`, `overlapY0`, `is_old1428`). Bit `li` of a mask is line `li`
in the tracked `wplane` ordering; all 10080 masks decode to 100 distinct lines
with every point load exactly 2.

For such a 2-cover `s` let `G_s` be the graph on vertex set `s` in which two
selected lines are adjacent iff they meet in a point of W(3,7).

**(a) Edge and degree census.** At every point `p`, exactly two lines
`a_p, b_p` of `s` pass through `p`; associate to `p` the edge `a_p b_p`. Two
distinct points cannot give the same edge (else the two lines share two points
and coincide, contradicting that `s` has 100 distinct lines). Hence `G_s` is
simple with exactly 400 edges. Each line `l in s` contains 8 points, giving 8
distinct edges incident with `l`; their other endpoints are distinct (if the
same second line met `l` in two different points, the lines would coincide).
Hence every vertex of `G_s` has degree exactly 8. (Checks: 1,008,000 vertex
instances, degree histogram `{8: 1008000}` in both passes.)

**(b) A 50-subset S of s is a spread iff S is independent in G_s.**

- If `S` is a spread, every point lies on exactly one line of `S`, so no point
  is incident with two lines of `S`; i.e. no edge of `G_s` has both ends in
  `S`.
- If `S` is independent, no point is covered twice by `S`. Each of the 50
  lines covers 8 points, so the 50*8 = 400 incidences are at 400 distinct
  points, i.e. every point is covered exactly once: `S` is a spread.

**(c) Spread partitions <=> bipartite with an orientation of side size 50.**
If `S` and `s\S` are both spreads, every point is covered once by each side, so
each edge (one per point) has exactly one endpoint in `S`: `(S, s\S)` is a
proper 2-colouring, `G_s` is bipartite, and `|S|=|s\S|=50`.

Conversely if `G_s` is bipartite, each connected component has colour classes
of sizes `(a_i,b_i)`. Choosing one class per component as the side `S`
(independently for each component) produces an independent set and its
independent complement; indeed every edge crosses the chosen split. `S` is a
spread iff the chosen class sizes sum to 50. Thus

  `s` is spread-decomposable
  <=> `G_s` is bipartite **and** some orientation of its components has
      one colour-class side summing to 50.

For a bipartite `G_s` with components of colour-class sizes `(a_i,b_i)`, the
generating function for internal spreads is `prod_i (x^{a_i} + x^{b_i})`; the
number of internal spreads `S` is `[x^50]` of this product, computed by exact
integer subset-sum DP, and the number of unordered spread partitions
`{S, s\S}` is half of that (each partition is counted from both sides).
`src/census.py` implements this DP and its reconstruction and unit-tests the
DP identities on synthetic bipartite component data. No tracked cover reaches
that branch, because every one is non-bipartite.

## 2. Exact census over all 10080 covers

Both `src/census.py` (per-point pair adjacency) and `src/verify.py` (full
line-meeting matrix from point pencils + induced bitmask adjacency + bitset
flood fill + independent bitset colouring + networkx 3.7 bipartite check)
agree on all 10080 masks. Exact counts:

| Quantity | Exact value over all 10080 covers |
|---|---|
| covers decoded as 100 distinct lines, load 2 at all 400 points | 10080 / 10080 |
| vertex instances with induced degree 8 | 1,008,000 / 1,008,000 (all vertices) |
| simple 8-regular induced graphs (100 vertices, 400 edges) | 10080 / 10080 |
| connected graphs / components per cover | **10080 connected; every cover has exactly 1 component of size 100** |
| component-count histogram (all covers) | `{1: 10080}` |
| bipartite components (size histogram) | **none** (`{}`) |
| non-bipartite components (size histogram) | `{100: 10080}` |
| bipartite-component balance `(a,b)` histogram | **none** (`{}`) |
| covers with all components bipartite | **0** |
| covers with at least one bipartite component | **0** |
| bipartite covers | **0** |
| **spread-decomposable covers** | **0** |
| internal spreads `S` (total / distinct masks) | **0 / 0** |
| unordered spread partitions `{S, s\S}` (total / distinct) | **0 / 0** |
| orientation subset-sum DP successes (`[x^50] > 0`) | 0 |

The balance/orientation census is therefore vacuous: no cover even has a
bipartite component, let alone a sum-50 orientation. The full orientation DP
and reconstruction were not skipped by assumption; they are simply never
entered because the BFS 2-colouring fails on every cover.

**Non-bipartite certificates.** For every cover the first pass extracted an
explicit odd cycle from a BFS conflict edge; all 10080 witnesses have length
**5** (histogram `{5: 10080}`), and each was verified to consist of 5 distinct
selected lines whose consecutive pairs meet in the plane (five distinct
intersection points). The independent pass re-checked every stored witness
against the independently built meeting matrix and geometry. Moreover every
cover is **triangle-free** (triangle count histogram `{0: 10080}`), so the
odd girth of every `G_s` is exactly **5**. Example (cover index 0): lines
`[84, 7, 5, 138, 302]` form a 5-cycle meeting successively in points
`[99, 0, 86, 146, 300]`. This is a direct certificate of non-bipartiteness for
each of the 10080 graphs, in addition to networkx `is_bipartite == False`.

**Provenance / strata cross-check.** `analysis_orbits.json` flags 1428 covers
as old1428 and 8652 as new; all are non-bipartite (old: 1428 nonbip, 0 bip;
new: 8652 nonbip, 0 bip). By tracked profile: `H_A` 4032, `H_B` 3024,
`Y0_type` 3024; all non-bipartite. Totals 10080 distinct masks match the
round17 closure.

## 3. Spread pairs and partner search

An internal spread partition of a known cover is a pair `{S,T}` of spreads with
`S union T = s`, `S,T` disjoint as line sets. Since `s` has 100 lines, such a
pair is exactly a 50/50 bipartition counted above. There are **zero** internal
spreads and **zero** such spread pairs among the 10080 known covers, so there
are no disjoint complement partners `T` to enumerate and no extra cover
`S union T` can be formed from a known cover. The task's conditional partner
enumeration branch ("if some, select spreads and enumerate disjoint partner
spreads T among 350 lines") is therefore **not applicable and was not
launched**; no DLX/bitmask search, no candidate covers, and consequently no
spwalk membership, profile, or graphAut runs were needed or performed.

Equivalently, any cover of W(3,7) that is a union of two disjoint spreads is
not among the 10080 known masks. Under the tracked exhaustive C census of
B_pseudo-fixed covers (total exactly 10080, as recorded in the round17
normalizer-closure report), this says no B_pseudo-fixed 2-cover is
spread-decomposable. That family-wide corollary relies on the prior
exhaustiveness statement; the finite computation here directly proves the
statement for the 10080 explicit tracked masks only.

## 4. Verification, provenance and limits

- Both passes are exact integer computations over all 10080 masks, no
  sampling, no solver timeouts, no repo file modifications.
- Read-only tracked inputs: round17 `out/orbit_closure.json`,
  `out/analysis_orbits.json` (profile/old flags only; graph census does not
  depend on them), and `wplane.py` geometry. Nothing in `research/` or other
  tracked paths was edited; `scratch/` is gitignored.
- Pass 1 (`src/census.py`, ~15.5 s) and Pass 2 (`src/verify.py`, ~33.8 s)
  construct adjacency differently and use different colouring codes; both
  report 0 bipartite covers, 1 component of size 100 per cover, degree 8 at
  every vertex, and verified odd 5-cycle witnesses for all 10080.
- Scope limit: the census is over the 10080 known10080 masks only. It does not
  enumerate spreads of W(3,7), external covers, or non-B-fixed covers; none of
  those was needed for the internal spread-pair question. Because no internal
  S exists, this task produces no new explicit cover and no HUGE/orbit claim.
