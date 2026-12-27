# Round26 REPORT — fixed-union partial a23/a24 exact-cover census (task-117)

Date: 2026-12-27 (local). Owner: trade24-dlx. Scratch-only; no tracked edits,
no commits. Authoritative run: 15:55:10–15:55:14 local, exit 0, `alerts: []`.

## 1. Verdict

For the two explicit partial-spread a=24 trades tracked in
`w37-trades25-20261226/output` and the tracked conjugated copy of the first:

* **U24 census is complete and rigid:** exactly two 24-line exact covers of the
  192-point support, equal to the known A24 and R24. With k=2 partitions there
  is C(2,2)=1 unordered pair; it reduces to the known a=24 trade. No extra
  partition, no extra a24 trade, hence no new a24 object from this route.
* **All 72 fixed U23 subunions are complete and rigid:** for each of 24 R-lines
  per trade, deleting its 8 points leaves 184 points; the only exact cover by
  23 contained pairwise-skew lines is the known remaining side R24\{r}.
  Extra solutions = 0. Therefore **no partial-spread a23 trade was found on
  these fixed subunions**, and no positive alert was raised.

This is a complete negative for the specified fixed supports, not a general
proof over all subsets or all trades. It agrees with K3517's conditional
computational minimum a=24.

## 2. Input verification (a24 trades)

Geometry is canonical `quotient.geometry(7)` via the byte-identical copy of
tracked round21 `common.py` (SHA256
`12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`).
Built geometry: 400 points, 400 distinct isotropic lines of 8 points, every
point on 8 lines, pairwise line intersections never exceed one point
(`inter_gt1=0`).

For each input pair, both `common.verify` and a manual audit pass:

| input pair | sizes | disjoint | partial spread each side | equal incidence | hist | support | bipartite comps | indecomposable |
|---|---:|---|---|---|---:|---:|---|---|
| first | 24,24 | true | true | true | `{0:208,1:192}` | 192 | `[[24,24]]` | true |
| second | 24,24 | true | true | true | `{0:208,1:192}` | 192 | `[[24,24]]` | true |
| first_conjugated (control) | 24,24 | true | true | true | `{0:208,1:192}` | 192 | `[[24,24]]` | true |

`common.verify` fields for each: `ok=true`, `partial_spread=true`,
`equal_incidence=true`, `disjoint=true`, `distinct_each=true`,
`bipartite_edges=192`, `n2=0`, all gamma degrees 0. Manual audit additionally
checks explicit pairwise intersection counts (bad pairs 0 on both sides).

Exact line ids are in README and in each `census_*.json`; first and second A/R
match the tracked hints/trade file exactly and were read from them without
renumbering.

## 3. U24 exact cover

Columns: 192 support points; rows: all 400 geometry lines whose point mask is a
subset of U24. Both enumerators load the same rows, choose columns/branches
independently, and return sorted row-id tuples.

| case | contained lines | DLX solutions | DLX nodes | DLX rows tried | dead columns | bitmask solutions | bitmask nodes | bitmask branches | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| first | 48 | 2 | 49 | 48 | 0 | 2 | 49 | 48 | COMPLETE both |
| second | 54 | 2 | 49 | 48 | 0 | 2 | 49 | 48 | COMPLETE both |
| first_conjugated | 48 | 2 | 49 | 48 | 0 | 2 | 49 | 48 | COMPLETE both |

DLX allocations: first 577 nodes, second 625 nodes. Node/solution/time caps
were 100,000,000 nodes, 200,000 solutions, 1,800 s per exact-cover run; all
statuses `COMPLETE`, no cap hit. `nodes=49` includes root and leaf calls; it is
not a lower bound on the search space of other formulations.

Contained-line ids:

* first: 0,7,13,20,27,34,40,48,50,69,70,87,90,94,143,150,154,158,160,162,167,
  169,172,177,182,191,226,231,240,267,269,281,287,290,305,307,312,314,343,351,
  354,369,371,372,373,380,382,390 — exactly A∪R (48).
* second: 0,3,14,15,25,26,35,40,41,43,56,72,77,83,84,94,97,100,117,118,122,124,
  153,199,232,234,246,269,272,275,280,281,282,288,294,300,305,306,311,312,313,
  346,348,351,352,353,374,378,379,382,387,389,396,399 — 54, i.e. A∪R plus six
  contained non-participating lines.
* control: 48 ids listed in JSON; equal to its conjugated A∪R.

The unique partitions are:

* first: `[0,70,90,94,143,154,158,167,169,182,191,231,240,267,287,290,307,312,343,351,371,373,382,390]`
  and `[7,13,20,27,34,40,48,50,69,87,150,160,162,172,177,226,269,281,305,314,354,369,372,380]`
  (the input A and R).
* second: `[0,77,83,94,100,117,122,153,199,234,246,269,280,282,288,300,305,313,346,352,374,379,389,399]`
  and `[3,14,15,25,35,40,43,56,72,84,97,118,124,232,272,275,281,294,306,312,351,378,382,387]`
  (the input A and R).
* control: `[0,64,91,95,144,148,159,168,170,176,192,225,241,268,281,291,308,313,337,352,365,374,383,391]`
  and `[1,13,19,25,31,36,43,51,70,88,151,161,163,173,178,227,270,282,306,315,355,370,373,381]`
  (the input A and R of the conjugated hint).

Each partition was independently checked: 24 distinct ids, rows pairwise
disjoint, every point of U covered exactly once, no point outside U covered.
Known A and R membership in the solution set is asserted for all cases.
Comparison with tracked `a24_first_decompositions.json` and
`a24_second_decompositions.json`: candidate line lists match and solution sets
match exactly (the saved JSON pins these comparisons to true; an earlier draft
comparison compared ordered lists of frozensets and was fixed before the final
authoritative run).

