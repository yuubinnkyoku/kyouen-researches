# trade24-census-round26 results (compact)

Final run: 2026-12-27 15:55:10–15:55:14 local. `summary.json`: `alerts: []`,
`any_positive_alert: false`, exit code0.

## Explicit U24 trades

| case | source (tracked read-only) | input valid manual+common | hist | support | gadget | contained U24 lines | U24 solutions | unordered pairs | distinct trades | sizes | identity/status |
|---|---|---|---:|---:|---|---:|---:|---:|---:|---|---|
| first | `w37-trades25/output/a24_normalized_hint.json` | true | `{0:208,1:192}` | 192 | one comp [24,24], 8-reg each side, 192 edges, indecomp | 48 | 2 | 1 | 1 | {24:1} | equals tracked first A/R; known |
| second | `w37-trades25/output/a24_second_trade.json` | true | `{0:208,1:192}` | 192 | same | 54 | 2 | 1 | 1 | {24:1} | equals tracked second A/R; known |
| first_conjugated (control) | `w37-partial-a20-norm-round22/a24_hint_normalized.json` | true | `{0:208,1:192}` | 192 | same | 48 | 2 | 1 | 1 | {24:1} | equals tracked conjugated pair; documented Sp image of first |

DLX vs independent bitmask: identical solution sets, both `COMPLETE` for all U24
runs. U24 nodes (DLX/bitmask) = 49/49 each; rows tried/branches = 48 each.
No extra partition; no new a24 trade.

## U23 fixed subunions

| case | r set | subunions | points each | contained lines each | solutions each | total known solutions | extra solutions | DLX nodes each/total | rows tried each/total | bitmask nodes each/total |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|
| first | R_first 24 lines | 24 | 184 | 39 | 1 (=R\{r}) | 24 | 0 | 24 / 576 | 23 / 552 | 24 / 576 |
| second | R_second 24 lines | 24 | 184 | 43 | 1 (=R\{r}) | 24 | 0 | 24 / 576 | 23 / 552 | 24 / 576 |
| first_conjugated (control) | R_control 24 lines | 24 | 184 | 39 | 1 (=R\{r}) | 24 | 0 | 24 / 576 | 23 / 552 | 24 / 576 |

All statuses COMPLETE; both enumerators agree; every solution independently
validated as23-line partial-spread exact cover of U23. **0 extra solutions
across72 subunions.**

## Aut / identity

Structural graph invariants only: 24+24 bipartite intersection graph,
8-regular on both sides,192 edges, single connected component[24,24],
gamma degrees all0, n2=0. Exact graph automorphism group order not obtained:
optional NetworkX GraphMatcher attempt exceeded300s and was killed; see
`logs/optional_aut_attempt_partial_hung.log`. No aut/inequivalence claim.