## 4. U24 trades, identity, known/new

For a pair of distinct 24-line partitions B_i,B_j, put P=B_i\B_j,
N=B_j\B_i. Both sides are partial spreads (subsets of partitions) and cover
the same points once (common lines cancel), so P vs N is an incidence trade of
size a=|P|=|N|=24-|B_i∩B_j|>0. Every unordered pair was processed; pairs are
not assumed disjoint a priori.

| case | unordered pairs total | pairs by a | distinct unordered trades | P/N side sets | validation | known/new |
|---|---:|---|---:|---|---|---|
| first | 1 | `{24:1}` | 1 | input A vs input R | manual+common all ok; hist `{0:208,1:192}`; comps `[[24,24]]`; indecomposable | exactly tracked explicit pair first (K3390 round7 a24) |
| second | 1 | `{24:1}` | 1 | input A vs input R | same | exactly tracked explicit pair second (K3390 round8 second a24) |
| first_conjugated (control) | 1 | `{24:1}` | 1 | conjugated input A vs R | same | equals the tracked round22 conjugated hint, documented Sp-transvection image of first |

No pair had shared lines (which would give a<24), no pair was decomposable, and
no trade had sides other than the input pair. Thus zero new trades relative to
the tracked explicit pairs read. We did not run an orbit/isomorphism
classification against other later derived trade catalogues; for these three
cases the exact line sets already equal the tracked inputs, so no new-object
claim arises.

Graph/aut information: the bipartite intersection graphs are simple
24+24-vertex, 8-regular on both sides, 192 edges, connected with one component
`[24,24]`; hence each trade is indecomposable by the usual connected-component
argument. `n2=0` and gamma degrees all 0 reflect partial-spread type. Exact
graph automorphism orders were **not obtained**: the optional NetworkX
`GraphMatcher` automorphism-order attempt exceeded its 300 s bound on the first
graph and was terminated (`logs/optional_aut_attempt_partial_hung.log`). No aut
order, orbit size, or inequivalence of first vs second is claimed. The census
result does not depend on aut.

## 5. U23 subunion census

For every r in R24 (24 choices per case), U23=U24\points(r) has184 points, and
the known cover is the23 lines R24\{r}, pairwise skew and covering each point
of U23 once. Any geometry line contained in U23 is necessarily contained in
U24; the code asks geometry directly for all lines avoiding outside-U23 points
and asserts the result equals the parent-contained list filtered by
`line_mask[r]∩line=0`.

| case | subunions | contained lines per U23 | solutions per U23 | total solutions | known R\{r} present | extra solutions | DLX nodes total | DLX rows tried total | bitmask nodes total |
|---|---:|---|---:|---:|---|---:|---:|---:|---:|
| first | 24 | always 39 | always 1 | 24 | 24/24, exact | **0** | 576 (=24×24) | 552 (=24×23) | 576 (=24×24) |
| second | 24 | always 43 | always 1 | 24 | 24/24, exact | **0** | 576 | 552 | 576 |
| first_conjugated | 24 | always 39 | always 1 | 24 | 24/24, exact | **0** | 576 | 552 | 576 |

Per-r DLX stats are listed in each `census_*.json` `U23.rows`: every subunion
has DLX nodes24, rows tried23, bitmask nodes24, status COMPLETE; both
enumerators return the same singleton solution list `[sorted(R\{r})]`. Each of
the72 returned covers was checked independently: 23 distinct ids, pairwise
disjoint rows, union exactly U23 (184 points), each point load1 on U23 and0
outside, hence a 23-line partial spread. No run hit a cap/time limit.

Detection logic for a positive: any solution B≠R\{r} (even if it shares lines
with R\{r}) would be reported as `extra_solutions`; code would also validate
the original B against R\{r} with `common.verify` and the reduced trade after
cancelling common lines with manual+`common.verify` as `sizes=23, partial=true,
equal_incidence=true`, and emit a `U23_EXTRA_SOLUTION` alert (exit code2).
There were no such solutions, so no alert and no a23 witness. The `alerts` list
in every result and summary is empty.

Why complete: for fixed U and its finite contained-line row set, exact cover
of U's points by pairwise-disjoint rows is exactly a partition of U into
contained lines. Algorithm X branches on every row through a chosen uncovered
column and removes all conflicting rows; it enumerates every exact cover once.
DLX implements this with doubly linked sparse matrix; the second enumerator
uses bitmasks and a min-candidate uncovered point. Both returned `COMPLETE`
with no node/solution/time cap triggered, and agree solution-for-solution.
Contained-line counts and partitions also match the independently tracked
prior decomposition counts for U24 (48/54, two solutions each).

## 6. Limits / non-claims

* Only the fixed U24 supports of the three explicit pairs and their 2+24
  fixed subunions are covered (control included only as consistency check).
  No statement is made about other a23 supports, non-partial trades, or a14..23
  generally; the capstone's global reasoning remains separate.
* No new a24/a23 object, no m4 extension, no cover splitting, no new trade
  orbit classification beyond exact side-set identity to tracked inputs.
* Automorphism group orders not computed; optional attempt hung and was killed.
  No GPU/SAT/ILP used; all counts are exact finite DLX/bitmask enumeration.
* Scratch only; no tracked edits/commits. Total scratch size ~0.35 MB.

## 7. Artifacts / reproducibility

`census.py` SHA256 `10e2dfd2…5fa9a254`; `common.py` SHA256 `12b0eff7…79cf048`;
captured final log SHA256 `269af94d…d64cf2`. Run from repo root:
`python -u scratch\trade24-census-round26\census.py`. Outputs are
`output/summary.json` and `output/census_{first,second,first_conjugated}.json`;
checkpoints 75 files all `COMPLETE`. See README for file index.

